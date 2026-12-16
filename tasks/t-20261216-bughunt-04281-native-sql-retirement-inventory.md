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
prs: ["mcpdev80/baseharbor#2159", "mcpdev80/baseharbor#2158"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-35 · Complete confirmed native SQL capability removal
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163", "https://github.com/mcpdev80/baseharbor/actions/runs/49844319338", "https://github.com/mcpdev80/baseharbor/actions/runs/49844283158", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-native-sql-retirement-inventory · HF-35 · Complete confirmed native SQL capability removal #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49844319338), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49844283158), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact Docker reference journey passed Guided and Lifecycle on Core `971aa78f312b816699a2e25c80b7c7aa5fd27c1f` and Demo `af32dff59f7c942a0d3ffbb93b36a40fb493677e`. Data Capabilities created an application-scoped PostgreSQL provider and seeded its data. After Edit acknowledged removal and the CLI received the exact source candidate confirmation, the workload became ready and Apply returned “Provider consumer inventory is incomplete or damaged.” That aborts the required SQL removal, re-add and provider-switch lifecycle. The precise inventory stage is under investigation. [Docker reference job](https://github.com/mcpdev80/baseharbor/actions/runs/49812047287/job/153471529163)

The historical [0428-350](t-20261125-hunt47-deleted-deployment-dangling-binding.md) concerns stale registry bindings after a deployment is removed. This case starts with a live deployment and an approved capability retirement.

The focused Docker diagnostic reproduced the error after the new workload was ready. The approved PostgreSQL removal had one selected native container and the exact Target, but shared Prometheus could not reconstruct its existing Compose definition. Its protected source snapshot had dropped the workload-only source's verification mode, so a new reconstruction expected a scrape network that the active definition had correctly omitted. The corrected reader preserves the mode in new snapshots and recovers the canonical workload-only source in existing snapshots. It still requires the exact protected provider definition and verified runtime ownership. The focused regression reproduced the original mismatch, then passed against both snapshot forms. The retained Docker Target passed the same approved removal with the corrected application binary and proceeded to re-add the capability.

The same Docker run passed the rest of the Data Capabilities group. The real New/Edit sequence switched to the shared provider and back to the original application provider. Its result verified both SQL markers, the sibling application's data and binding, the foreign paused container and volume, CLI/JSON/MCP parity, and unchanged state after Cancel and No. Consented platform teardown preserved the foreign test sentinel until the separate receipt-bound removal. The dedicated engine reported no remaining test containers, volumes or custom networks and stopped.

The retained Podman lab reached the same removal with a different refusal. Its existing Quadlet source directory had mode `0775`, so the protected observer rejected the directory before reading the completed Core PostgreSQL initializer receipt. The installed files matched the renderer and systemd reported the successful owned completion. Removing group-write access from the lab directory made the existing observer verify that receipt. The test resumes the same accepted candidate with the existing ownership checks.

## Acceptance

- Restore the supported SQL removal, re-add and provider-switch sequence through the existing New/Edit and confirmed Apply entry points.
- Require verified ownership and the applicable exact consent. Preserve the recorded SQL data, sibling shared provider and data, and the fixture's foreign paused container and volume.
- Verify the existing Data Capabilities group on Docker and Podman and record the exact protected source and develop integration.

## Test binding

The existing Demo Data Capabilities gate runs `tests/data-capabilities/new_edit.py` in the full native Docker and Podman reference journeys and in the selected native release checks. Record additional product regression coverage on the resolved implementation.

## Exact native acceptance

Both exact Data Capabilities journeys passed confirmed removal, re-add and both provider changes. The stock regression verifies the SQL markers, sibling application, foreign paused resources and CLI/JSON/MCP parity.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
