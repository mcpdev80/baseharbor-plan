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
kanban_status: planned
blocker: ""
kanban_lane: planned
kanban_summary: "The never-delivered proof at never-delivered/<applicationID>/<environment>.json is created by guided adoption…"
kanban_title: 0428-326 · consume never-delivered proof
priority: normal
depends_on: [t-20261201-trusted-base-candidate-gate-routing]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1868"]
sources: []
wait_reason: ""
resolution: ""
kanban_followup_needed: "The distinct one-shot cleanup contract remains owned here after #1929: consume the never-delivered proof only after successful cleanup/audit, retain it on failure, and preserve the authored application manifest. Do not count #1929 alone as closing this behavior or add a #1929 dependency. Existing #1868 is still OPEN at 4ea555ea092674002308257813a7e995212a364d on old base df7b974c; exact run 46944994966 failed Candidate-added checks because the two selected Docker/Podman data-capabilities IDs lack executable declarations. The local 4ef2d2d candidate is based on b4263688, not current develop e2d6abec. Normal-sync the existing PR and resolve its authorized executable route before returning to review; no broad gate/workflow change from this card."
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md", "https://github.com/mcpdev80/baseharbor/actions/runs/45884782982", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-326-1868/heal-round-1.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46271217587", "https://github.com/mcpdev80/baseharbor/actions/runs/46286862417", "https://github.com/mcpdev80/baseharbor/actions/runs/46286910972", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-326-sync.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md"]
active_pr: 1868
head_sha: 4ea555ea092674002308257813a7e995212a364d
kanban_scope: [cmd/baha/app_runtime_retirement.go, cmd/baha/w341_never_delivered_retire_proof_test.go, scripts/pr-gate-coverage.json]
kanban_acceptance: ["Continue only existing PR #1868 and its published remote branch. Fetch fresh origin/develop and recheck PR head and dependency. Integrate with a normal merge; stop on semantic conflict.", "Preserve the proof consumption behavior, focused regression coverage and exact previously authorized coverage rows. Run focused applicable checks only.", "Push normally to w341-0428-326-proofleak if the candidate is clean. No acceptance, merge into develop, new PR, workflow-wide dispatch or other write scope. Record the exact handoff."]
progress_source: symphony
---

- [ ] t-20261126-hunt46-never-delivered-proof-leak · 0428 hunt H-V46: the never-delivered destroy/retire path verifies but never consumes the one-shot proof (medium) #task #release/v0-4-28 #status/planned #view/planned #kind/task
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/45884782982), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-326-1868/heal-round-1.md), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46271217587), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/46286862417), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46286910972), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-326-sync.md), [proof 8](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261201-trusted-base-candidate-gate-routing](t-20261201-trusted-base-candidate-gate-routing.md)  
**Priority:** normal  
**PRs:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868)  
**Source:** 
<!-- /generated:links -->

## Goal

The never-delivered proof at `never-delivered/<applicationID>/<environment>.json` is created by guided adoption (`CreateNeverDeliveredProof`, O_EXCL) and consumed by the first successful deployment (`ConsumeNeverDeliveredProof`, `deployment_store.go:562`). On the never-delivered destroy/retire path (`app_runtime_retirement.go:57-86`, `verifyOwnershipWhenNoDeploymentRecord`) the proof is verified but never consumed. An app initialized but destroyed/downed before ever being delivered leaves a stale one-shot witness. This card makes that path consume the proof (and remove a now-empty `never-delivered/<applicationID>` dir) so the O_EXCL collision between the guided adoption flow and the lifecycle destroy flow cannot occur.

## Scope

- In scope:
  - `cmd/baha/app_runtime_retirement.go`: on the never-delivered retire branch, call `deployment.ConsumeNeverDeliveredProof(e.resolved.DeploymentIdentity)` after successful retirement (parallel to the existing `ReleaseApplicationProviderRegistryAt` + `recordApplicationAudit`), and remove a now-empty `never-delivered/<applicationID>` directory.
  - Regression test via the existing `runWithIO` deployment test harness (positive: proof file gone after never-delivered retire; negative: a pre-existing foreign proof keeps the path fail-closed on the verify gate, unchanged).
- Out of scope:
  - The `destroy --all` full-destroy gate: it reuses the app-destroy lifecycle path this card fixes; no separate change (see Dependencies, derivative card 0428-329).
  - The reserved-namespace structural guards (0428-327, 0428-328) — different seams.

## Ready requalification round — 2026-12-02

PR #1924 / task 0428-367 is merged to develop, so the recorded candidate-only dispatcher hold is cleared. Planning PR #189 is closed unmerged and is historical evidence only; #1868 is the sole active PR for this card. Dispatch this existing #1868 candidate for a fresh normal integration and exact-head qualification; refresh the live PR head, develop, dependencies, and claims immediately before branch work. The last verified candidate was `c7e4ec74cf0cc432aedc03dfa57d2590ac43d6a5` with old base `59205b274d004dc7c71bd6e114660e9c73440267`; both are historical inputs only. On the existing PR branch, merge current `origin/develop` normally, preserve all changes, and stop on semantic conflict. Push normally, then observe all applicable exact-head Hosted checks to terminal. Keep the existing same-PR source rows and the exact code/test scope below; no acceptance, review substitution, or merge.

## Same-PR CI correction — Owner directive 2026-11-29

- Keep this correction in the existing product PR. The product change, its tests/fixtures, and the required test/gate mapping stay together; do not create a separate pre-PR catalog change.
- This card owns only the following source rows in `scripts/pr-gate-coverage.json`:
- `source.cmd_baha_app_runtime_retirement_go` (`cmd/baha/app_runtime_retirement.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- `source.cmd_baha_w341_never_delivered_retire_proof_test_go` (`cmd/baha/w341_never_delivered_retire_proof_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- Preserve every existing catalog row. Do not edit `scripts/pr-gate-plan.py`, its validator, `.github/**`, or planner files handled by the Owner. The Owner is implementing the trusted-base planner fix; do not overlap that write-set.
- Shared-file integration: these row IDs are disjoint across their existing PRs. Each worker changes only its assigned IDs in its isolated branch. Before final qualification, integrate current `origin/develop` with ordinary `git merge origin/develop`, retain already landed rows, and push normally. No force push or cherry-pick. Flash coordinates any merge conflict and the order of develop integrations; each card's existing PR owner remains integration owner for its own candidate.
- Wait to launch fresh Hosted CI until the Owner's planner fix is available to the candidate. Then the PR owner runs and monitors the exact-head Trusted Plan, PR Selected Checks, and all task-required tests/gates through terminal status. Preserve prior evidence and avoid repeated unchanged runs.

## Acceptance

- The same-PR correction includes exactly the listed catalog row IDs, with both Docker and Podman capability surfaces and `runtime_specific: true`; no separate catalog PR or Owner-owned planner/workflow edits.

- The never-delivered retire branch consumes the one-shot proof (`ConsumeNeverDeliveredProof` called on the retire path) and removes a now-empty `never-delivered/<applicationID>` directory.
- The existing verify gate (`VerifyNeverDeliveredProof`) still fails closed on an existing runtime / mismatched / corrupt proof; consumption only removes a proof that this lane actually verified as consumed by the same identity.
- Positive regression (proof file absent after never-delivered retire) and negative (foreign proof keeps fail-closed) via the existing `runWithIO` deployment harness.
- Every required test is reachable by a real CI check in the same PR; test registered and mapped in the same PR (Gate Rule). Docker/Podman: n/a (no containers; pure state-file seam).
- Exact source SHA -> test ID -> mapped CI gate -> trigger -> actual run recorded in handoff.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/app_runtime_retirement.go`, the never-delivered proof harness in `internal/deployment/`.
- Derivative card 0428-329 (BF-46-5) shares this root cause; the `destroy --all` gate is clean by reuse once 0428-326 lands — do not double-fix.
- Shared files: n/a (single-repo seam).

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from hunt H-V46 (akte evidence/r28-welle6-2026-11-27/bughunt-hv46-state-lifecycle/ on origin/main 62de9bb74, anchor develop 2a141387d; re-verified against develop 384d857b5 at intake). BF-46-2 LIVE. `VerifyNeverDeliveredProof` (internal/deployment/never_delivered_proof.go:72) confirms the never-delivered state before clean retire; on the never-delivered branch of `verifyOwnershipWhenNoDeploymentRecord` (cmd/baha/app_runtime_retirement.go:57-86) the code releases provider registry state and records audit but never calls `deployment.ConsumeNeverDeliveredProof`. `ConsumeNeverDeliveredProof` is only called from `internal/deployment/deployment_store.go:562` (SaveDeploymentRecord) and the test. The proof path (`never_deliveredProofPath`, never_delivered_proof.go:21) is `never-delivered/<applicationID>/<environment>.json`. Consequence: an app initialized but destroyed/downed before delivery leaves a stale one-shot proof; the next adoption with the same identity uses O_EXCL and fails "already exists" — a concrete state-dir race between guided adoption and lifecycle destroy. Fix once in `app_runtime_retirement.go`; the `destroy --all` gate (BF-46-5, 0428-329) is clean by reuse.

## Claim-gap receipt (2026-11-27)

- Plan PR #189 remains OPEN at head a20abbcf29fc486cb12a93afa413d5aec4d3808a. Its Akte records a local prework hop only, with no hosted product run, push, or merge; it reports two uncatalogued cmd/baha sources. This receipt carries that finding and leaves #189 open; it does not claim #1868 is qualified.

V2 claim published after live API, open PR #1868 head 57320af6949eaf8fc450205da87a4f6ba7166324, and develop 6944e8761af6f07b801f55e39bb9a5409226c10b verification; waiting for Flash GO before product changes.

Review-Beschluss: unabhängige technische Review freigegeben, keine Acceptance oder Merge-Freigabe. PR #1868 auf Head 42f2e204f25f6de195fdc5b8b854ffcbbffc3f0a; Run 46271217587 auf exaktem Head, Trusted Plan und PR Selected Checks rot. Pflicht-CI bleibt offen; Owner-Queue OQ-6.

Worker-END von Flash gegen Remote-Head 856eeb93e1 und beide Hosted-Runs verifiziert; die 321 Basiszeilen bleiben bytegleich, zwei eigene Zeilen ergänzt. Trusted Plan ist weiterhin rot (OQ-6). Status review zur unabhängigen Kandidatenprüfung, keine Acceptance.

## Historical evidence preserved — 2026-11-30

The original H-V46 report from Plan #133 is preserved at [the historical report](../evidence/hv46-never-delivered-proof-leak.md) with exact Plan-run provenance. Product PR #1868 remains open and is not accepted by this evidence.

## Superseded Plan PR disposition — 2026-11-30

Plan PR [#133](https://github.com/mcpdev80/baseharbor-plan/pull/133) was closed after its target evidence and seven additional historical task descriptions were preserved on main. Those descriptions and their read-only triage are in [legacy task disposition](../evidence/2026-11-30/legacy-task-disposition/README.md); several still need current-board disposition, and no old card numbers were reactivated. PR head `0fe8696fb3db8e00428d4c3e00829d9f6837f429` and its branch/history remain available, including other historical stack material. This closure does not accept or merge the associated product work.

## Historical pre-work report retained — 2026-11-30

Plan #189 head `a20abbcf29fc486cb12a93afa413d5aec4d3808a` contains the historical w382 pre-work report, now preserved verbatim at [w382 original report](../evidence/2026-11-30/plan-189/w382-original-akte.md). Its planner output concerns product #1868 head `57320af6949eaf8fc450205da87a4f6ba7166324` and historical develop `ea5218d72e263f21e79853b679af50074dab8c25`; it is not a current CI result. The historical claim that an Owner release-label authorization and separate baseline catalog change are mandatory is superseded by the same-PR policy and current #1894 implementation. The other changed report carries formatting-only changes; old task and generated-view snapshots must not overwrite current main. Preserve product PR #1868, its current owner/status, and all existing acceptance requirements. Retaining this report does not qualify or accept the product PR.

Plan [#189](https://github.com/mcpdev80/baseharbor-plan/pull/189) was closed as superseded after the original report was retained on main in `e4fc0640a`. Its unchanged head `a20abbcf29fc486cb12a93afa413d5aec4d3808a` and branch remain available. This closes only the historical Plan pre-work PR; product #1868 remains open and unaccepted.


## Luna correction-round dispatch — 2026-12-01

Owner CI PR #1894 is merged (`5d7386ffed4531afe264a4195271cd19f9c5cb73`) and current develop is `59205b274d004dc7c71bd6e114660e9c73440267`. The old #1868 head `856eeb93` is behind and its Trusted Plan/PR Selected Checks failed before this trusted-base fix. Fresh CLAIM_READY from w476 is verified; authorize only one normal `git merge origin/develop` transport onto the existing #1868 branch, then normal push and exact-head Hosted checks. Preserve the task’s exact row-only catalog scope; conflicts mean abort/STOP. No acceptance or merge.


## Luna disposition — wait on 0428-367 dispatcher correction — 2026-12-01

Worker w476 completed the ordinary develop merge and exact-head run, but required checks failed because the candidate-only dispatcher treated two trusted-base native gates as missing candidate declarations. The durable run and code-path diagnosis are in [0428-326 sync evidence](../evidence/2026-12-01/0428-326-sync.md). Park this card on 0428-367; when that fix is accepted, the existing PR owner must merge current develop normally and qualify the new exact head. No acceptance or merge.

2026-12-02 PO disposition from Flash handoff 2819: w601 END_DONE and lane released; code/tests are present. Do not review or accept until the OQ-6 candidate gate failure is corrected and exact-head Hosted checks pass.

2026-12-02 PO disposition from Flash handoff 2819: w601 END_DONE and lane released; product code/tests are present. No review or acceptance until the required executable declarations exist and exact-head Hosted checks pass.


## PO-Disposition after 0428-421 diagnosis — 2026-12-02

The previous Owner-only workflow blocker is superseded by exact read-only evidence: PR #1868 head `17f75e697bfbde56b91563b222eecb3f2e2b84cb` is BEHIND current `develop` `df7b974c0a3c4dc67d7595465f27bc710509acb8`; rebase integration lost trusted-native witness references, and a normal merge of `origin/develop` restores them. Return this existing PR task to Ready. On its existing branch, merge current `origin/develop` normally, preserve all changes, stop on semantic conflict, push normally, then observe all applicable checks at the exact new head to terminal. No force/cherry-pick, no edits to catalog/workflow/product scope, no acceptance or merge in this qualification round. Evidence: [0428-421 diagnosis](../evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md).

## vNext worker handoff

The worker advanced the existing #1868 branch to `4ea555ea092674002308257813a7e995212a364d` with a normal develop merge. Focused build, vet, Go tests and coverage validation passed locally. The worker handed off and released its seat. Status is Review. This round is limited to qualification under the existing card hold.


## Current reclassification — 2026-12-04

The previous Review lane implied a reviewable, current qualified candidate. That is not true: #1868 is still on an old base and the exact hosted run fails candidate gate declaration. The implementation’s one-shot cleanup behavior is a distinct product contract after #1929; retain its existing regression and scope without turning #1929 into a dependency. The next state is planned pending current-base sync and an authorized executable path for the already-selected native IDs.
