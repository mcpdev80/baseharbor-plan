---
id: t-20261216-bughunt-04281-demo-managed-owner-continuity
type: bug
areas: [ci, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#204"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-demo/actions/runs/49724437428", "https://github.com/mcpdev80/baseharbor-demo/commit/dd50da1052f9c2f40d79bd00644791c725a2e3a9", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-demo-managed-owner-continuity · HF-19 · Preserve the managed operator throughout the stock Demo #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#204](https://github.com/mcpdev80/baseharbor-demo/pull/204)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49724437428), [proof 2](https://github.com/mcpdev80/baseharbor-demo/commit/dd50da1052f9c2f40d79bd00644791c725a2e3a9), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor-demo#204](https://github.com/mcpdev80/baseharbor-demo/pull/204)  
**Source:** 
<!-- /generated:links -->

## Reproduction

After config-matrix and guided enroll a real managed operator, policy, connectivity, reconciliation and full destroy choose the standalone test-issuer setup in the same Target. That fixture refuses to add its descriptor when a Target already owns operator authentication. The backup/restore reconstruction also creates a fresh Core before any real owner has enrolled. An isolated regression executes all five shell entry points and reproduces the incorrect paths from the first corrected onboarding source.

## Acceptance

- Preserve managed operator verification for policy, connectivity, reconciliation and destroy in the full native journey. Enroll the first managed owner again after the owned Core rebuild in backup/restore.
- Keep the disposable X.509 authentication and external editor checks in the independent atomic paths. Preserve existing app, network, recovery and cleanup assertions.
- Run the existing fixture consent suite and confirm all affected stock groups on both engines against the corrected exact release pair.

## Evidence

The local regression failed in all five original paths and then passed, with 40 tests in the existing fixture suite. Protected Demo CI passed the existing selected acceptance groups and preserved the real standalone fixture checks. The tested tree is the exact Demo pin for the running release reference journeys. [Protected Demo CI](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49724437428)

## Exact native acceptance

Policy, connectivity, reconciliation, backup/restore and Full Destroy passed on both clean native engines with the managed operator. The backup/restore fixture exercised the managed enrollment after the owned rebuild. The protected standalone fixture tests retain the independent issuer checks.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
