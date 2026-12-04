---
id: t-20261201-diagnose-1922-company-dev-provisioning
card_number: "0428-369"
card_short_title: "trace company-dev fixture"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: "0428-369 · trace company-dev fixture"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1922]
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46547655450", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md"]
  - https://github.com/mcpdev80/baseharbor/actions/runs/46547655450
  - https://github.com/mcpdev80/baseharbor/actions/runs/46545814431
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md
---

- [x] t-20261201-diagnose-1922-company-dev-provisioning · CI: trace company-dev fixture setup #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46545814431), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md)  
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

Historical diagnosis: both Perses cells omitted test-target isolation and inherited the runner default. The corrective requirement was transferred to 0428-370 and accepted on merged #1925. No separate company-dev product change remains in this diagnosis.

## Consolidated into

- [0428-370 / #1925](t-20261201-perses-companydev-test-isolation.md)
