---
id: t-20261213-r29-wsl-detection
card_number: "0429-019"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2202"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2202"]
card_short_title: "WSL2 detection and capacity"
depends_on: [core-819]
kanban_title: 0429-019 · WSL2 detection and capacity
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2202@1098014c7155cda62693dbb168184ddf23522309"]
---

- [x] t-20261213-r29-wsl-detection · WSL2 detection and capacity #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2202](https://github.com/mcpdev80/baseharbor/pull/2202)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2202)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md)  
**Required by:** [core-821](core-821-wsl2-host-behavior-windows-boundaries.md), [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2202](https://github.com/mcpdev80/baseharbor/pull/2202)  
**Source:** 
<!-- /generated:links -->

## Goal

The CLI distinguishes genuine WSL2 from native Windows and reports usable runtime capacity.

## Scope and ownership

Own WSL2 host/topology probes and fixtures. Model missing distro/runtime, unavailable systemd, Docker Desktop integration vs local Linux engines, Windows-mounted paths and insufficient capacity. No native Windows runtime claim.

## Acceptance

Typed errors name the safe next action. Host RAM never substitutes for the effective WSL2 budget; no implicit privileged fallback. Native Windows conformance complements but does not replace genuine WSL2 evidence.

## Required checks

Existing PR CI: hosted Windows/Linux conformance plus the targeted genuine WSL2 probe where available.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
