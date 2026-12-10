---
id: t-20261126-hunt46-never-delivered-proof-leak
card_number: 0428-326
card_short_title: consume never-delivered proof
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
blocker: ""
kanban_lane: closed
kanban_summary: "The never-delivered proof at never-delivered/<applicationID>/<environment>.json is created by guided adoption and consumed by…"
kanban_title: 0428-326 · consume never-delivered proof
priority: normal
depends_on: [t-20261201-trusted-base-candidate-gate-routing]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1868"]
sources: []
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md", "https://github.com/mcpdev80/baseharbor/actions/runs/45884782982", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-326-1868/heal-round-1.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46271217587", "https://github.com/mcpdev80/baseharbor/actions/runs/46286862417", "https://github.com/mcpdev80/baseharbor/actions/runs/46286910972", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-326-sync.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md", "https://github.com/mcpdev80/baseharbor/commit/67b33edca4d39848231b30fe68dcf632d52f5367", "https://github.com/mcpdev80/baseharbor/pull/1868", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120726", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120745", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120757", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120830", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237369", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237458", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237475", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237479", "https://github.com/mcpdev80/baseharbor/commit/6321dd9a79895f8b9472827b9f88c1f6f9f07441", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139645", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139735", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139761", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139845", "https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145155711322"]
merge_heads: [mcpdev80/baseharbor#1868@a6b0a0afe5795333e9e8ac29dfbbb049fcd9d6aa]
kanban_scope: [cmd/baha/app_lifecycle.go, cmd/baha/w341_never_delivered_retire_proof_test.go, cmd/baha/w138_destroy_never_delivered_test.go, scripts/pr-gate-coverage.json]
kanban_acceptance: ["Continue only existing PR #1868 and its published remote branch; preserve the historical preference for that PR. Recheck its current base, head and dependency before product work; integrate normally and stop on semantic conflict.", "Keep never-delivered proof on app down/stop and on any cleanup or audit failure. Mismatched, foreign, corrupt or stale proof remains fail-closed and unchanged.", "Consume only the exact verified proof after a confirmed full-reset has completed cleanup and recorded its successful audit. Remove only the now-empty proof directory. Preserve #1929 retry-receipt semantics and leave destroy --all behavior unchanged.", "Use the existing focused same-PR regression file to cover stop retention, successful full-reset consumption, failure retention and foreign/stale refusal. Preserve only the previously authorized coverage rows; add no gate, catalog row, workflow or planner authorization.", "No acceptance or merge into develop. Publish the focused candidate through the existing PR to run its selected Hosted checks, then record the exact head and results in the handoff."]
progress_source: symphony
---

- [x] t-20261126-hunt46-never-delivered-proof-leak · 0428 hunt H-V46: the never-delivered destroy/retire path verifies but never consumes the one-shot proof (medium) #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/45884782982), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-326-1868/heal-round-1.md), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46271217587), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/46286862417), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46286910972), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-326-sync.md), [proof 8](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md), [proof 9](https://github.com/mcpdev80/baseharbor/commit/67b33edca4d39848231b30fe68dcf632d52f5367), [proof 10](https://github.com/mcpdev80/baseharbor/pull/1868), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120726), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120745), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120757), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120830), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237369), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237458), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237475), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237479), [proof 20](https://github.com/mcpdev80/baseharbor/commit/6321dd9a79895f8b9472827b9f88c1f6f9f07441), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139645), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139735), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139761), [proof 24](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139845), [proof 25](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145155711322)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261201-trusted-base-candidate-gate-routing](t-20261201-trusted-base-candidate-gate-routing.md)  
**Priority:** normal  
**PRs:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868)  
**Source:** 
<!-- /generated:links -->

## Goal

The never-delivered proof at `never-delivered/<applicationID>/<environment>.json` is created by guided adoption and consumed by the first successful deployment. Review against merged Develop `aba7d39c42822d1f66ab0711cbe6f446cbb742da` shows two lifecycle cases that must stay distinct: `app down`/stop preserves the proof, while a confirmed successful full-reset may consume it only after cleanup and its success audit. Cleanup or audit failure and foreign/stale proof must leave the proof untouched and fail closed as applicable. This card corrects the existing #1868 scope without changing the #1929 retry-receipt contract or `destroy --all` behavior.

## Scope

- In scope:
  - `cmd/baha/app_runtime_retirement.go`: verify the exact proof and complete the never-delivered stop/retire behavior without consuming it; stop/down retains the proof.
  - `cmd/baha/app_lifecycle.go`: in the confirmed full-reset never-delivered branch, consume the proof only after `removeApplicationState` and the successful `recordApplicationAudit`; remove only the now-empty `never-delivered/<applicationID>` directory.
  - `cmd/baha/w341_never_delivered_retire_proof_test.go`: use the existing `runWithIO` deployment harness to cover successful stop retention and fail-closed refusal of foreign/stale proof without modifying it.
  - `cmd/baha/w138_destroy_never_delivered_test.go`: extend the existing focused full-reset lifecycle regression to cover proof consumption only after cleanup and successful audit, plus proof retention when cleanup or audit fails.
  - Keep `scripts/pr-gate-coverage.json` limited to the exact previously authorized #1868 rows; the existing `app_lifecycle.go` mapping is reused. No new gate/catalog row is authorized by this scope update.
- Out of scope:
  - Any change to #1929's no-record retry receipts or acceptance of the initial never-delivered audit as a retry receipt.
  - The `destroy --all` full-destroy behavior and the separate recovery/backup volume ownership in 0428-329.
  - The reserved-namespace structural guards (0428-327, 0428-328) — different seams.

## Ready requalification round — 2026-12-02

PR #1924 / task 0428-367 is merged to develop, so the recorded candidate-only dispatcher hold is cleared. Planning PR #189 is closed unmerged and is historical evidence only; #1868 is the sole active PR for this card. Dispatch this existing #1868 candidate for a fresh normal integration and exact-head qualification; refresh the live PR head, develop, dependencies, and claims immediately before branch work. The last verified candidate was `c7e4ec74cf0cc432aedc03dfa57d2590ac43d6a5` with old base `59205b274d004dc7c71bd6e114660e9c73440267`; both are historical inputs only. On the existing PR branch, merge current `origin/develop` normally, preserve all changes, and stop on semantic conflict. Push normally, then observe all applicable exact-head Hosted checks to terminal. Keep the existing same-PR source rows and the exact code/test scope below; no acceptance, review substitution, or merge.

## Same-PR CI correction — Owner directive 2026-11-29 (historical route; reconciled below)

- Keep this correction in the existing product PR. The product change, its tests/fixtures, and the required test/gate mapping stay together; do not create a separate pre-PR catalog change.
- The original same-PR proposal listed both `app_runtime_retirement.go` and W341. Current Develop `67b33edca4d39848231b30fe68dcf632d52f5367` already has the exact trusted row for `app_runtime_retirement.go` with Docker/Podman data-capabilities and guided surfaces, `runtime_specific: true`; do not add that row again.
- Keep the already authorized `source.cmd_baha_w341_never_delivered_retire_proof_test_go` (`cmd/baha/w341_never_delivered_retire_proof_test.go`) as the only new candidate row, with the existing Docker and Podman data-capabilities surfaces and `runtime_specific: true`. No other new mapping is authorized.
- Preserve every existing catalog row. Do not edit `scripts/pr-gate-plan.py`, its validator, `.github/**`, or planner files handled by the Owner. At the time of this directive the trusted-base planner fix was still in progress; it later landed through #1953 as recorded below.
- Shared-file integration: these row IDs are disjoint across their existing PRs. Each worker changes only its assigned IDs in its isolated branch. Before final qualification, integrate current `origin/develop` with ordinary `git merge origin/develop`, retain already landed rows, and push normally. No force push or cherry-pick. Coordinator coordinates any merge conflict and the order of develop integrations; each card's existing PR owner remains integration owner for its own candidate.
- Historical wait condition: fresh Hosted qualification was held until the trusted-base planner fix was available. That fix is now integrated; the current #1868 candidate still needs ordinary current-Develop integration and exact-head qualification by its PR owner. Preserve prior evidence and avoid repeated unchanged runs.

## Acceptance

- Preserve the trusted `app_runtime_retirement.go` row without duplicating it in the candidate catalog. The only new candidate row is the already authorized W341 source with Docker and Podman data-capabilities and `runtime_specific: true`; no separate catalog PR or Owner-owned planner/workflow edits.

- Successful `app down`/stop retains the one-shot proof. A confirmed successful full-reset consumes the exact verified proof only after full cleanup and successful audit, then removes only the now-empty proof directory.
- Cleanup or audit failure preserves the proof. `VerifyNeverDeliveredProof` still fails closed on missing runtime ownership evidence and foreign, mismatched, corrupt or stale proof; the refusal path does not modify that proof.
- The existing focused `runWithIO` regressions cover stop retention, full-reset consumption after successful audit, failure retention and foreign/stale refusal.
- The initial never-delivered audit remains excluded from completed-destroy retry receipts. No `destroy --all` behavior or receipt contract changes.
- The focused state-file regressions run through existing Go package checks. Preserve all runtime checks already selected by the trusted planner for the final candidate.
- Exact source SHA -> test ID -> mapped CI gate -> trigger -> actual run recorded in handoff.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/app_runtime_retirement.go`, `cmd/baha/app_lifecycle.go`, and the existing focused `cmd/baha/w341_never_delivered_retire_proof_test.go` / `cmd/baha/w138_destroy_never_delivered_test.go` regressions. The existing #1868 coverage rows remain unchanged; ordinary Go test discovery covers the existing package tests, and no new catalog authorization is implied.
- 0428-329 owns the separate recovery/backup volume ownership heuristic.
- Shared files: n/a (single-repo seam).

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from hunt H-V46 (akte evidence/r28-welle6-2026-11-27/bughunt-hv46-state-lifecycle/ on origin/main 62de9bb74, anchor develop 2a141387d; re-verified against develop 384d857b5 at intake). BF-46-2 LIVE. `VerifyNeverDeliveredProof` (internal/deployment/never_delivered_proof.go:72) confirms the never-delivered state before clean retire; on the never-delivered branch of `verifyOwnershipWhenNoDeploymentRecord` (cmd/baha/app_runtime_retirement.go:57-86) the code releases provider registry state and records audit but never calls `deployment.ConsumeNeverDeliveredProof`. `ConsumeNeverDeliveredProof` is only called from `internal/deployment/deployment_store.go:562` (SaveDeploymentRecord) and the test. The proof path (`never_deliveredProofPath`, never_delivered_proof.go:21) is `never-delivered/<applicationID>/<environment>.json`. Consequence: an app initialized but destroyed/downed before delivery leaves a stale one-shot proof; the next adoption with the same identity uses O_EXCL and fails "already exists" — a concrete state-dir race between guided adoption and lifecycle destroy. Fix once in `app_runtime_retirement.go`; the `destroy --all` gate (BF-46-5, 0428-329) is clean by reuse.

## Claim-gap receipt (2026-11-27)

- Plan PR #189 remains OPEN at head a20abbcf29fc486cb12a93afa413d5aec4d3808a. Its Akte records a local prework hop only, with no hosted product run, push, or merge; it reports two uncatalogued cmd/baha sources. This receipt carries that finding and leaves #189 open; it does not claim #1868 is qualified.

V2 claim published after live API, open PR #1868 head 57320af6949eaf8fc450205da87a4f6ba7166324, and develop 6944e8761af6f07b801f55e39bb9a5409226c10b verification; waiting for Coordinator GO before product changes.

Review-Beschluss: unabhängige technische Review freigegeben, keine Acceptance oder Merge-Freigabe. PR #1868 auf Head 42f2e204f25f6de195fdc5b8b854ffcbbffc3f0a; Run 46271217587 auf exaktem Head, Trusted Plan und PR Selected Checks rot. Pflicht-CI bleibt offen; Owner-Queue OQ-6.

Worker-END von Coordinator gegen Remote-Head 856eeb93e1 und beide Hosted-Runs verifiziert; die 321 Basiszeilen bleiben bytegleich, zwei eigene Zeilen ergänzt. Trusted Plan ist weiterhin rot (OQ-6). Status review zur unabhängigen Kandidatenprüfung, keine Acceptance.

## Historical evidence preserved — 2026-11-30

The original H-V46 report from Plan #133 is preserved at [the historical report](../evidence/hv46-never-delivered-proof-leak.md) with exact Plan-run provenance. Product PR #1868 remains open and is not accepted by this evidence.

## Superseded Plan PR disposition — 2026-11-30

Plan PR [#133](https://github.com/mcpdev80/baseharbor-plan/pull/133) was closed after its target evidence and seven additional historical task descriptions were preserved on main. Those descriptions and their read-only triage are in [legacy task disposition](../evidence/2026-11-30/legacy-task-disposition/README.md); several still need current-board disposition, and no old card numbers were reactivated. PR head `0fe8696fb3db8e00428d4c3e00829d9f6837f429` and its branch/history remain available, including other historical stack material. This closure does not accept or merge the associated product work.

## Historical pre-work report retained — 2026-11-30

Plan #189 head `a20abbcf29fc486cb12a93afa413d5aec4d3808a` contains the historical Lane pre-work report, now preserved verbatim at [Lane original report](../evidence/2026-11-30/plan-189/w382-original-akte.md). Its planner output concerns product #1868 head `57320af6949eaf8fc450205da87a4f6ba7166324` and historical develop `ea5218d72e263f21e79853b679af50074dab8c25`; it is not a current CI result. The historical claim that an Owner release-label authorization and separate baseline catalog change are mandatory is superseded by the same-PR policy and current #1894 implementation. The other changed report carries formatting-only changes; old task and generated-view snapshots must not overwrite current main. Preserve product PR #1868, its current owner/status, and all existing acceptance requirements. Retaining this report does not qualify or accept the product PR.

Plan [#189](https://github.com/mcpdev80/baseharbor-plan/pull/189) was closed as superseded after the original report was retained on main in `e4fc0640a`. Its unchanged head `a20abbcf29fc486cb12a93afa413d5aec4d3808a` and branch remain available. This closes only the historical Plan pre-work PR; product #1868 remains open and unaccepted.


## Coordinator correction-round dispatch — 2026-12-01

Owner CI PR #1894 is merged (`5d7386ffed4531afe264a4195271cd19f9c5cb73`) and current develop is `59205b274d004dc7c71bd6e114660e9c73440267`. The old #1868 head `856eeb93` is behind and its Trusted Plan/PR Selected Checks failed before this trusted-base fix. Fresh CLAIM_READY from Lane is verified; authorize only one normal `git merge origin/develop` transport onto the existing #1868 branch, then normal push and exact-head Hosted checks. Preserve the task’s exact row-only catalog scope; conflicts mean abort/STOP. No acceptance or merge.


## Coordinator disposition — wait on 0428-367 dispatcher correction — 2026-12-01

Worker Lane completed the ordinary develop merge and exact-head run, but required checks failed because the candidate-only dispatcher treated two trusted-base native gates as missing candidate declarations. The durable run and code-path diagnosis are in [0428-326 sync evidence](../evidence/2026-12-01/0428-326-sync.md). Park this card on 0428-367; when that fix is accepted, the existing PR owner must merge current develop normally and qualify the new exact head. No acceptance or merge.

2026-12-02 PO disposition from worker handoff 2819: Lane END_DONE and lane released; code/tests are present. Do not review or accept until the OQ-6 candidate gate failure is corrected and exact-head Hosted checks pass.

2026-12-02 PO disposition from worker handoff 2819: Lane END_DONE and lane released; product code/tests are present. No review or acceptance until the required executable declarations exist and exact-head Hosted checks pass.


## PO-Disposition after 0428-421 diagnosis — 2026-12-02

The previous Owner-only workflow blocker is superseded by exact read-only evidence: PR #1868 head `17f75e697bfbde56b91563b222eecb3f2e2b84cb` is BEHIND current `develop` `df7b974c0a3c4dc67d7595465f27bc710509acb8`; rebase integration lost trusted-native witness references, and a normal merge of `origin/develop` restores them. Return this existing PR task to Ready. On its existing branch, merge current `origin/develop` normally, preserve all changes, stop on semantic conflict, push normally, then observe all applicable checks at the exact new head to terminal. No force/cherry-pick, no edits to catalog/workflow/product scope, no acceptance or merge in this qualification round. Evidence: [0428-421 diagnosis](../evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md).

## vNext worker handoff

The worker advanced the existing #1868 branch to `4ea555ea092674002308257813a7e995212a364d` with a normal develop merge. Focused build, vet, Go tests and coverage validation passed locally. The worker handed off and released its seat. Status is Review. This round is limited to qualification under the existing card hold.


## Historical qualification status before current-base run — 2026-12-04

Before the current-base run began, #1868 remained on old base `df7b974c` and its previous candidate-gate failure predated the #1953 planner integration. At that point the card correctly stayed Planned while awaiting a current-base candidate. That historical status is superseded by the exact-head qualification below. The one-shot cleanup behavior remains distinct from #1929; retain the existing regression and scope without turning #1929 into a dependency.

## Current trusted coverage reconciliation — 2026-12-04

Core Develop [`67b33edca4d39848231b30fe68dcf632d52f5367`](https://github.com/mcpdev80/baseharbor/commit/67b33edca4d39848231b30fe68dcf632d52f5367) contains the exact trusted row `source.cmd.baha.app.runtime.retirement.go` for `cmd/baha/app_runtime_retirement.go`, with Docker and Podman data-capabilities plus guided surfaces and `runtime_specific: true`. Reuse that trusted row; the formerly proposed same-PR row for this path is a duplicate and must not be added again. The already authorized `source.cmd_baha_w341_never_delivered_retire_proof_test_go` row is the only new candidate catalog entry for #1868; preserve all other trusted rows and do not add mappings.

At that earlier point, Core [#1868](https://github.com/mcpdev80/baseharbor/pull/1868) was at `46fb41dced59c24f8cca29f3de4ae7c2daade5dc` with `e81f3da0f837efb440092f58750ca08a386765b6` in its ancestry. The product and test scope was reviewed independently. The [ordinary Hosted run](https://github.com/mcpdev80/baseharbor/actions/runs/47304625999) is evidence for that historical head only; it does not qualify the current candidate.

The [required check](https://github.com/mcpdev80/baseharbor/actions/runs/47304625999/job/144961321970), the five selected Atomic journeys and the four Native jobs passed. The CLI logs show that the W341 stop path retains ownership proof and retirement refuses mismatched proof. The result is tied to the previous Develop base. Fresh qualification on the integration base remains required.


## Exact-head qualification at 15:25 UTC — 2026-12-04

Core #1868 is Active at exact head `a6b0a0afe5795333e9e8ac29dfbbb049fcd9d6aa` on the protected #1927 merge `95a563d473a4f06237c6f890f716ebe22771f982`. The current diff covers `cmd/baha/app_lifecycle.go`, `cmd/baha/w138_destroy_never_delivered_test.go`, `cmd/baha/w341_never_delivered_retire_proof_test.go`, and the single authorized coverage row. Stop preserves the proof. Confirmed full reset consumes it only after cleanup and a successful audit. The existing failure-retention, foreign-proof, retry-receipt and `destroy --all` requirements still apply.

At 15:25 UTC, Hosted run [47361494492](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492) had passed all four CLI shards and six of the eight selected runtime jobs, including [Native Docker Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237458) and [Native Podman Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140237369). The [Atomic Docker](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139735) and [Atomic Podman](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145141139761) Data Capabilities jobs were running. Acceptance requires the terminal selected results and required check on this head.


## Stage-A review — 2026-12-04

Core #1868 was protected-merged as [6321dd9a79895f8b9472827b9f88c1f6f9f07441](https://github.com/mcpdev80/baseharbor/commit/6321dd9a79895f8b9472827b9f88c1f6f9f07441), with exact parents `95a563d473a4f06237c6f890f716ebe22771f982` and reviewed head `a6b0a0afe5795333e9e8ac29dfbbb049fcd9d6aa`, tree `c33d45980ae7e60b39cc719c0ae7b26495eedac9`. Hosted run [47361494492](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492) completed SUCCESS on that head/base; all eight existing runtime jobs and Required App 15368 job [145155711322](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145155711322) passed. The exact `shard-test-out` records passed: `TestW341NeverDeliveredStopThenFullReset` (CLI-0 [145140120726](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120726)); `TestW341NeverDeliveredRetireFailsClosedOnMismatchedProof` (CLI-2 [145140120757](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120757)); `TestW138NeverDeliveredCleanupFailureRetainsProof`, `TestW138NeverDeliveredForeignProofIsUnchanged` and `TestW138DestroyAfterRefusedApplyReturnsZero` (CLI-1 [145140120745](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120745)); `TestW138NeverDeliveredAuditFailureRetainsProof` (CLI-3 [145140120830](https://github.com/mcpdev80/baseharbor/actions/runs/47361494492/job/145140120830)). The exact #1868 head is bound through `merge_heads`; 0428-326 moves to Review for independent acceptance. No acceptance or broader product scope is claimed here; the four existing product/test paths and authorized coverage row remain unchanged.


## Stage B — live merge witness and acceptance — 2026-12-04

The live witness records Core #1868 as merged to `develop`: reviewed head `a6b0a0afe5795333e9e8ac29dfbbb049fcd9d6aa`, protected merge `6321dd9a79895f8b9472827b9f88c1f6f9f07441`, merged at `2026-12-04T15:35:31Z`. The exact-head Hosted qualification and required/runtime/test evidence are recorded above. This Stage-B disposition follows the explicit acceptance instruction after the protected merge and successful required checks; it closes this card's existing four-path scope and does not add product or catalog scope.
