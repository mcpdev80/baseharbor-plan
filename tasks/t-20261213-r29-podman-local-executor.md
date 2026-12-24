---
id: t-20261213-r29-podman-local-executor
card_number: "0429-018"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2203"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2203"]
card_short_title: "Local Quadlet executor seam"
depends_on: [core-819]
kanban_title: 0429-018 · Local Quadlet executor seam
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2203@6991e387f2346ad6209a0c75c777a5bfddf1a864"]
---

- [x] t-20261213-r29-podman-local-executor · Local Quadlet executor seam #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2203](https://github.com/mcpdev80/baseharbor/pull/2203)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2203)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md)  
**Required by:** [core-883](core-883-macos-quadlet-inside-podman-machine.md), [t-20261224-r29-podman-backend-workload-start](t-20261224-r29-podman-backend-workload-start.md), [t-20261224-r29-podman-multi-capability-observation](t-20261224-r29-podman-multi-capability-observation.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2203](https://github.com/mcpdev80/baseharbor/pull/2203)  
**Source:** 
<!-- /generated:links -->

## Goal

The existing rootless Quadlet implementation uses a narrow local executor without changing behavior.

## Scope and ownership

Own command/file operations inside internal/providers/runtime/podman and their tests. Keep Quadlet/systemd out of the host contract. No Mac machine implementation.

## Acceptance

Existing units and command order are identical; rootless Linux lifecycle and cleanup pass. Test safe resolution of the unit directory and XDG_RUNTIME_DIR.

## Required checks

Existing PR CI: Podman provider conformance and rootless Quadlet lifecycle.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
