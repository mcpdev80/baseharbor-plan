---
id: t-20261213-r29-docker-desktop-probe
card_number: "0429-025"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2211"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2211"]
card_short_title: "Docker Desktop VM proof"
depends_on: [t-20261213-r29-darwin-host]
kanban_title: 0429-025 · Docker Desktop VM proof
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2211@8f80ec36388838067686f36f5333ceb478823d5a"]
---

- [x] t-20261213-r29-docker-desktop-probe · Docker Desktop VM proof #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2211](https://github.com/mcpdev80/baseharbor/pull/2211)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2211)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md)  
**Required by:** [core-822](core-822-macos-darwin-adapters.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2211](https://github.com/mcpdev80/baseharbor/pull/2211)  
**Source:** 
<!-- /generated:links -->

## Goal

Docker Desktop is classified as vm-isolated only when its endpoint, owner and effective VM capacity are verified.

## Scope and ownership

Own Docker Desktop provider discovery and observation; do not edit shared host APIs or Podman internals.

## Acceptance

D1/D2 tests reject mismatched or stopped VM, unsafe host path/socket access and unknown resource budget. Never infer safety from context names or physical RAM.

## Required checks

Existing provider conformance and targeted trusted Docker Desktop smoke.

Use the GitHub-hosted `macos-15` runner for targeted Darwin provider fixtures when applicable. It does not replace the separately trusted real Docker Desktop smoke.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
