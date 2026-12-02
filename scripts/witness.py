#!/usr/bin/env python3
"""Read GitHub merge evidence or report the base ancestry of live open PRs."""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote

STORE = pathlib.Path(__file__).resolve().parent.parent / "migration" / "witness" / "records.json"
LANES = {
    "mcpdev80/baseharbor": "develop",
    "mcpdev80/baseharbor-demo": "develop",
    "mcpdev80/baseharbor-console": "develop",
    "mcpdev80/baseharbor-node-connector": "develop",
    "mcpdev80/baseharbor-plan": "main",
}
SHA = re.compile(r"[a-f0-9]{40}").fullmatch


def api(endpoint, *, paginate=False, missing_ok=False):
    flags = ["--paginate", "--slurp"] if paginate else []
    result = subprocess.run(["gh", "api", *flags, endpoint], capture_output=True, text=True, timeout=30)
    if result.returncode:
        if missing_ok and re.search(r"\bHTTP 404\b", result.stderr):
            return None
        raise RuntimeError(f"GitHub could not read {endpoint}")
    return json.loads(result.stdout)


def merge_record(repo, number, pr):
    merged = (
        pr.get("state") == "closed" and pr.get("merged") is True
        and bool(pr.get("merged_at")) and SHA(pr.get("merge_commit_sha") or "")
        and SHA((pr.get("head") or {}).get("sha") or "")
    )
    return {
        "repo": repo, "number": number, "state": pr.get("state"),
        "verdict": "merged" if merged else ("unmerged-closed" if pr.get("state") == "closed" else "pending"),
        "base_ref": (pr.get("base") or {}).get("ref"),
        "head_sha": (pr.get("head") or {}).get("sha"),
        "merge_commit": pr.get("merge_commit_sha") if merged else None,
        "merged_at": pr.get("merged_at") if merged else None,
    }


def branch_tip(repo, branch):
    data = api(f"repos/{repo}/branches/{quote(branch, safe='')}", missing_ok=True)
    if data is None:
        return None
    sha = data.get("commit", {}).get("sha")
    if not SHA(sha or ""):
        raise RuntimeError(f"GitHub returned an invalid SHA for {repo}:{branch}")
    return sha


def report_open(repo, live_lanes=()):
    """Return one row per live open PR, comparing the base rather than the PR head."""
    lanes = dict.fromkeys((LANES[repo], *live_lanes))
    for lane in lanes:
        lanes[lane] = branch_tip(repo, lane)
        if lanes[lane] is None:
            raise RuntimeError(f"Configured live lane does not exist: {repo}:{lane}")
    pages = api(f"repos/{repo}/pulls?state=open&per_page=100", paginate=True)
    bases = {lane: (repo, sha) for lane, sha in lanes.items()}
    comparisons = {}
    records = []
    for page in pages:
        for pr in page:
            base = pr["base"]
            ref, sha = base["ref"], base["sha"]
            key = (base["repo"]["full_name"], ref)
            if ref in bases and bases[ref][0] == key[0]:
                tip = bases[ref][1]
            else:
                if key not in bases:
                    bases[key] = (key[0], branch_tip(*key)) if key[0] == repo else (key[0], None)
                tip = bases[key][1]
            verdict = "deleted-base" if tip is None else "stale-base"
            live_lane = None
            if tip is not None:
                for lane, lane_sha in lanes.items():
                    pair = (lane_sha, sha)
                    if pair not in comparisons:
                        comparisons[pair] = {"status": "identical"} if lane_sha == sha else api(
                            f"repos/{repo}/compare/{lane_sha}...{sha}?per_page=1", missing_ok=True)
                    comparison = comparisons[pair]
                    if comparison and comparison.get("status") in {"ahead", "identical"}:
                        verdict, live_lane = "base-descends", lane
                        break
                    if comparison is None:
                        verdict = "unknown-base"
            records.append({
                "repo": repo, "number": pr["number"], "base_ref": ref, "base_sha": sha,
                "head_sha": pr["head"]["sha"], "verdict": verdict, "live_lane": live_lane,
            })
    return records


def write_witness(repo, number, expected_head):
    key = f"{repo}#{number}"
    proof = merge_record(repo, number, api(f"repos/{repo}/pulls/{number}"))
    if proof["verdict"] != "merged" or proof["head_sha"] != expected_head:
        raise RuntimeError(f"{key} does not prove a merge of {expected_head}")
    records = json.loads(STORE.read_text(encoding="utf-8"))["records"] if STORE.is_file() else {}
    records[key] = proof
    payload = {"captured_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "count": len(records), "records": records}
    STORE.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=STORE.parent, delete=False) as out:
        path = pathlib.Path(out.name)
        try:
            json.dump(payload, out, indent=2, sort_keys=True)
            out.write("\n")
            out.flush()
            path.replace(STORE)
        finally:
            path.unlink(missing_ok=True)
    return proof


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    report = sub.add_parser("report")
    report.add_argument("repo", choices=LANES)
    report.add_argument("--lane", action="append", default=[], help="Additional authorized live base lane")
    write = sub.add_parser("write")
    write.add_argument("repo", choices=LANES)
    write.add_argument("number", type=int)
    write.add_argument("--head", required=True)
    args = parser.parse_args()
    try:
        if args.command == "write":
            if args.number < 1 or not SHA(args.head):
                parser.error("write requires a positive PR number and a full head SHA")
            result = write_witness(args.repo, args.number, args.head)
        else:
            result = report_open(args.repo, args.lane)
    except (RuntimeError, ValueError, OSError, subprocess.SubprocessError) as error:
        print(str(error), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
