# 0428-382 · PR #1920 blocker diagnosis — exact-head evidence

- Card: `0428-382` (task `t-20261201-pr1920-blocker-diagnosis`, read-only, priority high)
- Lane: `w520-0428-382-1920diag` (session `worker-v2`, coordinator dispatch id `89ae9f85-b4f2-4044-81a0-54eb134c8d64`)
- Mission: `/home/marcel/dev/baseharbor-ecosystem/coordinator/missions/w520-0428-382-1920diag.txt`
- Date (UTC): 2026-12-01
- Scope: **read-only** — no file edits, no checkout/merge/push, no test/CI trigger, no PR action, no plan change. Confirmed by coordinator dispatch `luna-flash-dispatch-382.md` (no 0428-213 scope/blocker change; 0428-380/381 removed from queue).

## 1. PR #1920 — exact head / base / ancestry / files (all witnesses 2026-12-01 UTC)

- Exact head: `0cf0e3aaf3a88b249532c71b680340b523711085` (`gh pr view 1920 --headRefOid`).
  Branch `lane-0428-213-trusteof-w472`, author `w472-0428-213-trusteof`, commit date `2026-11-30T22:55:30Z`, message "test(0428-213): harden trust-uninstall EOF prompt tests against False-Green".
- State: **OPEN**, `isDraft=false`, `mergedAt=null`, `mergeCommit=null`, `reviewDecision=""` (no active Codex review).
- Base: `develop` @ `64a16557d2a1493a15acbb8dffb464866c2471ee` (PR #1925 merge, dated 2026-12-01T03:36:36Z).
- Ancestry (git compare `develop...0cf0e3aaf3`, api): `status=diverged`, `ahead_by=1`, `behind_by=6`.
  merge-base = `59205b274d004dc7c71bd6e114660e9c73440267` (PR #1919 merge, 2026-11-30T19:35:28Z).
  → single commit over current develop, not a divergent/stacked merge. `develop` is currently 6 commits ahead of the PR head.
- Changed paths (exactly two, test-only):
  - `cmd/baha/trust_status_regression_test.go` (+33/-0)
  - `cmd/baha/trust_uninstall_test.go` (+33/-2)
- Product source `cmd/baha/trust.go` is **unchanged**. Confirmed byte-identical across `develop` `64a16557d2` and PR head `0cf0e3aaf3` (14188 bytes each, diff empty). No `ensureOperatorAuthForBoundary` / `operatorauth` reference exists in `trust.go` at either ref.
- `trust.go` commit history on develop (api commits?path=cmd/baha/trust.go): last substantive edit `8e715dca038c` (2026-11-12, "feat(onboard): offer workstation system and browser CA trust"); before that the EOF-guard fixes from PR #1485/#1488. No 2026-12 activity.

## 2. Trusted-catalog finding (current)

- **Root cause of the blocker is confirmed catalog-gated, not a product defect.**
  `cmd/baha/trust.go` is **absent** from `scripts/pr-gate-coverage.json` (id `source.cmd_baha_trust_go`). The trusted-plan candidate-diff gate rejects any PR that changes that path before `pr_unit_shards` runs.
- This is why the bounded mutation attempt `46546104957` (temp PR #1923, branch `evidence-0428-366-mutation-w480`, head `e66b58ce2b3b2867bd7fb71e120faa9bc9539ba2`) never reached the shard. Terminal run: conclusion=**failure**, and job `142297214575` (`PR · Go unit · ${{ matrix.shard }}`) = **skipped**. The trusted-plan log is explicit:
  ```
  ValueError: uncataloged source change, no declared runtime gate owner: cmd/baha/trust.go (id source.cmd_baha_trust_go): add this source with its surfaces to scripts/pr-gate-coverage.json ...
  ```
- `validate-pr-gate-coverage.py` only flags *changed* paths, so the unchanged `trust.go` in PR #1920 does not trip the gate (PR #1920's trusted-plan job ran **success**). The gate is working as designed; the missing row for `cmd/baha/trust.go` is a catalog gap, not a false-green.

## 3. Prior mutation run(s) — terminal status + job IDs

- **Run `46546104957`** (temp PR #1923, base `develop`, pull_request) — terminal: status=completed, conclusion=**failure**.
  - Job `142297214575` `PR · Go unit · ${{ matrix.shard }}` — completed/**skipped** (never ran).
  - Run aborted at upstream job `PR · Trusted Plan` (internal step "Resolve exact immutable PR inputs using trusted base policy", exit 1) due to the uncataloged-source error above.
  - Result: **no terminal FAIL-before witness** for the three named tests exists on the mutated SHA — the three tests never executed.
- **Run `46532304942`** (PR #1920, branch `lane-0428-213-trusteof-w472`, head `0cf0e3aaf3`, run #8242) — terminal: status=completed, conclusion=**success**.
  - 37 jobs total: **14 success, 16 skipped, 0 failure**.
  - Required Go unit shards all passed: `PR · Go unit · cli-0`, `cli-1`, `cli-2`, `cli-3` = success.
  - All validation/gate checks success: `PR · Validation · cli-vet`, `cli-build`, `cli-gofmt`, `source-contracts`, `PR · Affected Go packages`, `PR · Trusted Plan`, `PR · Native gate plan`, `PR · Focused Python`.
  - Skipped (by selection, test-only change): Docker/Podman HA, Pre-Release qualification, release checks, Consumer Pins, **Exact Candidate**, Native Keycloak/Core, Runner Interface, Selected Runtime, Demo Pin, both candidate gates. None are required for this test-only change.
- Prior mutation akte (full): `evidence/2026-12-01/0428-366-mutation-run.md` (task `0428-366`, lane `w480-0428-366-eofmutproof`).

## 4. Options table for the Owner decision (recommendation only — decision is Owner-reserved)

| Option | Cost / risk line (fact) |
| --- | --- |
| **(A) Owner-authorized catalog row** for `cmd/baha/trust.go` in `scripts/pr-gate-coverage.json` (id `source.cmd_baha_trust_go`, surfaces docker+podman capabilities). After that source row lands, re-cut a temp PR against current `develop` and run exactly one CLI shard (cli-0) to capture the terminal FAIL-before evidence. | Cost/line: `scripts/` change is owner scope, outside the one-file/one-shard card scope; the added source row may select additional native gates (docker/podman) per the mutation akte note. Fact: registering the row clears the trusted-plan gate (validated-coverage only flags changed paths). Without it, no hosted FAIL-before witness can ever run. |
| **(B) Alternative trigger path** — run the three named tests through a non-hosted local `go test -run` on the candidate head. | Cost/line: violates the Hosted-only evidence rule (prior handoff flagged an equivalent local `go test` as a process deviation, not acceptance evidence). Fact: local run cannot produce the required permanent evidence. |
| **(C) Close as supersede** — PR #1920 was authored against an older `develop` (now 6 commits behind); if the tests were re-cut on current `develop` by the 0428-213 owner, a fresh PR may already resolve the acceptance criterion without any catalog change. | Cost/line: closing a live OPEN PR removes the exact-candidate evidence without producing a replacement. Fact: `behind_by=6`; a re-cut is only warranted if the owner opens it. No supersede without an accepted replacement PR. |
| **(D) Acceptance-scope change** for 0428-213 (Owner to redefine criterion 3). | Cost/line: only the Owner may change the acceptance criteria of a blocked card. Fact: no other path yields the required failing-before/passing-after exact-candidate evidence. |

Recommended default: **(A)** — the catalog gap is the single concrete blocker; registering the `source.cmd_baha_trust_go` row is the minimal, gate-designed fix that unblocks the hosted fail-before witness. The row may select additional native gates; register it and re-run, per the mutation akte's own recommendation. This is documentation only — no catalog/trigger action is taken.

## 5. Stop boundary — what is NOT knowable/available (honest UNKNOWN)

- **Terminal FAIL-before evidence on the mutated SHA does not exist and cannot be produced under the current catalog state.** The only hosted run on the exact candidate (`46532304942`) is a PASS (test-only, unmutated). No failing-before witness exists on `e66b58ce` or any other mutation SHA.
- Whether a fresh 0428-213 re-cut on current `develop` (behind_by=6) would pass acceptance is **UNKNOWN** — depends on the 0428-213 owner's future action, not on this read-only task.
- Whether the catalog row (A) would select additional native gates and whether they pass is **UNKNOWN** pending an Owner-authorized registration.
- No product edit, checkout, push, or CI rerun was performed. PR #1920 head remains `0cf0e3aaf3` (unchanged). No plan card modified.

## 6. Blocker status

The Owner-reserved catalog/trigger decision for 0428-213 **remains necessary and unchanged**. The blocker is precisely the missing `source.cmd_baha_trust_go` catalog row (confirmed at file:line in the trusted-plan job log). Nothing here decides or pre-emits it.

## Delivery

- Evidence: `evidence/2026-12-01/0428-382-pr1920-blocker-diagnosis.md` (this file, on origin/main path `evidence/2026-12-01/0428-382-pr1920-blocker-diagnosis.md`).
- File key: `w520-382-diagnose`.
- Claim key: `claimready-w520-382` (read-only, no write-set).
- No PR action, no card-213 disposition.
