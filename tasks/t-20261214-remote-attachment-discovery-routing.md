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
kanban_status: active
kanban_lane: active
priority: high
depends_on: [t-20261214-remote-attachment-check-routing]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2041]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-453 · Route discovery correction
---

- [ ] t-20261214-remote-attachment-discovery-routing · Route discovery correction #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2041](https://github.com/mcpdev80/baseharbor/pull/2041)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-remote-attachment-check-routing](t-20261214-remote-attachment-check-routing.md)  
**Required by:** [t-20261214-remote-checkout-attachment](t-20261214-remote-checkout-attachment.md)  
**Priority:** high  
**PRs:** [baseharbor#2041](https://github.com/mcpdev80/baseharbor/pull/2041)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

The [first exact 0428-441 run](https://github.com/mcpdev80/baseharbor/actions/runs/49389218563) passed both native onboarding and Observability jobs and public contracts. [CLI discovery](https://github.com/mcpdev80/baseharbor/actions/runs/49389218563/job/152008757060) failed because the operation description omitted the HTTP-only boundary. The product correction updates the description and its golden contract. Refresh the trusted planner digest for that exact patch while keeping the protected admission and all selected checks.

## Required checks and acceptance

Require the selected Core planner and policy checks and a verified merge tree. Run the existing full set of selected checks on the corrected 0428-441 PR head.
