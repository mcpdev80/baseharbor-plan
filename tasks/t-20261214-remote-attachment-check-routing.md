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
kanban_status: active
kanban_lane: active
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2039]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-451 · Route workstation checks
---

- [ ] t-20261214-remote-attachment-check-routing · Route remote attachment checks #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2039](https://github.com/mcpdev80/baseharbor/pull/2039)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261214-remote-checkout-attachment](t-20261214-remote-checkout-attachment.md)  
**Priority:** high  
**PRs:** [baseharbor#2039](https://github.com/mcpdev80/baseharbor/pull/2039)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Recognize the exact authenticated remote attachment change in the trusted planner. Require the existing public contract and native onboarding checks for Docker and rootless Podman. Keep the existing protected admission and reject a different source delta.

## Required checks and acceptance

- **Test binding** — Existing PR planner validation. `ExactRemoteAttachmentPatchTests.test_requires_matching_source_admission_and_complete_delta` checks the expected candidate and rejection of changed scope or missing admission.
- Require the selected policy and planner checks and a verified merge tree. The attachment implementation still needs its separate protected Core PR and actual native checks.
