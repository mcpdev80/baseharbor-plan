#!/usr/bin/env python3
"""Apply a one-way Symphony status batch in an isolated public Plan checkout."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

from studio_cards import is_studio
from plan import CLOSED, SOURCE_REF, Vault, dump_value, open_followups, owner_hold, render

STATUSES = {"Planned": "planned", "In Progress": "active", "Review": "review",
            "Blocked": "blocked", "Done": CLOSED}


def reviewed_head(card, reference):
    prefix = reference + "@"
    heads = card["meta"].get("merge_heads") or []
    candidates = [head[len(prefix):] for head in heads if isinstance(head, str) and head.startswith(prefix)]
    if len(candidates) != 1 or not re.fullmatch(r"[a-f0-9]{40}", candidates[0]):
        raise ValueError(f"{card['id']}: one published exact reviewed head is required for {reference}")
    return candidates[0]


def check_completion(vault, card):
    if card["status"] != "review" or not card["prs"] or owner_hold(card):
        raise ValueError(f"{card['id']}: an unheld public Review with linked PR is required")
    if any(not vault.accepted(d) for d in card["depends_on"]):
        raise ValueError(f"{card['id']}: public product prerequisites remain open")
    proof = vault.root / "migration" / "witness" / "records.json"
    records = json.loads(proof.read_text(encoding="utf-8"))["records"]
    links = []
    for reference in card["prs"]:
        if not SOURCE_REF.fullmatch(reference):
            raise ValueError(f"{card['id']}: invalid public PR")
        repository, number = reference.split("#")
        record = records.get(reference, {})
        if (record.get("repo") != repository or record.get("number") != int(number)
                or record.get("state") != "closed" or record.get("verdict") != "merged"
                or record.get("head_sha") != reviewed_head(card, reference)
                or not record.get("merged_at")
                or not re.fullmatch(r"[a-f0-9]{40}", record.get("merge_commit") or "")):
            raise ValueError(f"{card['id']}: {reference} has no matching merge witness")
        links.append(f"https://github.com/{repository}/pull/{number}")
    return links


def update_note(text, fields):
    if is_studio(text):
        raise ValueError("Studio v1 cards require the validated Studio transition/publish path; legacy writer refused")
    boundary = text.index("\n---\n", 4)
    header, body = text[:boundary], text[boundary:]
    for key, value in fields.items():
        line = f"{key}: {dump_value(value)}"
        pattern = rf"(?m)^{key}:.*(?:\n[ \t]*- .*)*"
        if re.search(pattern, header):
            header = re.sub(pattern, lambda _: line, header, count=1)
        else:
            header += "\n" + line
    return header + body


def apply(root, batch, base):
    vault = Vault(root).load()
    if vault.errors:
        raise ValueError("Planning inputs do not parse")
    if not isinstance(batch, list):
        raise ValueError("Expected a list of public status changes")
    writes = {}
    seen = set()
    for entry in batch:
        if not isinstance(entry, dict) or set(entry) != {"id", "status"}:
            raise ValueError("Only public ID and status may cross from the internal board")
        key, status = entry["id"], STATUSES[entry["status"]]
        card = vault.tasks.get(key)
        if key in seen or card is None:
            raise ValueError(f"Unknown or repeated public card: {key}")
        seen.add(key)
        if status == card["status"]:
            continue
        if card["done"]:
            raise ValueError(f"{key}: a published Done card requires a separate product decision to reopen")
        followups = open_followups(vault, card)
        if status == "blocked" and not followups:
            raise ValueError(f"{key}: a public blocker needs an open product follow-up already linked in Plan")
        if status in {"active", "review", CLOSED} and (followups or owner_hold(card)):
            raise ValueError(f"{key}: the public card still has a product follow-up or Owner hold")
        if card["status"] == "blocked" and status != "blocked" and (followups or owner_hold(card)):
            raise ValueError(f"{key}: the public blocker still applies")
        if status == "review" and (not card["prs"] or any(
                not SOURCE_REF.fullmatch(pr) for pr in card["prs"])):
            raise ValueError(f"{key}: Review requires a public PR")
        fields = {"kanban_status": status, "kanban_lane": status, "progress_source": "symphony"}
        if status == "blocked":
            fields["blocker"] = card["blocker"] or ("Open product follow-up: " + ", ".join(followups))
        elif card["blocker"]:
            fields["blocker"] = ""
        if card["wait_reason"]:
            fields["wait_reason"] = ""
        if status == CLOSED:
            fields["resolution"] = "accepted"
            fields["evidence"] = list(dict.fromkeys(card["evidence"] + check_completion(vault, card)))
        path = card["path"]
        writes[path] = update_note(path.read_text(encoding="utf-8"), fields)
    if not writes:
        return 0
    for path, data in writes.items():
        path.write_text(data, encoding="utf-8")
    render(Vault(root).load())
    result = Vault(root, acceptance_base=base).load().validate()
    if result.errors:
        raise ValueError("Public Plan validation failed:\n" + "\n".join(result.errors))
    changed = set(vault.git("diff", "--name-only", base, "--", "tasks").splitlines())
    if not changed <= {vault.rel(path) for path in writes}:
        raise ValueError("An unrelated public card changed")
    return len(writes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--batch", type=Path, required=True)
    parser.add_argument("--base", required=True, help="Reviewed Git commit of the isolated Plan checkout")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        vault = Vault(root)
        if vault.git("remote").strip():
            raise ValueError("Use an isolated checkout with no configured remotes during the freeze")
        if not re.fullmatch(r"[a-f0-9]{40}", args.base) or vault.git("rev-parse", "HEAD").strip() != args.base:
            raise ValueError("The isolated Plan checkout must match the pinned commit")
        if vault.git("status", "--porcelain").strip():
            raise ValueError("The isolated Plan checkout must be clean")
        print(f"Applied {apply(root, json.loads(args.batch.read_text(encoding='utf-8')), args.base)} public milestones.")
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f"Public update rejected: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
