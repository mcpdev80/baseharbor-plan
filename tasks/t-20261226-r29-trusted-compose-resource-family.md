---
id: t-20261226-r29-trusted-compose-resource-family
card_number: "0429-073"
card_short_title: "Trusted Compose inventory"
type: bug
areas: [testing, security, runtime]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Correct a genuine reusable protected CI policy defect for the Compose project resource inventory production seam. Exact existing…
kanban_title: 0429-073 · Trusted Compose inventory
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2256"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2256", "https://github.com/mcpdev80/baseharbor/actions/runs/51922481761/job/160533620493", "https://github.com/mcpdev80/baseharbor/commit/296160b3eb526ad87a02e05cc6b1800ccd061b14"]
merge_heads: ["mcpdev80/baseharbor#2256@54cc01f7bd275b061b76dd450154b8f05517cdc4"]
---

- [x] t-20261226-r29-trusted-compose-resource-family · Trusted Compose resource inventory family #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2256](https://github.com/mcpdev80/baseharbor/pull/2256)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2256), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/51922481761/job/160533620493), [proof 3](https://github.com/mcpdev80/baseharbor/commit/296160b3eb526ad87a02e05cc6b1800ccd061b14)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261225-r29-scoped-runtime-destroy-inventory](t-20261225-r29-scoped-runtime-destroy-inventory.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2256](https://github.com/mcpdev80/baseharbor/pull/2256)  
**Source:** 
<!-- /generated:links -->

## Goal

Correct a genuine reusable protected CI policy defect for the Compose project resource inventory production seam. Exact existing and newly added semantic implementation splits must inherit their required both-engine lifecycle, connectivity and data-capability gates from the trusted base, not from candidate-owned minima. All previously protected production families and unknown-source rejection remain unchanged. This is a separate policy defect approved by the owner; the existing 070 product fix remains one card/one PR/one CI and receives no exception.

## Scope and ownership

- Exact write paths: `scripts/validate-pr-gate-coverage.py`, `scripts/test_pr_gate_coverage.py`, `scripts/test_pr_gate_plan.py`, `scripts/test_pr_native_gate_plan.py`. Extend the already reviewed `trusted_native_family` and protected surface mapping with only anchored `internal/runtime/compose_resources.go` and explicitly reviewed `inventory`, `containers`, `networks`, `volumes` semantic split and `linux`, `darwin`, `windows` platform suffix combinations. No substring, arbitrary suffix/directory, `_test.go`, unknown or unrelated production path may inherit authority. Preserve exact existing path/component/minimum precedence, strict typed trusted engine/group/surface validation and additive candidate-only coverage invariants. No candidate-defined minima authority.
- Required protected family gates: `atomic/docker/lifecycle`, `atomic/podman/lifecycle`, `atomic/docker/connectivity`, `atomic/podman/connectivity`, `atomic/docker/data-capabilities`, `atomic/podman/data-capabilities`, plus separately defined `native/docker/data-capabilities` and `native/podman/data-capabilities`. Use exact protected engine-specific source gate surfaces and existing native check definitions. No workflow, variable, repository rule, protected base override, migration bypass, Go product source or 070 branch changes. No special-case PR/card/head whitelist, per-path bootstrap or second CI-only helper for #2253.
- Owner explicitly approved prioritizing this independent durable policy correction on 2026-12-26. Publish one ordinary product PR on its own branch through protected review and normal selected CI. Once accepted on develop, 070 uses its same existing #2253 with ordinary ancestry reconciliation; obsolete candidate-owned catalog/minima edits are not authority and must be reconciled only by its existing worker. Preserve all original 070 product tests and acceptance.

## Acceptance and required checks

- Focused coverage validator, trusted planner and native selector tests: exact existing and new semantic source splits resolve; unrelated/unknown/ambiguous, arbitrary suffix and test-spoof rejected; missing/duplicate/wrong engine/group/surface, candidate attempts to weaken or inject minima, and missing trusted selected gate fail closed. Existing protected mappings unchanged. Native selector requires exact trusted planner artifact and both native data-capabilities checks, not candidate-controlled gates.
- Ordinary protected self-landing route on current develop must resolve through existing `ci-policy`, `ci-executor-tests`, `pr-planner-tests`, `receipt-execution-tests` with no migration or approval variable. Require green hosted PR Selected Checks on the exact product PR head and record the Coordinator’s technical self-review and Owner-authorized acceptance under the repository’s protected PR process.
- Replay the exact four source/test paths from existing #2253 in an isolated prospective policy checkout (diagnostic only, not product acceptance or an integration claim); the trusted planner selects all six required atomic gates, existing Go validation checks, and native selector emits both engine-specific data-capabilities checks with no fallback or broad requirement. Preserve mandatory 070 original full real Demo Connectivity and cleanup acceptance on Docker and rootless Podman after the product worker rebases its same PR. This card itself does not claim those runtime tests were run or qualify the release.


**Test binding** — Existing check `pr-planner-tests` in hosted Core PR validation. The four CI paths in scope select this check on the Ready PR. Python unittest executes the following regression cases in the existing planner suite with a temporary Git fixture where needed:

- `TrustedNativeFamilyTests.test_compose_resource_inventory_family_exact_and_future_splits`
- `TrustedNativeFamilyTests.test_compose_resource_inventory_family_protected_connectivity_drift`
- `TrustedFamilyReplayTests.test_compose_resource_inventory_modified_and_added_plan_replay`
- `NativeGatePlanTests.test_compose_resource_inventory_native_requires_exact_trusted_routes`

## Evidence and dependencies

- Structural red reproduced on existing #2253 head `be473376e391b315844e1d6f7c859f0ce42e0b7b`, historical PR base `e8083c4b278d76347de164168dc211d9bafc2693`; protected controller rejects new production source minima for Compose resource inventory despite required real native test ownership. Candidate-owned old catalog and minima cannot grant themselves trusted authority. Current develop `a66bd5bc850879626614302663ac980660aea3d2` still lacks this reusable family.
- Source-only rebased candidate and independent local planner/validator/native selector replay are diagnostic; exact hosted normal product PR and review evidence must be appended after submission. Mandatory acceptance dependency of 070 and release gate 014; no expansion beyond frozen 0.4.29 genuine defect correction.

### Accepted on 2026-12-26

- Exact Core PR head `54cc01f7bd275b061b76dd450154b8f05517cdc4` passed the ordinary protected [Hosted CI run 51922481761](https://github.com/mcpdev80/baseharbor/actions/runs/51922481761) against develop `a66bd5bc850879626614302663ac980660aea3d2`. Workflow Policy, Trusted Plan, Native Gate Plan, focused Python, CI executor tests, PR planner tests, receipt execution tests and the required [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/51922481761/job/160533620493) completed successfully.
- The release coordinator completed the technical self-review under the Owner mandate. Focused local coverage, planner and native selector suites passed 108, 314 and 34 tests. An exact four-path replay of #2253 selected the six expected atomic gates, both native data-capability checks and five existing Go checks. Docker and rootless Podman product acceptance remains part of 0429-070.
- GitHub merged #2256 into protected `develop` as `296160b3eb526ad87a02e05cc6b1800ccd061b14`. The published merge has the exact reviewed head and target base as parents and the reviewed tree `a72fe68863e51bbabb09574949c9566cf0769a8b`.
