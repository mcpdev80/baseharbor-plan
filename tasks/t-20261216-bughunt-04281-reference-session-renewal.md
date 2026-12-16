---
id: t-20261216-bughunt-04281-reference-session-renewal
type: bug
areas: [runtime, testing]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#221", "mcpdev80/baseharbor#2179"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-44 · Renew the managed owner during the reference journey
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49887362108/job/153739499954", "https://github.com/mcpdev80/baseharbor/actions/runs/49899689910/job/153782986409", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-reference-session-renewal · HF-44 · Renew the managed owner during the reference journey #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#221](https://github.com/mcpdev80/baseharbor-demo/pull/221), [baseharbor#2179](https://github.com/mcpdev80/baseharbor/pull/2179)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49887362108/job/153739499954), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49899689910/job/153782986409), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor-demo#221](https://github.com/mcpdev80/baseharbor-demo/pull/221), [baseharbor#2179](https://github.com/mcpdev80/baseharbor/pull/2179)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The native Podman reference passed 13 groups and the initial reconciliation no-op. The missing workload was applied, then Doctor required a new operator session. Failure, Backup/Restore and Full Destroy were blocked. Docker independently reached the SQL New wizard after the lifecycle and data checks, entered an interactive OIDC wait, and exceeded the PTY idle deadline.

## Acceptance

- Verify the pinned managed operator before SQL New, follow-up reconciliation reads and authenticated cleanup.
- Reauthenticate the existing fixture owner only. A different principal must fail closed, and a removed installation must stay removed.
- Keep the existing PTY budgets, exact ownership inventory, provider and candidate consent, and cleanup proofs.
- Verify expired-session reconciliation and exact-owner renewal with focused fixture regressions. Confirm both exact native reference journeys.

## Exact native acceptance

The prior Docker SQL New and Podman Reconciliation runs crossed the managed operator lifetime. The exact final native journeys verified renewed access for the original fixture owner and passed SQL New/Edit, reconciliation and teardown. The fixture regressions protect rejection of a foreign operator and retention of non-owned resources.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
