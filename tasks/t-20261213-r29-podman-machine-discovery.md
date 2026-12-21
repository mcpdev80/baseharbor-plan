---
id: t-20261213-r29-podman-machine-discovery
card_number: "0429-029"
card_short_title: "Podman Machine endpoint proof"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_status: planned
depends_on: [t-20261213-r29-darwin-host]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
kanban_title: 0429-029 · Podman Machine endpoint proof
---

- [ ] t-20261213-r29-podman-machine-discovery · Podman Machine endpoint proof #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md)  
**Required by:** [core-883](core-883-macos-quadlet-inside-podman-machine.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

The Podman provider accepts a Machine endpoint only when the selected VM and ownership match.

## Scope and ownership

Own the provider-specific Podman Machine observation and fixture files, not command execution, Quadlet writes or the shared host contract. Keep discovery tests separate from the Linux executor seam.

## Acceptance and required checks

Hosted Darwin fixtures prove correct selection and reject missing/stopped machine, unknown or mismatched ownership/endpoint and unsafe sharing with actionable errors. No live Mac or runtime support claim. Existing focused Darwin CI.

Use the GitHub-hosted `macos-15` runner for native Darwin provider discovery fixtures.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules). Own one implementation PR and its existing CI flow.
