---
id: t-20261126-hunt46-damaged-state-reserved-namespace
card_number: "0428-328"
card_short_title: "skip reserved damaged scan"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-328 · skip reserved damaged scan
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1869"]
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1869", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-04/0428-328-false-path-disposition.md"]
---

- [x] t-20261126-hunt46-damaged-state-reserved-namespace · 0428 hunt H-V46: DamagedDeploymentNamespace flags the reserved never-delivered namespace as damaged (low) #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1869](https://github.com/mcpdev80/baseharbor/pull/1869)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1869), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-04/0428-328-false-path-disposition.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1869](https://github.com/mcpdev80/baseharbor/pull/1869)  
**Source:** 
<!-- /generated:links -->

## Archived disposition — false path premise

Independent source-path review and live GitHub confirmation establish that this report described no writer-produced state. The proof writer stores `targets/<target>/never-delivered/<applicationID>/<environment>.json`; `DamagedDeploymentNamespace` scans the sibling `targets/<target>/deployments/` tree. A directory named `never-delivered` inside `deployments/` is a synthetic fixture, not the proof namespace. A blanket scan skip there could hide real damaged state and is not authorized.

Core #1869 was closed unmerged at its original head `467913b72f07ed9ee0ebbe3e981682e83753cbce`; no product code, regression test, or catalog row from its patch is to be salvaged. This card is closed/dropped from active planning, not product-accepted. The actual one-shot never-delivered proof work remains on [0428-326 / #1868](t-20261126-hunt46-never-delivered-proof-leak.md); it is separate and remains unaccepted. No remaining catalog dependency to #1918 arises from the discarded #1869 patch.

Full independently checked rationale: [0428-328 false-path disposition](../evidence/2026-12-04/0428-328-false-path-disposition.md).
