---
id: t-20261216-bughunt-04281-native-sql-retirement-inventory
type: bug
areas: [runtime, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: ["mcpdev80/baseharbor", "mcpdev80/baseharbor-demo"]
prs: []
sources: []
kanban_status: active
kanban_lane: active
kanban_summary: ""
kanban_title: HF-35 · Complete confirmed native SQL capability removal
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163"]
---

- [ ] t-20261216-bughunt-04281-native-sql-retirement-inventory · HF-35 · Complete confirmed native SQL capability removal #task #release/v0-4-28-1 #status/active #view/active #area/cli #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact Docker reference journey passed Guided and Lifecycle on Core `971aa78f312b816699a2e25c80b7c7aa5fd27c1f` and Demo `af32dff59f7c942a0d3ffbb93b36a40fb493677e`. Data Capabilities created an application-scoped PostgreSQL provider and seeded its data. After Edit acknowledged removal and the CLI received the exact source candidate confirmation, the workload became ready and Apply returned “Provider consumer inventory is incomplete or damaged.” That aborts the required SQL removal, re-add and provider-switch lifecycle. The precise inventory stage is under investigation. [Docker reference job](https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163)

The historical [0428-350](t-20261125-hunt47-deleted-deployment-dangling-binding.md) concerns stale registry bindings after a deployment is removed. This case starts with a live deployment and an approved capability retirement.

## Acceptance

- Restore the supported SQL removal, re-add and provider-switch sequence through the existing New/Edit and confirmed Apply entry points.
- Require verified ownership and the applicable exact consent. Preserve the recorded SQL data, sibling shared provider and data, and the fixture's foreign paused container and volume.
- Verify the existing Data Capabilities group on Docker and Podman and record the exact protected source and develop integration.

## Test binding

The existing Demo Data Capabilities gate runs `tests/data-capabilities/new_edit.py` in the full native Docker and Podman reference journeys and in the selected native release checks. Record additional product regression coverage on the resolved implementation.
