---
id: t-20261216-bughunt-04281-demo-managed-owner-prompts
type: bug
areas: [ci, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#203"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49721450790", "https://github.com/mcpdev80/baseharbor/actions/runs/49721489376", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-demo-managed-owner-prompts · HF-18 · Complete both managed owner setup prompts in the stock Demo #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#203](https://github.com/mcpdev80/baseharbor-demo/pull/203)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49721450790), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49721489376), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor-demo#203](https://github.com/mcpdev80/baseharbor-demo/pull/203)  
**Source:** 
<!-- /generated:links -->

## Reproduction

Both targeted full journeys reached Core readiness on the first pinned pair and then failed in the first stock group, config-matrix. The fixture answered the tenant defaults and waited for an authorization URL while the CLI was waiting for a separate operator-configuration answer. The fixture also gave the provider less time than Core’s managed readiness budget.

## Acceptance

- Exercise tenant defaults, operator configuration and managed provider selection in order. Verify the generated issuer CA from the isolated fixture Target, real registration and an OAuth callback.
- Keep independent bounds for prompt and provider readiness. Report safe phase names with credential and authorization values excluded.
- Check the prompt sequence and fixture trust path locally. Verify all stock groups on clean rootless Docker and Podman with the exact updated Core and Demo pin.

## Evidence

The focused fixture suite passed locally, and protected Demo CI accepted the prompt and trust-path corrections at the exact source head. The merge is integrated on Demo develop. Both clean reference journeys still require the final pair, including HF-19. [Protected Demo CI](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49723066144) · [Demo merge](https://github.com/mcpdev80/baseharbor-demo/commit/9e2744c9e18e4e5515814b0711a8625e4c553be2)

## Exact native acceptance

Both clean stock Config Matrix and Guided flows completed real Keycloak authorization from the isolated Target, including mismatched callback rejection and the successful delayed private callback. The existing protected Demo fixture suite covers the separate setup prompts and Target trust.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
