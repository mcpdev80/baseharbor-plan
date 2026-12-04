---
id: t-20261120-gate-catalog-ci-fast-check
card_number: 0428-205
card_short_title: "Gate catalog: ci-fast-check"
type: bug
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Requalify the existing atomic/static/ci-fast-check route on an exact BaseHarbor develop commit and publish the result. The…
kanban_title: "0428-205 · Gate catalog: ci-fast-check"
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/47233000997", "https://github.com/mcpdev80/baseharbor/actions/runs/47233000997/job/144705657591"]
kanban_repository: mcpdev80/baseharbor-plan
kanban_scope: [evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md]
kanban_acceptance: ["Read the current BaseHarbor develop SHA and verify that atomic/static/ci-fast-check is registered for v0.4.28, dispatched by pre-release-runtime-suite, and uses scripts/ci-fast-check.sh as its sole test-selection source.", Run the existing supported static ci-fast-check route against the exact recorded develop SHA. The run must execute the uncatalogued-test regression and demonstrate its expected missing-catalog-ID failure behavior within the regression harness., "Record the exact test ID, catalog row, workflow trigger, candidate SHA, run URL, and actual outcome. Do not rely on historical PR #1746 evidence.", "Write only the specified evidence file in baseharbor-plan and publish it after python3 scripts/plan.py render and python3 scripts/plan.py check pass. Do not modify product code, workflows, or open a replacement PR."]
blocked_by: [t-20261203-pre-release-static-matrix-expansion]
---

- [x] t-20261120-gate-catalog-ci-fast-check · 0428-205 · Wire ci-fast-check into the release gate catalog #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/47233000997), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47233000997/job/144705657591)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Blocker follow-ups:** [t-20261203-pre-release-static-matrix-expansion](t-20261203-pre-release-static-matrix-expansion.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Requalify the existing `atomic/static/ci-fast-check` route on an exact BaseHarbor `develop` commit and publish the result. The qualification covers this static route. The release-wide static matrix is tracked separately in [0428-425](t-20261203-pre-release-static-matrix-expansion.md).

## Acceptance

- Verify the v0.4.28 catalog entry and confirm that the reusable Pre-Release executor invokes `scripts/ci-fast-check.sh` as its sole test-selection source.
- Run the existing hosted selector on the recorded `develop` SHA. The check must exercise the regression that reports an uncatalogued static gate with its ID and remediation.
- Publish the exact trigger, selected check, test identifier and result in the [qualification record](../evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md).

## Acceptance record

The existing Pre-Release workflow was dispatched with `only_gates=atomic/static/ci-fast-check` at Core `653b909a4141a8923caa966bf6ef3b8853330c03` using the pinned Demo source. The selected job ran `scripts/ci-fast-check.sh` and passed all 361 tests. The script runs `scripts.test_pre_release_check_plan`, including `ReleaseCheckPlanTests.test_uncatalogued_static_gate_fails_with_id_and_fix`. The hosted unittest output reports the suite total. The independent review confirmed the exact SHA, selected job, script execution and published evidence. [Hosted run](https://github.com/mcpdev80/baseharbor/actions/runs/47233000997), [static job](https://github.com/mcpdev80/baseharbor/actions/runs/47233000997/job/144705657591).

The 2026-12-02 Owner decision re-scoped this card to evidence only for the existing gate. PR #1746 closed without merge. PRs #1761, #1771 and #1774 are historical references. Earlier runs and Owner scope decisions remain available in the [qualification record](../evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md) and [card history](https://github.com/mcpdev80/baseharbor-plan/commits/main/tasks/t-20261120-gate-catalog-ci-fast-check.md).
