---
id: t-20261216-hotfix-ci-operatorauth-mixed-runtime-coverage
type: bug
areas: [ci]
release: v0.4.28.1
version: ""
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
early: true
---

- [ ] t-20261216-hotfix-ci-operatorauth-mixed-runtime-coverage · Preserve independent runtime checks with operator authentication changes #task #release/v0-4-28-1 #status/active #view/active #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

The trusted PR planner must retain all catalog-required checks when an operator authentication change also touches an independent runtime surface.

## Scope and acceptance

- A local trusted preview using the exact HF-15 and HF-16 heads reported `atomic/docker/identity` in the catalog reasons but omitted it from the exported matrix. The [HF-16 original selected run](https://github.com/mcpdev80/baseharbor/actions/runs/49696206807) executed that gate. An isolated operator-auth change must keep its existing Docker and Podman lifecycle coverage.
- Preserve independent catalog-selected checks and the existing narrow operator-auth lifecycle route. Unknown paths and untrusted or stale inputs must remain fail closed. Keep exact candidate verification and the required aggregate.
- Follow the [hotfix CI efficiency card](t-20261216-hotfix-ci-integration-efficiency.md). Verify the mixed identity scenario without introducing a larger matrix or re-running checks that retain valid authenticated evidence.

## Required checks

- **Test binding:** existing PR planner regression check. Cover the operator-auth source alone, alongside Keycloak identity source, alongside independently selected data-capabilities, and unknown or unrelated source.
- Preview the exact shared identity candidate through both trusted planners. Required runtime checks must appear in the actual protected CI run before integration.

## Public status history and evidence

- 2026-12-16: Reproduced during integration preparation after comparing the merged [CLI pilot](https://github.com/mcpdev80/baseharbor/pull/2102), [HF-15](https://github.com/mcpdev80/baseharbor/pull/2095) and [HF-16](https://github.com/mcpdev80/baseharbor/pull/2098). The shared identity candidate remains unpublished.
