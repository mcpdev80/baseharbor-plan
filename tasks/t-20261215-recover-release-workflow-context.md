---
id: t-20261215-recover-release-workflow-context
card_number: "0428-459"
card_short_title: "Bind recovery workflow context"
type: task
areas: [ci]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: Use evaluated GitHub event values for the hosted recovery verifier in 0428-458. The first hosted check stopped before reading…
kanban_title: 0428-459 · Bind recovery workflow context
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2070"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49495419591/job/152372125291"]
---

- [ ] t-20261215-recover-release-workflow-context · Pass GitHub event context to the v0.4.28 recovery verifier #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2070](https://github.com/mcpdev80/baseharbor/pull/2070)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49495419591/job/152372125291)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Priority:** high  
**PRs:** [baseharbor#2070](https://github.com/mcpdev80/baseharbor/pull/2070)  
**Source:** 
<!-- /generated:links -->

## Goal

Use evaluated GitHub event values for the hosted recovery verifier in [0428-458](t-20261215-recover-release-artefact-binding.md). The first hosted check stopped before reading release evidence.

## Acceptance

- The protected recovery job receives the exact PR base and the read-only workflow token from GitHub.
- The existing workflow regression checks both expressions. The original qualification artifacts and the recovery verifier remain the evidence inputs.
- The ordinary selected workflow checks and the protected promotion recovery must pass.
