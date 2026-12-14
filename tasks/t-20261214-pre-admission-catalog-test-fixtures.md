---
id: t-20261214-pre-admission-catalog-test-fixtures
card_number: "0428-439"
card_short_title: "isolate admission fixtures"
type: task
areas: [ci]
release: v0.4.28
version: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "The environment wizard and application-secret planner regressions exercise pre-admission behavior on any valid catalog,…"
kanban_title: "0428-439 · isolate admission fixtures"
priority: high
depends_on: [t-20261214-app-secret-native-qualification, t-20261214-environment-wizard-native-admission]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2025]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2025@cda40f694659e64b669e0f88ab4b786e919fb423"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49277819899", "https://github.com/mcpdev80/baseharbor/commit/a6620b9e4203690564694963495fe02bb6c9c35d"]
---

- [x] t-20261214-pre-admission-catalog-test-fixtures · CI isolates pre-admission test fixtures from registered sources #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2025](https://github.com/mcpdev80/baseharbor/pull/2025)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49277819899), [proof 2](https://github.com/mcpdev80/baseharbor/commit/a6620b9e4203690564694963495fe02bb6c9c35d)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-app-secret-native-qualification](t-20261214-app-secret-native-qualification.md), [t-20261214-environment-wizard-native-admission](t-20261214-environment-wizard-native-admission.md)  
**Required by:** [t-20261114-r28-cli2-app-data](t-20261114-r28-cli2-app-data.md), [t-20261114-r28-cli2-wizard-env](t-20261114-r28-cli2-wizard-env.md), [t-20261214-unified-cli-trusted-admission](t-20261214-unified-cli-trusted-admission.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2025](https://github.com/mcpdev80/baseharbor/pull/2025)  
**Source:** 
<!-- /generated:links -->

## Goal

The environment wizard and application-secret planner regressions exercise pre-admission behavior on any valid catalog, including after their source registrations land.

## Scope and acceptance

- Update only the test fixtures in `scripts/test_pr_gate_plan.py`. Remove the tested paths, their test-catalog component references and their minima from the temporary pre-admission fixtures. Preserve other catalog rows.
- Prove the existing positive and negative checks on both the registered product projection and the pre-registration base. Preserve the actual trusted planner, independent admission and runtime policy.
- **Test binding** — Existing `PR · Validation · pr-planner-tests` on a ready PR that changes the planner test file. Record successful exact-head required checks.

## Integration evidence

[BaseHarbor #2025](https://github.com/mcpdev80/baseharbor/pull/2025) passed [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49277819899/job/151613478697) on exact head `cda40f694659e64b669e0f88ab4b786e919fb423`. The delegated Maintainer merged it as [Develop commit a6620b9e](https://github.com/mcpdev80/baseharbor/commit/a6620b9e4203690564694963495fe02bb6c9c35d), with the tested tree.
