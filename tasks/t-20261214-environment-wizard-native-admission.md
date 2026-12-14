---
id: t-20261214-environment-wizard-native-admission
card_number: "0428-437"
card_short_title: "bind admitted wizard sources"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "The Trusted Plan resolves the three new environment wizard sources in BaseHarbor #1999 when their exact candidate is…"
kanban_title: "0428-437 · bind admitted wizard sources"
priority: high
depends_on: [t-20261214-native-minima-candidate-replay]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2022]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2022@4bf66e9788203cad7b2801616479d9a831a1ef11"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49275031610", "https://github.com/mcpdev80/baseharbor/commit/ad3b11eaed08c5935bb2942ba8fccc6bc8426993"]
---

- [x] t-20261214-environment-wizard-native-admission · CI binds exact admitted wizard sources to Docker and Podman data checks #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2022](https://github.com/mcpdev80/baseharbor/pull/2022)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49275031610), [proof 2](https://github.com/mcpdev80/baseharbor/commit/ad3b11eaed08c5935bb2942ba8fccc6bc8426993)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-native-minima-candidate-replay](t-20261214-native-minima-candidate-replay.md)  
**Required by:** [t-20261114-r28-cli2-wizard-env](t-20261114-r28-cli2-wizard-env.md), [t-20261214-pre-admission-catalog-test-fixtures](t-20261214-pre-admission-catalog-test-fixtures.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2022](https://github.com/mcpdev80/baseharbor/pull/2022)  
**Source:** 
<!-- /generated:links -->

## Goal

The Trusted Plan resolves the three new environment wizard sources in [BaseHarbor #1999](https://github.com/mcpdev80/baseharbor/pull/1999) when their exact candidate is independently admitted and both existing native data-capabilities checks cover them.

## Scope

- Limit the CI correction to `scripts/pr-gate-plan.py` and its focused tests. Cover the added `cmd/baha/app_setup_env.go`, `cmd/baha/env_registry_authorization.go` and `cmd/baha/env_wizard.go` sources.
- Preserve the existing protected exact-PR/base/head admission rule, both native data-capabilities executors, the native environment-destroy checks and all other required routes. Product behavior and shared CLI registration remain in their owning tasks.

## Acceptance

- Without protected admission, or when either native data-capabilities binding is missing, the Trusted Plan rejects the source.
- Successful exact admission keeps Docker and Podman data-capabilities, both environment-destroy native jobs and the existing runtime and package checks. Unrelated paths and changed statuses retain existing rules.
- Record the exact CI correction head, successful hosted checks and Core Maintainer acceptance. The independent admission and product qualification for #1999 remain separate.

## Required checks

- **Test binding** — Existing required planner suite. `ApprovedNativeMinimaLifecycleResolutionTests.test_environment_wizard_admissions_require_both_exact_data_capability_checks` in `scripts/test_pr_gate_plan.py` runs in `PR · Validation · pr-planner-tests` when the planner or its tests change on a ready PR.
- Verify `PR · Trusted Plan`, the existing candidate checks and `PR Selected Checks` for the exact CI correction head. Verify the four selected native jobs and exact product evidence on #1999.

## Integration evidence

[BaseHarbor #2022](https://github.com/mcpdev80/baseharbor/pull/2022) passed its [existing required checks](https://github.com/mcpdev80/baseharbor/actions/runs/49275031610) at head `4bf66e9788203cad7b2801616479d9a831a1ef11`. The delegated Maintainer merged it as [Develop commit ad3b11ea](https://github.com/mcpdev80/baseharbor/commit/ad3b11eaed08c5935bb2942ba8fccc6bc8426993), with the same tree as the tested integration. [BaseHarbor #1999](https://github.com/mcpdev80/baseharbor/pull/1999) retains its own protected admission and qualification.
