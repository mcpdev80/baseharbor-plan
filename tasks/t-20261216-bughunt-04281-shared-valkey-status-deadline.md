---
id: t-20261216-bughunt-04281-shared-valkey-status-deadline
type: bug
areas: [runtime, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2162", "mcpdev80/baseharbor#2163"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-39 · Complete shared Valkey isolation verification within app status
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49855612790", "https://github.com/mcpdev80/baseharbor/actions/runs/49855759630", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-shared-valkey-status-deadline · HF-39 · Complete shared Valkey isolation verification within app status #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2162](https://github.com/mcpdev80/baseharbor/pull/2162), [baseharbor#2163](https://github.com/mcpdev80/baseharbor/pull/2163)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49855612790), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49855759630), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2162](https://github.com/mcpdev80/baseharbor/pull/2162), [baseharbor#2163](https://github.com/mcpdev80/baseharbor/pull/2163)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The retained rootless Podman Demo passed the workload start and canonical route checks during Reconciliation, then the ordinary `app up demo` failed at final readiness. The standalone machine status also failed on shared Valkey because it could not verify cross-namespace denial. Doctor verified the same shared isolation on the same Target.

A focused timing probe against the real retained shared Valkey added bounded latency to native calls without modifying the denial commands. The 10-second budget expired at a real namespace denial response. With 30 seconds available, the same provider completed the real topology, authentication, owned namespace and cross-namespace probes in 21.448 seconds. The fixture used its own isolated scratch key for normal durable read/write verification.

## Acceptance

- Allow shared Valkey status to complete the existing multi-step ownership and isolation checks within a dedicated bounded budget.
- Keep the overall application status deadline and the ordinary Valkey budget. Require the actual denial evidence.
- Continue the existing Reconciliation and teardown flow on native Podman, and verify the protected Docker and Podman data checks on the final candidate.

## Test binding

`TestApplicationStatusTimeoutMatrixValues` binds shared and ordinary Valkey budgets. The retained Podman timing probe distinguishes timeout from a verified `NOPERM` response. The protected Data Capabilities gates execute the shared provider isolation paths.

## Exact native acceptance

The retained rootless Podman timing probe completed the real shared Valkey isolation checks within the new bounded status budget. The focused protected Docker and Podman data checks passed, and both final stock journeys completed Reconciliation.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
