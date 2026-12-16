---
id: t-20261216-hotfix-release-impact-routing
type: bug
areas: [ci, release]
release: v0.4.28.1
version: ""
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2110"]
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261216-hotfix-release-impact-routing · Route managed onboarding and CLI changes through the release impact planner #task #release/v0-4-28-1 #status/active #view/active #area/ci #area/release #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2110](https://github.com/mcpdev80/baseharbor/pull/2110)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2110](https://github.com/mcpdev80/baseharbor/pull/2110)  
**Source:** 
<!-- /generated:links -->

## Goal

Resolve the actual hotfix delta to its existing affected checks before the release candidate is handed off for qualification.

## Reproduction and scope

- A local dry plan comparing the proposed v0.4.28.1 Core tree and exact Demo pin against the published v0.4.28 pair rejects five unmapped Core sources and the changed shared Demo test library. The protected ordinary pull-request checks use a separate planner and did not hit this rejection.
- Route the OpenBao operations to Core bootstrap and recovery, managed operator authorization to the affected Core, lifecycle and policy checks, and stack catalog changes to both guided runtimes. Route the managed Demo helper to the existing fixture owners.
- The shared Demo library is sourced by many gates. Preserve its default fail-closed behavior and the historical reporting-only route. Bind the reviewed addition of two helper functions to the exact Git blobs and the explicit consumers. Unknown blob changes must fail. Ordinary Core routing uses durable exact paths.

## Required checks

- **Test binding:** existing focused CI executor suite, which runs `scripts/test_pre_release_check_plan.py`. Cover exact paths, inherited gates on both runtimes, the approved shared-helper delta, and rejection of an unknown shared helper revision.
- Run the release selector locally against the immutable prior release and proposed exact source pair. Require a concrete selection with the affected native, policy and fixture checks. Verify the corrected routing in the protected hotfix branch check. This task does not run release qualification.

## Public status history and evidence

- 2026-12-16: The local check-only preview rejected `cmd/baha/openbao_operations.go`, `cmd/baha/operator_membership_provider.go`, `cmd/baha/operator_tenant_bootstrap.go`, `cmd/baha/stack_operations.go`, `internal/operatorauth/login.go` and Demo `tests/lib.sh`. With the proposed explicit routes the same release delta selects 25 existing gates. The 25 release selector tests and 19 final-release routing tests passed locally. No formal Pre-Release run was started.

- On 2026-12-16, the scoped correction entered the hotfix branch review in [Core #2110](https://github.com/mcpdev80/baseharbor/pull/2110). Selected workflow and executor verification is running.
