---
id: core-820
card_number: "0429-003"
card_short_title: "Linux host paths and trust"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_lane: planned
kanban_summary: "Native Linux state paths, browser and trust behavior use the shared host boundary with unchanged outcomes."
kanban_status: planned
kanban_title: 0429-003 · Linux host paths and trust
depends_on: [core-819]
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#820"]
source_updated: "2026-10-15T16:50:29Z"
labels: [kind/feature, area/runtime, area/compatibility]
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-820 · Linux host paths and trust #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [core-819](core-819-architecture-host-interface-guard.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md)  
**Required by:** [core-821](core-821-wsl2-host-behavior-windows-boundaries.md), [core-823](core-823-tests-platform-conformance-support.md), [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#820](https://github.com/mcpdev80/baseharbor/issues/820)
<!-- /generated:links -->

## Goal

Native Linux state paths, browser and trust behavior use the shared host boundary with unchanged outcomes.

## Scope and ownership

Own Linux paths, browser and host trust adapters and their callers. Resource logic belongs to Linux capacity observation; Podman executor belongs to its own card. Do not require the future Mac executor for Linux acceptance.

## Acceptance

XDG/home, CA handling and browser/client behavior remain compatible. Docker and rootless Podman smoke execute on the changed Linux path; generic errors do not acquire Linux-specific policy.

## Required checks

Existing PR CI: host/trust unit tests and selected Linux runtime smoke on Docker and rootless Podman.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
