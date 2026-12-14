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
kanban_status: closed
kanban_lane: closed
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2029]
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2029@12c6214150339015010a25bf73d8937347a200e5"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49352962411/job/151879149642", "https://github.com/mcpdev80/baseharbor/actions/runs/49352962411/job/151894308656", "https://github.com/mcpdev80/baseharbor/commit/710a78192bdd4bfa0a2616c49387aa652132c1bf"]
kanban_title: 0428-442 · Register HA recovery gates
---

- [x] t-20261214-trusted-ha-native-registration · Register the trusted HA recovery gates #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2029](https://github.com/mcpdev80/baseharbor/pull/2029)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49352962411/job/151879149642), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49352962411/job/151894308656), [proof 3](https://github.com/mcpdev80/baseharbor/commit/710a78192bdd4bfa0a2616c49387aa652132c1bf)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261129-trusted-plan-additive-coverage](t-20261129-trusted-plan-additive-coverage.md)  
**Owner:** unassigned  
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

## Acceptance evidence

[BaseHarbor #2029](https://github.com/mcpdev80/baseharbor/pull/2029) passed on head `12c6214150339015010a25bf73d8937347a200e5` and Develop base `d6791cebb85cc4319e60b5f51afb12c29a0f3ce5`. The [planner suite](https://github.com/mcpdev80/baseharbor/actions/runs/49352962411/job/151879149642) ran `scripts/test_pr_ci_fallback.py`, which contains the registered Spilo regression. Initial source selection retained the Docker and Podman data-capability gates for the catalog and executor changes. The two native data-capability jobs and the two selected Atomic data-capability jobs passed with the [required final check](https://github.com/mcpdev80/baseharbor/actions/runs/49352962411/job/151894308656).

The tested integration `309f181fe3ecb696aeab29727a76c7ca999c3173` and the [Develop merge](https://github.com/mcpdev80/baseharbor/commit/710a78192bdd4bfa0a2616c49387aa652132c1bf) have the same tree. Live HA switchover and physical rollback on both runtimes remain part of [0428-355](t-20261129-trusted-plan-additive-coverage.md).
