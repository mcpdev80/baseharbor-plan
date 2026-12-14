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
kanban_status: active
kanban_lane: active
kanban_summary: "The Trusted Plan resolves the three new environment wizard sources in BaseHarbor #1999 when their exact candidate is…"
kanban_title: "0428-437 · bind admitted wizard sources"
priority: high
depends_on: [t-20261214-native-minima-candidate-replay]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261214-environment-wizard-native-admission · CI binds exact admitted wizard sources to Docker and Podman data checks #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-native-minima-candidate-replay](t-20261214-native-minima-candidate-replay.md)  
**Required by:** [t-20261114-r28-cli2-wizard-env](t-20261114-r28-cli2-wizard-env.md)  
**Priority:** high  
**PRs:** none  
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
