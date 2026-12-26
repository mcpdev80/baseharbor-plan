---
id: t-20261226-r31-runtime-deployment-ownership
card_number: "0431-009"
card_short_title: "prove stable runtime ownership"
areas: [architecture, runtime]
type: architecture
release: v0.4.31
version: ""
parent: v0.4.31
priority: high
owner: ""
kanban_status: blocked
depends_on: [t-20261017-release-0-4-31-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2257"]
sources: []
blocker: "The documented runtime-provider handoff cannot distinguish two stable Deployments of the same application and environment in the same resolved scope."
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2257"]
kanban_title: 0431-009 · prove stable runtime ownership
---

- [ ] t-20261226-r31-runtime-deployment-ownership · Prove stable deployment ownership at the runtime boundary #task #release/v0-4-31 #status/blocked #view/blocked #area/architecture #area/runtime #kind/architecture
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2257](https://github.com/mcpdev80/baseharbor/pull/2257)  
    **Blocker:** The documented runtime-provider handoff cannot distinguish two stable Deployments of the same application and environment in the same resolved scope.  
    **Needs:** [t-20261017-release-0-4-31-updates](t-20261017-release-0-4-31-updates.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2257)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.31](../releases/v0.4.31.md)  
**Depends on:** [t-20261017-release-0-4-31-updates](t-20261017-release-0-4-31-updates.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2257](https://github.com/mcpdev80/baseharbor/pull/2257)  
**Source:** 
<!-- /generated:links -->

## Goal

Resolve the [v0.4.31 Kubernetes architecture proof](../releases/v0.4.31.md#boundaries-to-prove) and satisfy the [v0.5 pre-freeze architecture gate](../releases/v0.5.x.md#pre-freeze-architecture-gate). Historical proof [baseharbor#616](https://github.com/mcpdev80/baseharbor/pull/616) is the comparison point.

## Reproduction

Create two existing Core `DeploymentIdentity` values for the same stable ApplicationID and Environment under different Targets. Bind both Targets to the same runtime endpoint and existing scope. The current external Runtime Provider `ObserveRequest` and `DestroyRequest` identify the workload by application, environment and scope. Even if application is populated with the stable ApplicationID, those selectors collide while the Core DeploymentIDs differ. The mutation idempotency key cannot disambiguate observations.

## Acceptance

- Carry the existing stable DeploymentID through the semantic runtime workload and lifecycle requests, or prove an equivalent stable per-deployment ownership binding for every read and mutation using the current protocol.
- Preserve the existing portable Application Intent and Target model. Keep scope interpretation and resource UID checks in the adapter.
- Prove two deployments of the same ApplicationID and Environment in a shared scope stay distinct. Observe and withdraw one without affecting the other. Fail closed on absent, foreign or mismatched ownership and failed final inventory reads.
- Provide the exact candidate SHA, executable regression and mandatory CI result. Re-evaluate the proof on the final acceptance head.

## Test binding

Normal package auto-discovery applies to focused Go regression coverage when the fix is implemented. The architecture proof is a manually invoked namespace smoke with an isolated fixture and a read-only contract witness. It introduces no product CI gate or production provider.
