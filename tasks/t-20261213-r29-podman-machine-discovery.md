---
id: t-20261213-r29-podman-machine-discovery
card_number: "0429-029"
card_short_title: "Podman Machine endpoint proof"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
depends_on: [t-20261213-r29-darwin-host]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2210"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2210"]
kanban_title: 0429-029 · Podman Machine endpoint proof
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2210@53b85b83f84a9077db1c235c0b2e4ce566d11558"]
---

- [x] t-20261213-r29-podman-machine-discovery · Podman Machine endpoint proof #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2210](https://github.com/mcpdev80/baseharbor/pull/2210)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2210)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md)  
**Required by:** [core-883](core-883-macos-quadlet-inside-podman-machine.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2210](https://github.com/mcpdev80/baseharbor/pull/2210)  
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
