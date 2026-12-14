---
id: t-20261214-pre-admission-catalog-test-fixtures
card_number: "0428-439"
card_short_title: "isolate admission fixtures"
type: task
areas: [ci]
release: v0.4.28
version: ""
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: "The environment wizard and application-secret planner regressions exercise pre-admission behavior on any valid catalog,…"
kanban_title: "0428-439 · isolate admission fixtures"
priority: high
depends_on: [t-20261214-app-secret-native-qualification, t-20261214-environment-wizard-native-admission]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261214-pre-admission-catalog-test-fixtures · CI isolates pre-admission test fixtures from registered sources #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-app-secret-native-qualification](t-20261214-app-secret-native-qualification.md), [t-20261214-environment-wizard-native-admission](t-20261214-environment-wizard-native-admission.md)  
**Required by:** [t-20261114-r28-cli2-app-data](t-20261114-r28-cli2-app-data.md), [t-20261114-r28-cli2-wizard-env](t-20261114-r28-cli2-wizard-env.md)  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

The environment wizard and application-secret planner regressions exercise pre-admission behavior on any valid catalog, including after their source registrations land.

## Scope and acceptance

- Update only the test fixtures in `scripts/test_pr_gate_plan.py`. Remove the tested paths, their test-catalog component references and their minima from the temporary pre-admission fixtures. Preserve other catalog rows.
- Prove the existing positive and negative checks on both the registered product projection and the pre-registration base. Preserve the actual trusted planner, independent admission and runtime policy.
- **Test binding** — Existing `PR · Validation · pr-planner-tests` on a ready PR that changes the planner test file. Record successful exact-head required checks.
