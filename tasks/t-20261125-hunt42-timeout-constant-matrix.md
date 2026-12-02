---
id: t-20261125-hunt42-timeout-constant-matrix
card_number: "0428-315"
card_short_title: "unify/align timeout constant"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: blocked
kanban_lane: blocked
kanban_summary: "One or two sentences: the observable outcome."
kanban_title: 0428-315 · unify/align timeout constant
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1882]
sources: []
blocker: "Hosted run 46868731087 on exact PR #1882 head a0df946adf0208f740a1ee688b870e3ea78decd7 failed: PR · Native gate plan says trusted planner artifact is stale or unresolved; PR · Candidate-added checks reports unresolved coverage for the in-scope paths internal/application/timeouts.go and internal/application/timeouts_test.go; PR · Affected Go packages fails TestEndToEndInstalledZshAndFishWrappers because zsh is absent from PATH in the CI job. The earlier claims of internal/application package test failures and runtimePermissionRequiresAttribution are withdrawn; they do not occur in this run. Keep blocked pending trusted-base planner disposition, release of the shared coverage file by 0428-306, and a CI-cell fix for zsh; then qualify all applicable checks at a fresh exact head."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46055569861", "https://github.com/mcpdev80/baseharbor/pull/1882", "https://github.com/mcpdev80/baseharbor/actions/runs/46868731087", "https://github.com/mcpdev80/baseharbor/pull/1882,https://github.com/mcpdev80/baseharbor/actions/runs/46868731087"]
---

- [ ] t-20261125-hunt42-timeout-constant-matrix · 0428 hunt H-V42: unify/align timeout constant matrix (tempo 10s vs verify; reconcile/readiness values) #task #release/v0-4-28 #status/blocked #view/blocked #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1882](https://github.com/mcpdev80/baseharbor/pull/1882)  
    **Blocker:** Hosted run 46868731087 on exact PR \#1882 head a0df946adf0208f740a1ee688b870e3ea78decd7 failed: PR · Native gate plan says trusted planner artifact is stale or unresolved; PR · Candidate-added checks reports unresolved coverage for the in-s…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46055569861), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1882), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46868731087), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1882,https://github.com/mcpdev80/baseharbor/actions/runs/46868731087)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1882](https://github.com/mcpdev80/baseharbor/pull/1882)  
**Source:** 
<!-- /generated:links -->

## Goal

One or two sentences: the observable outcome.

## Scope

- In scope: `cmd/baha/app_observe.go`, `internal/application/timeouts.go`, `internal/application/timeouts_test.go`, `internal/metrics/perses_contract_test.go`, `internal/metrics/perses_tempo_datasource.go`, `internal/objectstorage/runtime_resources_test.go`, `internal/objectstorage/seaweedfs.go`, `scripts/pr-gate-coverage.json`.
- Align only timeout values with identical semantics and document the resulting timeout matrix; preserve caller-specific budgets where the operations differ.
- Out of scope: unrelated lifecycle behavior, global runner timeout changes, workflow files, broad refactors, and any gate bypass.

## Acceptance

- Each criterion as a plain bullet. Do not use checkboxes here: only the card line above is a checkbox.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/app_observe.go`, `internal/application/timeouts.go`, `internal/application/timeouts_test.go`, `internal/metrics/perses_contract_test.go`, `internal/metrics/perses_tempo_datasource.go`, `internal/objectstorage/runtime_resources_test.go`, `internal/objectstorage/seaweedfs.go`.
- Shared files: `scripts/pr-gate-coverage.json`; wait until active 0428-306 releases the shared catalog before editing it. Do not resume the historical w402 worktree; use a fresh isolated worktree after reservation.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from hunt H-V42: timeout constants diverge (perses_tempo_datasource.go:66 10s vs perses_tempo_verify.go; objectstorage 120s/90s vs others). Produce single documented timeout matrix constant + align values where semantics identical; behavior-neutral.

## PO disposition — 2026-12-02

PR #1882 is OPEN/BEHIND at `78ab390579afeb483fb1c181ad9eb11e0e317ea3`, and its current eight-file diff matches the scoped timeout task. Clear the stale w400 owner; old w402 work remains historical under the clean-restart rule. Keep the card planned and unclaimed. The shared catalog path currently overlaps active #1874/0428-306, so Flash must wait for that lane's terminal run and release before dispatching this card. No CI rerun is authorized by this disposition.

2026-12-02 Luna disposition after w616 release: PR #1882 remains OPEN/BEHIND at remote head 78ab390579afeb483fb1c181ad9eb11e0e317ea3; Run 46055569861 at that head has PR Trusted Plan and PR Selected Checks FAILURE. The announced workers/evidence/w616-0428-315-315timeoutmatrix/EVIDENCE.md is not present in the shared workspace, so no successful candidate handoff is established. Keep the existing PR; restart in a fresh isolated lane from the current remote head, merge current develop normally and push with ls-remote verification, then observe Hosted checks at the new exact head to terminal. Do not run local tests; format/vet/build are non-test prechecks only. Preserve the released detached worktree and its untracked outputs; do not clean it or reuse it. Classify the 13 reported pre-existing internal/application failures with their actual hosted run evidence before any acceptance.

2026-12-02 PO disposition after w621 terminal evidence: lane released, candidate retained, no acceptance. In-scope evidence is preserved at coordinator/evidence/w621-0428-315-315observe.md. Work may resume after out-of-scope regression fixes land on develop and a new exact candidate is qualified.

2026-12-02 correction after Flash event 3175 and direct inspection of terminal job logs 143417032613, 143417032781, 143417032813. Prior PO note misattributed the failures to #1379/0428-291; this is withdrawn. Actual failed wrapper test: cmd/baha/context_terminal_test.go:467, zsh executable missing. No acceptance or bypass.
