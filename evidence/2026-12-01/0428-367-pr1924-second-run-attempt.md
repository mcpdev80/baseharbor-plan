# w510-0428-367-1924rerun — second qualifying Hosted run attempt (card 0428-377)

Session 08b5e95f-3d01-4732-926d-6bc3ec3f8cd6 · lane w510-0428-367-1924rerun · 2026-12-01 ~11:15 UTC
Trigger-only observation mission: NO edits, NO push, NO merge, NO cancel, NO retry.

## Claim/GO
- CLAIM_READY posted via v2-handoff key `claimready-w510-367-r1` (Übergabe 1727); GO after published claim on plan commit 73ac3037b, card t-20261201-pr1924-second-run-evidence (0428-377) active, owner w510-0428-367-1924rerun (session-annotated). Verified on origin/main before trigger.

## ls-remote witnesses
- BEFORE trigger (10:46:05 UTC): refs/heads/lane-0428-367-gaterouting-w479 = d34ea3fff7f4ce462c4b279d159c94a9d9024a11 (exact, no drift); refs/heads/develop = 64a16557d2a1493a15acbb8dffb464866c2471ee. PR #1924 OPEN, headRefOid d34ea3fff7…, mergeable=MERGEABLE, mergeStateStatus=CLEAN.
- AFTER run terminal (11:08:16 UTC): identical, no drift (branch d34ea3fff7…, develop 64a16557d2…).

## Runs on exact head d34ea3fff7f4ce462c4b279d159c94a9d9024a11
| Run ID | Event | Status/Conclusion | Qualifying? |
| --- | --- | --- | --- |
| 46620765200 | pull_request | completed / success | YES — PR Selected Checks job 142550499890 success (Integration 15368); Candidate-added checks 142549707537, Native gate plan 142549707560, Focused Python 142549707624, pr-planner-tests 142549707779, Candidate workflow results 142549894796, Trusted Plan 142549588125, candidate_same_pr_gate_contract 142549894914 all success |
| 46630020137 | workflow_dispatch (this lane, 10:47:04 UTC, workflow CI · Source & Quality, ref lane-0428-367-gaterouting-w479) | completed / **cancelled** | NO — see findings |

## Run 46630020137 job outcomes (terminal 11:07:28 UTC, created 10:47:04 UTC)
- Workflow policy 142581786867 success; validate 142581787449 **cancelled** (last executed step “Build and smoke-test CLI” cancelled at ~20 min).
- All PR-only jobs **skipped**: PR · Trusted Plan 142581879090, Candidate-added checks 142581789775, Native gate plan 142581789680, Focused Python 142581790924, pr-planner-tests 142581790747, Candidate workflow results 142581791258, candidate_same_pr_gate_contract 142581791409.
- PR Selected Checks check-run: **skipped** — `if: always() && github.event_name == 'pull_request' …` (.github/workflows/ci.yml:1758) never fires on workflow_dispatch; details_url jobs/142582034744.

## Findings (Befunde)
1. The `workflow_dispatch` channel CANNOT satisfy the mandatory evidence: `PR Selected Checks` (Integration 15368) is pull_request-only by workflow condition, so a dispatched run is never a qualifying second run. Corroborated on foreign heads: 46626470004 (lane-0428-322-exitdoc-w482, success but PR Selected Checks skipped) and 46626465392/46626419226 (skipped/cancelled variants).
2. Additionally the dispatched run ended `cancelled` on the `validate` job after ~20 min; cause not attributable to this lane (no cancel action taken here; logs not retrievable as a valid zip).
3. The two-Run-IDs requirement at head d34ea3fff7… is therefore NOT satisfiable via dispatch without a head mutation or a pull_request-channel event (e.g. an authorized rerun producing attempt 2, or a synchronize event — both outside this mission's authority).
4. Exactly ONE qualifying run remains on the exact head: 46620765200.

## Delivery
- QUESTION posted to Flash: key `w510-367-rerun-question` (Übergabe 1762): (a) authorize a pull_request-channel route (e.g. authorized `gh run rerun 46620765200` on PR #1924 producing attempt 2 with its own run identity) vs (b) record as structural finding for Luna/Codex that the second-Run-ID policy is not dispatch-satisfiable.
- No edits, pushes, merges, cancels or retries executed by this lane.
