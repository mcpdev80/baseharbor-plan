---
id: t-20261201-diagnose-349-oras-bootstrap
card_number: "0428-371"
card_short_title: "diagnose Podman ORAS step"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-371 · diagnose Podman ORAS step
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1893]
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence:
  - https://github.com/mcpdev80/baseharbor/actions/runs/46557545604
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-349-run-46557545604.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md
---

- [x] t-20261201-diagnose-349-oras-bootstrap · CI: diagnose Podman ORAS bootstrap install failure #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1893](https://github.com/mcpdev80/baseharbor/pull/1893)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46557545604), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-349-run-46557545604.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1893](https://github.com/mcpdev80/baseharbor/pull/1893)  
**Source:** 
<!-- /generated:links -->

## Archived diagnosis

Historical diagnosis: the official pinned ORAS v1.3.6 asset request received HTTP 618 although the pin and asset were valid. This is an external/transient observation, not an established source defect. Preserve the revisit condition in 0428-349: reconsider only after prerequisites and current-head qualification if the failure recurs.

## Consolidated into

- [0428-349](t-20261125-hunt47-config-mutation-migration-parity.md)
