---
id: t-20261201-diagnose-1922-pr-context
card_number: "0428-368"
card_short_title: "diagnose 1922 event split"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-368 · diagnose 1922 event split
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1922]
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46547655450", "https://github.com/mcpdev80/baseharbor/actions/runs/46545814431", "https://github.com/mcpdev80/baseharbor/actions/runs/46537026927", "https://github.com/mcpdev80/baseharbor/actions/runs/46537027021", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md"]
---


- [x] t-20261201-diagnose-1922-pr-context · CI: diagnose PR 1922 event-specific failures #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46545814431), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46537026927), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46537027021), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
**Source:** 
<!-- /generated:links -->

## Archived diagnosis

Historical event split: the pull_request zsh/fish wrapper failure and workflow_dispatch company-dev fixture failure were distinct; /tmp audit warnings were not their test assertions. #1922 was later closed unmerged after #1906 superseded the app-exec change. Preserve the shell prerequisite in 0428-420 and the Perses isolation result in 0428-370.

## Consolidated into

- [0428-322 / #1906](t-20261125-hunt45-app-exec-exit-collision.md)
- [0428-370 / #1925](t-20261201-perses-companydev-test-isolation.md)
- [0428-420](t-20261202-affected-go-shells.md)
