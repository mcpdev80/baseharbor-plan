---
id: t-20261213-r29-darwin-host
card_number: "0429-021"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: review
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2207"]
sources: []
blocker: ""
resolution: ""
evidence: []
card_short_title: "Darwin native host adapter"
depends_on: [core-819]
kanban_title: 0429-021 · Darwin native host adapter
kanban_lane: review
---

- [ ] t-20261213-r29-darwin-host · Darwin native host adapter #task #release/v0-4-29 #status/review #view/review #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2207](https://github.com/mcpdev80/baseharbor/pull/2207)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md)  
**Required by:** [core-883](core-883-macos-quadlet-inside-podman-machine.md), [t-20261213-r29-docker-desktop-probe](t-20261213-r29-docker-desktop-probe.md), [t-20261213-r29-podman-machine-discovery](t-20261213-r29-podman-machine-discovery.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2207](https://github.com/mcpdev80/baseharbor/pull/2207)  
**Source:** 
<!-- /generated:links -->

## Goal

Darwin uses native paths, browser, terminal and read-only trust status behind the shared contract.

## Scope and ownership

Own Darwin host adapters and tests; no Docker Desktop, Podman Machine, distribution changes or automatic Keychain trust. Reuse the secure handoff seam from the Darwin build card.

## Acceptance

Native arm64 conformance tests exercise paths, permissions, browser and manual trust status; Intel conformance where supported. No implicit trust mutation.

## Required checks

Existing hosted Darwin conformance; neither cross-build nor native adapter tests prove runtime support.

Use the GitHub-hosted `macos-15` runner for native Darwin host conformance.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
