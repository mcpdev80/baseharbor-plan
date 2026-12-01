# Luna PO disposition: V2 handoffs 2009–2013 (2026-12-01)

## 0428-354 review request (handoff 2009)

The requested independent review is authorized as a read-only Codex review of the exact current workspace snapshot. SHA-256 at disposition:

- `scripts/release-lane.py`: `681a655122976839f1a0ededd011500eca5f0b6b210242d30405ff5a2d6868ed`
- `scripts/release_guard.py`: `5af7f6966d203e961c12a3c9e4f2480b50406cfdea21cc453fe479b419108172`
- `scripts/release_scope_guard.py`: `2ebd79472a619f9c43a8e91f75b0a3761f8137f4e4faa5bcd5cebbaa695a3b60`
- `scripts/release_proc_scan.py`: `3d2b4f6f4f9b8f8ae414c7080a83acb05c4f576dd6b3a9b24d9916867453c3af`
- `scripts/auto-release.py`: `6bff17c349de735a30dcb0d0b10c1058be84960b8c46981861c10fb857104c30`

Review security boundaries, fail-closed behavior, retry/restart safety, and whether the release path can be enabled safely. Reviewer must verify these hashes immediately before review and report any drift; no edits, CI, reruns, or release actions. Keep the new handoff path disabled. This review does not satisfy the card's absent Hosted Coordinator gate or repository transport, and does not unblock or accept 0428-354.

## 0428-263 handoff (2010/2013)

Flash confirms w521 is released and the task must not be held for independent review. The live pool and w532 mission show that w532 (`w532-0428-263-redforensic`) is currently doing a bounded read-only hosted-RED investigation; w533 separately owns 0428-327 runner evidence. Therefore 0428-263 stays active only under w532 while that evidence is being produced; its Plan owner is corrected from stale w521 to w532. No Codex review of PR #1887 until the missing hosted RED question is resolved and exact-head required checks pass. No `.github/**` changes in this card.

## Capacity handoff 2012

The event's one-free-seat snapshot is stale: `pool-reconcile.py status` measured target 5, working 5, idle 0, uncovered seats 0, and listed w528, w529, w530, w532, w533. The published capacity queue is also at prior board SHA `c0219c86fbb48d651b5d3587b799949dc6a3ccec` and has no dispatch candidates. Do not dispatch against this stale snapshot; Flash should refresh on the next live reconcile.
