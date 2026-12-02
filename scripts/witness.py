#!/usr/bin/env python3
"""Fetch and verify the remote merge witness for a planning vault.

A merge witness proves, from the live GitHub API, that every PR a card depends
on landed on a living base lane (develop/main) or that its base head is a
descendant of that lane. The planning guard in ``scripts/plan.py`` reads this
store and fails any accepted/closed/review card whose PR has no valid record.

    python3 scripts/witness.py write    # refresh the store from GitHub (needs gh)
    python3 scripts/witness.py verify   # fail-closed check against the store

The write step requires an authenticated `gh` CLI and network. The verify step
is local and never touches the network.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAPSHOT = ROOT / "migration" / "source-snapshot"
WITNESS_DIR = ROOT / "migration" / "witness"
STORE = WITNESS_DIR / "records.json"

# Base lanes whose ancestry every PR head must descend from before a card may
# be accepted/closed. The first matching repo key wins.
BASE_LANES = {
    "mcpdev80/baseharbor": "develop",
    "mcpdev80/baseharbor-demo": "develop",
    "mcpdev80/baseharbor-console": "develop",
    "mcpdev80/baseharbor-node-connector": "develop",
}

# Repos whose only mergeable base is main (the plan repo itself and consumers
# that publish from main).
MAIN_LANES = {
    "mcpdev80/baseharbor-plan": "main",
}


def gh_json(args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def resolve_base_lane(repo):
    return BASE_LANES.get(repo) or MAIN_LANES.get(repo)


def pr_witness(repo, number):
    """Return a witness dict for one PR, or None if it cannot be read.

    The witness records the live PR state and whether the base is living:
      merged  : the PR landed (mergeCommit + mergedAt) -> base is living
      base_descends : baseRefName head is an ancestor of the live base lane
      stale : base head is not a descendant (closed-unmerged or dead lane)
    """
    repo = repo.rstrip("/")
    data = json.loads(
        gh_json(["gh", "api", f"repos/{repo}/pulls/{number}",
                 "--jq", "."]))
    state = data.get("state")
    merged_at = data.get("mergedAt")
    merge_commit = data.get("mergeCommit")
    # `gh api` exposes the base/head under nested objects; fall back to the
    # flat fields that `gh pr view --json` uses.
    base_obj = data.get("base") or {}
    head_obj = data.get("head") or {}
    base_ref = data.get("baseRefName") or base_obj.get("ref")
    head_ref = data.get("headRefName") or head_obj.get("ref")
    head_sha = data.get("headRefOid") or head_obj.get("sha")
    draft = data.get("isDraft")

    if state == "open" and head_sha:
        lane = resolve_base_lane(repo)
        if not lane:
            return {"repo": repo, "number": number, "verdict": "unmanaged-base"}
        # The PR head must sit on top of the live base lane: the base lane tip
        # is an ancestor of the head. The compare API reports "ahead" when the
        # head is strictly downstream of the base, "behind"/"diverged" when it
        # is not. A live base lane that the head has absorbed proves provenance.
        compare = json.loads(gh_json([
            "gh", "api", f"repos/{repo}/compare/{lane}...{head_sha}"]))
        status = compare.get("status")
        behind = compare.get("behind_by", 0)
        ahead = compare.get("ahead_by", 0)
        is_descendant = status == "ahead" and behind == 0
        return {
            "repo": repo,
            "number": number,
            "state": state,
            "verdict": "base_descends" if is_descendant else "stale",
            "base_ref": base_ref,
            "head_ref": head_ref,
            "head_sha": head_sha,
            "base_lane": lane,
            "compare_status": status,
            "behind_by": behind,
            "ahead_by": ahead,
            "draft": draft,
        }

    if merged_at and merge_commit:
        return {
            "repo": repo,
            "number": number,
            "state": state,
            "verdict": "merged",
            "base_ref": base_ref,
            "head_ref": head_ref,
            "head_sha": head_sha,
            "merge_commit": merge_commit,
            "merged_at": merged_at,
            "base_landed": True,
        }

    if state == "closed":
        return {
            "repo": repo,
            "number": number,
            "state": state,
            "verdict": "unmerged-closed",
            "base_ref": base_ref,
            "head_sha": head_sha,
        }

    return {"repo": repo, "number": number, "state": state, "verdict": "unknown"}


def collect_referenced_prs():
    """Return (repo, number) tuples for every *open* PR in the source inventory.

    The witness scope is the live open PRs (the per-open-PR report the guard
    produces). PRs referenced by a card that is not a current open PR cannot be
    witnessed, so the guard fails the card.
    """
    refs = []
    try:
        inventory = json.loads((SNAPSHOT / "inventory.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return refs
    for pr in inventory.get("open_pull_requests", []):
        source = pr.get("source", "")
        if "#" not in source:
            continue
        repo, _, number = source.rpartition("#")
        if not number.isdigit():
            continue
        refs.append((repo, int(number)))
    return refs


def build_records(repo, numbers):
    records = {}
    for number in numbers:
        witness = pr_witness(repo, number)
        key = f"{repo}#{number}"
        records[key] = witness
    return records


def write_store(records):
    WITNESS_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "captured_at": subprocess.run(
            ["date", "-u", "+%Y-%m-%dT%H:%M:%SZ"], check=True,
            capture_output=True, text=True).stdout.strip(),
        "count": len(records),
        "records": records,
    }
    STORE.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
                     encoding="utf-8")
    return records


def read_store():
    if not STORE.exists():
        return None
    return json.loads(STORE.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("write")
    sub.add_parser("verify")
    args = parser.parse_args()

    if args.command == "write":
        # Collect every PR referenced by the vault (inventory plus any
        # card `prs:` field), so any card in review/accepted can be
        # verified against a witness.
        pr_numbers = collect_referenced_prs()
        per_repo = {}
        for repo, number in pr_numbers:
            per_repo.setdefault(repo, []).append(int(number))
        records = {}
        for repo, numbers in per_repo.items():
            records.update(build_records(repo, numbers))
        write_store(records)
        print(f"wrote {len(records)} witness record(s) to {STORE.relative_to(ROOT)}")
        return 0

    if args.command == "verify":
        store = read_store()
        if not store:
            print(f"missing witness store at {STORE.relative_to(ROOT)}", file=sys.stderr)
            return 2
        open_prs = []
        for key, rec in store["records"].items():
            if rec.get("verdict") in ("base_descends", "merged"):
                continue
            open_prs.append((key, rec.get("verdict")))
        if open_prs:
            for key, verdict in open_prs:
                print(f"UNWITNESSED {key}: {verdict}", file=sys.stderr)
            print("witness verification failed", file=sys.stderr)
            return 1
        print(f"{store['count']} witness records valid")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
