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
kanban_summary: Register a managed bare-metal Apple Silicon runner with GitHub Actions and prove each engine with a short unattended smoke; a…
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

Register a managed bare-metal Apple Silicon runner with GitHub Actions and prove each engine with a short unattended smoke; a personal Mac is not required.

## Scope and ownership

Own runner registration and a minimal trusted-trigger smoke in the existing workflow. Verify host availability, engine licensing and reproducible setup before scheduling; no hosted macOS VM runtime substitute, personal credentials, fork PR execution, or hardware purchase authorization. A missing runner blocks only real Mac evidence.

## Acceptance

On the exact candidate, prove Docker Desktop and Podman Machine each start and answer, run one tiny pinned container with checked output and remove owned resources. Record runner, OS, engine, VM allocation, duration and cleanup. Target five minutes; enforce ten minutes per job. Missing engine or check is not PASS.

## Required checks

Existing trusted GitHub Actions smoke per engine; reuse prepared runner tooling. Coordinate the shared workflow with its current owner and use one PR/CI flow.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
