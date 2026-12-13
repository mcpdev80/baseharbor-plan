---
id: core-884
card_number: "0429-009"
card_short_title: "Real Mac runner smoke"
areas: [testing]
type: acceptance
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_lane: queued
kanban_summary: "A dedicated Apple Silicon runner proves both selected engines can start, report capacity and clean up."
kanban_status: planned
kanban_title: 0429-009 · Real Mac runner smoke
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#884"]
source_updated: "2026-10-15T16:49:18Z"
labels: [kind/acceptance, area/runtime, area/evidence, area/compatibility]
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-884 · Real Mac runner smoke #task #release/v0-4-29 #status/planned #view/queued #area/testing #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned  
    **Later release** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** queued  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [core-822](core-822-macos-darwin-adapters.md), [core-883](core-883-macos-quadlet-inside-podman-machine.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#884](https://github.com/mcpdev80/baseharbor/issues/884)
<!-- /generated:links -->

## Goal

A dedicated Apple Silicon runner proves both selected engines can start, report capacity and clean up.

## Scope and ownership

Own runner registration and a minimal trusted-trigger smoke using the existing workflow surface. Coordinate its workflow write after any overlapping Darwin build workflow edit. No fork PR execution, shared personal credentials or full product journey.

## Acceptance

Record hardware availability, Docker Desktop licensing decision, trusted trigger, engine/OS versions and effective VM allocation. Smoke cleanup passes for both Docker Desktop and Podman Machine. A missing Mac is a real blocker for this lane only.

## Required checks

Existing trusted smoke lane, not fork PR CI. Where configuration is needed, use one PR and the same smoke route.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
