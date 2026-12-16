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
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-demo/pull/204"]
---

- [ ] t-20261216-bughunt-04281-demo-managed-owner-continuity · HF-19 · Preserve the managed operator throughout the stock Demo #task #release/v0-4-28-1 #status/active #view/active #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#204](https://github.com/mcpdev80/baseharbor-demo/pull/204)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-demo/pull/204)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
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
