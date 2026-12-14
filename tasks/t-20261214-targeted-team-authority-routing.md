---
id: t-20261214-targeted-team-authority-routing
card_number: "0428-452"
card_short_title: Route team acceptance
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2042]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2042@fa24e49a3c4a534b504a6a17badc687137188d33"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49394713360/job/152029426589", "https://github.com/mcpdev80/baseharbor/commit/8bcfe951cc95c8cc06314fcca7acd3c7fc6d5746"]
kanban_title: 0428-452 · Route team acceptance
---

- [x] t-20261214-targeted-team-authority-routing · Route the two-runtime team acceptance #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2042](https://github.com/mcpdev80/baseharbor/pull/2042)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49394713360/job/152029426589), [proof 2](https://github.com/mcpdev80/baseharbor/commit/8bcfe951cc95c8cc06314fcca7acd3c7fc6d5746)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2042](https://github.com/mcpdev80/baseharbor/pull/2042)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

The existing Targeted Atomic Gate accepts `runtime=both` for lifecycle and requires four repository revisions. Team acceptance needs the same existing workflow with `gate=team-authority` and exact Core and Demo revisions. Extend the targeted dispatch to build one exact candidate and require both native fixture jobs. Preserve the existing lifecycle route and its four-repository preflight.

## Required checks and acceptance

- **Test binding** — Existing targeted-ref workflow tests. `WorkflowWiring.test_team_authority_dispatch_binds_two_native_jobs_to_exact_sources` executes the resolver with exact input fixtures, asserts the two-job matrix, and rejects incompatible runtime and consumer inputs.
- Require the selected Core workflow and executor checks and a verified merge tree. Execute the real fixture through the separate [team acceptance card](t-20261018-r27-team-proof.md) on its exact Demo PR head.

## Exact integration evidence

Core [#2042](https://github.com/mcpdev80/baseharbor/pull/2042) at head `fa24e49a3c4a534b504a6a17badc687137188d33` passed the [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49394713360/job/152029426589). The protected [merge](https://github.com/mcpdev80/baseharbor/commit/8bcfe951cc95c8cc06314fcca7acd3c7fc6d5746) has the tested tree `c2872574fdc994aacd243702b10b0f48a37da6ce`. The separate Demo acceptance still requires both native fixture jobs.
