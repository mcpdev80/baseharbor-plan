---
id: t-20261214-remote-attachment-check-routing
card_number: "0428-451"
card_short_title: Route workstation checks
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
prs: [mcpdev80/baseharbor#2039]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2039@d48831636a76454622f1f5e0bd29c4d003571c5b"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49388387481/job/152007181030", "https://github.com/mcpdev80/baseharbor/commit/7974b3c27faec57142a83e8d8cd00797f8c7a172"]
kanban_title: 0428-451 · Route workstation checks
---

- [x] t-20261214-remote-attachment-check-routing · Route remote attachment checks #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2039](https://github.com/mcpdev80/baseharbor/pull/2039)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49388387481/job/152007181030), [proof 2](https://github.com/mcpdev80/baseharbor/commit/7974b3c27faec57142a83e8d8cd00797f8c7a172)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261214-remote-attachment-discovery-routing](t-20261214-remote-attachment-discovery-routing.md), [t-20261214-remote-checkout-attachment](t-20261214-remote-checkout-attachment.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2039](https://github.com/mcpdev80/baseharbor/pull/2039)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Recognize the exact authenticated remote attachment change in the trusted planner. Require the existing public contract and native onboarding checks for Docker and rootless Podman. Keep the existing protected admission and reject a different source delta.

## Required checks and acceptance

- **Test binding** — Existing PR planner validation. `ExactRemoteAttachmentPatchTests.test_requires_matching_source_admission_and_complete_delta` checks the expected candidate and rejection of changed scope or missing admission.
- Require the selected policy and planner checks and a verified merge tree. The attachment implementation still needs its separate protected Core PR and actual native checks.

## Exact integration evidence

Core PR [#2039](https://github.com/mcpdev80/baseharbor/pull/2039) at head `d48831636a76454622f1f5e0bd29c4d003571c5b` passed the [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49388387481/job/152007181030). The protected [merge](https://github.com/mcpdev80/baseharbor/commit/7974b3c27faec57142a83e8d8cd00797f8c7a172) has the tested tree `4a5cb6c98402a2f721981ef338ab69aab8871439`. The attachment implementation still requires its protected admission and native results.
