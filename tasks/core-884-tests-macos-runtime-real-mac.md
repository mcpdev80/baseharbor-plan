---
id: core-884
card_number: "0429-009"
card_short_title: "Real Mac runner smoke"
areas: [testing]
type: acceptance
release: backlog
version: ""
parent: backlog
owner: ""
kanban_lane: backlog
kanban_summary: Deferred out of v0.4.29 because hosted Darwin CI is the available verification path. Keep this as the separate real Apple…
kanban_status: backlog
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

- [ ] core-884 · Real Mac runner smoke #task #release/backlog #status/backlog #view/backlog #area/testing #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** backlog  
**Release:** [backlog](../releases/backlog.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#884](https://github.com/mcpdev80/baseharbor/issues/884)
<!-- /generated:links -->

## Goal

Deferred out of v0.4.29 because hosted Darwin CI is the available verification path. Keep this as the separate real Apple Silicon runtime qualification once a capable runner is available. It is not a release gate for v0.4.29 and does not authorize hardware or paid CI.

Register a managed bare-metal Apple Silicon runner with GitHub Actions and prove each engine with a short unattended smoke; a personal Mac is not required.

## Scope and ownership

Own runner registration and a minimal trusted-trigger smoke in the existing workflow. Verify host availability, engine licensing and reproducible setup before scheduling; no hosted macOS VM runtime substitute, personal credentials, fork PR execution, or hardware purchase authorization. A missing runner blocks only real Mac evidence.

## Acceptance

On the exact candidate, prove Docker Desktop and Podman Machine each start and answer, run one tiny pinned container with checked output and remove owned resources. Record runner, OS, engine, VM allocation, duration and cleanup. Target five minutes; enforce ten minutes per job. Missing engine or check is not PASS.

## Required checks

Existing trusted GitHub Actions smoke per engine; reuse prepared runner tooling. Coordinate the shared workflow with its current owner and use one PR/CI flow.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
