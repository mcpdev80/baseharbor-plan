---
id: t-20261214-app-secret-native-qualification
card_number: "0428-438"
card_short_title: "qualify app secret backup"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: The selected PR checks exercise the existing OpenBao backup regression for changes to that test in 0428-064. The Trusted Plan…
kanban_title: "0428-438 · qualify app secret backup"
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

- [ ] t-20261214-app-secret-native-qualification · CI qualifies admitted app secret sources and the OpenBao backup regression #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-native-minima-candidate-replay](t-20261214-native-minima-candidate-replay.md)  
**Required by:** [t-20261114-r28-cli2-app-data](t-20261114-r28-cli2-app-data.md)  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

The selected PR checks exercise the existing OpenBao backup regression for changes to that test in [0428-064](t-20261114-r28-cli2-app-data.md). The Trusted Plan resolves the approved application-secret sources while retaining all existing authorization and runtime gates.

## Scope

- Keep the existing protected exact-PR/base/head admission rule. Bind only the scoped application-secret CLI, HTTP and MCP handlers, OpenBao sources and their paired tests.
- Route the existing `TestApplicationSecretBackupRestoreRealOpenBao` into the already-selected Docker data-capabilities job when the exact integration test changes and its catalog binding resolves. Keep the Podman data-capabilities job and every existing native check.
- Keep the change limited to trusted PR routing, the existing workflow/executor and focused tests. The product implementation and candidate catalog stay together under 0428-064.

## Acceptance

- Without exact admission, or when either native engine binding is missing, the Trusted Plan rejects the scoped production change.
- A diff that changes the OpenBao backup integration test requires its Docker data-capabilities binding and adds the named witness to that existing job. An unrelated diff leaves the job's test selection unchanged. Missing, skipped or failed execution of the selected witness fails the job.
- Record hosted validation for the exact CI correction. The named OpenBao witness and all independently required product checks must pass on the final product candidate before accepting 0428-064.

## Required checks

- **Test binding** — Existing required planner suite. `ApprovedNativeMinimaLifecycleResolutionTests.test_application_secret_routes_require_exact_admission_and_both_data_checks` and `NativeGatePlanTests.test_openbao_backup_regression_is_required_in_the_existing_docker_job` execute in `PR · Validation · pr-planner-tests` on the ready CI correction.
- Verify workflow policy, `PR · Trusted Plan`, the existing candidate checks and `PR Selected Checks` for the exact CI correction. Verify the named backup witness in `PR · Native · native/docker/data-capabilities` on the product candidate together with its other selected checks.
