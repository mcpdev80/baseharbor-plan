---
id: t-20261214-trusted-ha-native-registration
card_number: "0428-442"
card_short_title: Register HA recovery gates
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
priority: high
owner: ""
kanban_status: active
kanban_lane: active
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2029]
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-442 · Register HA recovery gates
---

- [ ] t-20261214-trusted-ha-native-registration · Register the trusted HA recovery gates #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2029](https://github.com/mcpdev80/baseharbor/pull/2029)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261129-trusted-plan-additive-coverage](t-20261129-trusted-plan-additive-coverage.md)  
**Priority:** high  
**PRs:** [baseharbor#2029](https://github.com/mcpdev80/baseharbor/pull/2029)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the Docker and rootless Podman HA cutover and rollback gates available from the trusted catalog so the existing PR workflow can select them for the exact sources that affect the recovery path.

## Accepted behavior

- Map `internal/coreupdate/ha_spilo_compose.go` to `native/docker/core-ha-cutover-rollback` and `native/podman/core-ha-cutover-rollback` while retaining the existing trusted data-capability obligations. Both Native jobs run `TestCoreHACutoverRollbackRuntimeAcceptance` through the existing Native executor.
- Verify that candidate omission or narrowing of the same source mapping cannot discard the trusted Native choices or the established obligations for a second changed path. Missing, skipped, or failed Native results must prevent the required final check from passing.
- Qualify the live HA recovery journey, including switchover and physical SQL rollback on both runtimes, under [0428-355](t-20261129-trusted-plan-additive-coverage.md).

## Required checks

- **Test binding** — Contract. Run `test_spilo_cutover_keeps_trusted_area_and_native_obligations` via `PR · Validation · pr-planner-tests` when the planner tests or gate registration change. Record the exact candidate and base, selected checks and required final result.
