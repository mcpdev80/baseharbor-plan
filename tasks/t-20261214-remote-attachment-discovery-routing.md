---
id: t-20261214-remote-attachment-discovery-routing
card_number: "0428-453"
card_short_title: Route discovery correction
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: [t-20261214-remote-attachment-check-routing]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2041]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2041@38e2d7054d061e098db331938f1fea1aead17767"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49391333971/job/152017371816", "https://github.com/mcpdev80/baseharbor/commit/aae0194899fa6c5fac4b974f7359d5713fbe0367"]
kanban_title: 0428-453 · Route discovery correction
---

- [x] t-20261214-remote-attachment-discovery-routing · Route discovery correction #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2041](https://github.com/mcpdev80/baseharbor/pull/2041)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49391333971/job/152017371816), [proof 2](https://github.com/mcpdev80/baseharbor/commit/aae0194899fa6c5fac4b974f7359d5713fbe0367)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-remote-attachment-check-routing](t-20261214-remote-attachment-check-routing.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2041](https://github.com/mcpdev80/baseharbor/pull/2041)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

The [first exact 0428-441 run](https://github.com/mcpdev80/baseharbor/actions/runs/49389218563) passed both native onboarding and Observability jobs and public contracts. [CLI discovery](https://github.com/mcpdev80/baseharbor/actions/runs/49389218563/job/152008757060) failed because the operation description omitted the HTTP-only boundary. The product correction updates the description and its golden contract. Refresh the trusted planner digest for that exact patch while keeping the protected admission and all selected checks.

## Required checks and acceptance

Require the selected Core planner and policy checks and a verified merge tree. Run the existing full set of selected checks on the corrected 0428-441 PR head.

## Exact integration evidence

Core [#2041](https://github.com/mcpdev80/baseharbor/pull/2041) at head `38e2d7054d061e098db331938f1fea1aead17767` passed the [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49391333971/job/152017371816). The protected [merge](https://github.com/mcpdev80/baseharbor/commit/aae0194899fa6c5fac4b974f7359d5713fbe0367) has the tested tree `726a0f91813d20cc90a2409342b29c1bce050ec7`. Core #2040 still requires the checks on its corrected head.
