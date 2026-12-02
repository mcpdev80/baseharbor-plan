# w618 — witness-guard scope decision (Luna-3076)

Date: 2026-12-02. Lane: `w618-0428-221-guardfix`. Scope: `scripts/plan.py`
guard + `scripts/tests/test_plan.py` only. No task/view/PR/CI edits.

## Decision (Luna-3076, decisive)
The fail-closed merge-witness guard fires only on the **fresh**
acceptance/closure transition — a checked card still in `#status/review`
with `resolution=accepted` set — NOT on historical already-closed cards
(`status=closed`, `resolution=accepted`). No witness backfill, no broad
history re-audit. Existing vault error count must stay unchanged.

## Why the old guard was wrong
Old guard: `resolution == "accepted"` (fires on every accepted card).
Real vault has 443 `resolution=accepted` cards → 461 witness errors →
vault red. That is an unauthorized retroactive effect (Luna-3076).

New guard: `status == "review" and resolution == "accepted"`.
Real vault has 0 such cards (all 443 accepted cards are `status=closed`),
so `check` stays at **0 errors** — identical count before/after.

## Validation change required to make a fresh-transition card valid
`resolution=accepted` requires a checked card; a checked card requires
`#status/closed`. These conflict with the in-flight `#status/review` state
the new gate owns. Minimal targeted fix in `scripts/plan.py` `load_task`:
a checked card may still carry exactly `#status/review` **only** when it
also carries `resolution` (the fresh-acceptance state). Any other
checked-but-un-closed marker stays rejected. This does not touch historical
`#status/closed` cards.

## Proof (both Luna-3076 cases)
- `test_fresh_accepted_transition_without_witness_fails_closed` — fresh
  `#status/review` + `resolution=accepted`, empty witness store → witness
  error + exit 1.
- `test_historical_accepted_card_without_witness_stays_valid` —
  `#status/closed` + `resolution=accepted`, empty witness store → exit 0,
  no witness error emitted.

## Verification run (2026-12-02)
- `python3 scripts/plan.py check` → `0 errors, 11 warnings` (11 warnings
  are pre-existing dependency warnings, not witness errors).
- `python3 scripts/plan.py render` → exit 0, no generated-file drift.
- `python3 -m unittest discover -s scripts/tests -v` → **76 tests OK**
  (was 74 before; +2 new proof cases).

## Git status / push gate (DONE 2026-12-02)
- Committed `fcce889d4` (lane `w618`): `scripts/plan.py`, `scripts/tests/test_plan.py`.
- Branch `w607-0428-221-witness-guard` created at `fcce889d4`, pushed normally
  (no force, no cherry-pick): `5f0c22be6..fcce889d4`.
- Remote proof `git ls-remote origin w607-0428-221-witness-guard`:
  `fcce889d43dd4dd3e878cc2b20415173b85d382f` (== first commit).
- Second commit `9a67d7674` (docs: record scope decision) pushed normally:
  `fcce889d4..9a67d7674`. Remote proof `git ls-remote`:
  `9a67d76743161c83e1a63a874e68f74020245fbd` (== local branch HEAD).
- Base was PR #299 head `5f0c22be670886cc2357b65e1e76583113398af1`; remote
  branch was pinned there, fast-forward confirmed before push.
- Only these two files staged/committed; debug copies under
  `evidence/handoff-2026-12-02/w618/scripts/` are scratch (not committed).
- No further changes to `scripts/plan.py` or tests; no witness backfill.

## 0428-221 follow-up

For v0.4.28, the validator also detects direct transitions to Closed by comparing
with the prior published Git tree, including on the existing Plan workflow.
New acceptance requires a merged PR whose recorded head agrees with the
reviewed head in `merge_heads: ["owner/repo#number@sha"]`. Capture a single
witness using `python3 scripts/witness.py write REPO NUMBER --head SHA`.
The read-only `report REPO [--lane REF]` command enumerates the currently
open PRs and compares their base SHAs against the published lane tips.
