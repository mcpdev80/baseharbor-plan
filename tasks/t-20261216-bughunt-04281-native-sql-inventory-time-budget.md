---
id: t-20261216-bughunt-04281-native-sql-inventory-time-budget
type: bug
areas: [runtime, testing]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: [mcpdev80/baseharbor-demo#218]
sources: []
kanban_status: active
kanban_lane: active
kanban_summary: ""
kanban_title: HF-42 · Deadline for the full native SQL ownership inventory
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49873806414/job/153690964545"]
---

- [ ] t-20261216-bughunt-04281-native-sql-inventory-time-budget · HF-42 · Deadline for the full native SQL ownership inventory #task #release/v0-4-28-1 #status/active #view/active #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor-demo#218](https://github.com/mcpdev80/baseharbor-demo/pull/218)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49873806414/job/153690964545)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor-demo#218](https://github.com/mcpdev80/baseharbor-demo/pull/218)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact hosted Podman reference passed Guided and Lifecycle. Inside Data Capabilities, the shared fixture contained multiple registered deployments and SQL providers. Its ordinary CLI helper killed the read-only installation ownership preview after 120 seconds, before the SQL lifecycle fixture could use the returned inventory.

## Acceptance

- Give only the read-only installation ownership preview a 300-second caller deadline. Keep ordinary reads on the existing deadline.
- Continue requiring exact container ownership, matching project labels and the persistent SQL data contract.
- Verify the production fixture caller sends the read-only preview and the ordinary Footprint caller keeps its deadline. Confirm the full native Podman lifecycle passes the affected SQL operation with the corrected Demo source.
