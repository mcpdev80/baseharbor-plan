---
id: t-20261201-diagnose-1928-podman-native-coverage
card_number: "0428-384"
card_short_title: "diagnose PR 1928 Podman native"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-384 · diagnose PR 1928 Podman native
priority: "normal"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1928]
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1928", "https://github.com/mcpdev80/baseharbor/actions/runs/46695403323"]
---

- [x] t-20261201-diagnose-1928-podman-native-coverage · CI: diagnose PR 1928 Podman native coverage gap #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1928](https://github.com/mcpdev80/baseharbor/pull/1928)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1928), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46695403323)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1928](https://github.com/mcpdev80/baseharbor/pull/1928)  
**Source:** 
<!-- /generated:links -->

## Archived diagnosis

Historical evidence diagnosis: the old #1928 run passed Docker but skipped Podman, so it did not provide same-head Podman proof. Preserve the existing Owner-controlled rootless Podman route and no-workflow-change boundary in 0428-293. The old run is not current qualification evidence.

## Consolidated into

- [0428-293](t-20261116-r28-bug-destroy-diagnostics.md)
