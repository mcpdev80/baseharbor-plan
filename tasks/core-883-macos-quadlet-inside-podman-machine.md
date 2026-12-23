---
id: core-883
card_number: "0429-008"
card_short_title: "Darwin Podman Machine adapter"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Verify the provider-internal Podman Machine adapter contract on hosted Darwin while preserving the existing Linux Quadlet…
kanban_status: closed
kanban_title: 0429-008 · Darwin Podman Machine adapter
depends_on: [t-20261213-r29-podman-local-executor, t-20261213-r29-darwin-host, t-20261114-r28-cli-command-semantics, t-20261213-r29-podman-machine-discovery]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2215"]
sources: ["mcpdev80/baseharbor#883"]
source_updated: "2026-10-15T16:49:24Z"
labels: [kind/feature, area/runtime, area/compatibility]
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2215"]
merge_heads: ["mcpdev80/baseharbor#2215@b0695e46db4486f4f9250a7fc955ad3b2eaafea1"]
---

- [x] core-883 · Darwin Podman Machine adapter #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2215](https://github.com/mcpdev80/baseharbor/pull/2215)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2215)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md), [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md), [t-20261213-r29-podman-machine-discovery](t-20261213-r29-podman-machine-discovery.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2215](https://github.com/mcpdev80/baseharbor/pull/2215)  
**Source:** [baseharbor#883](https://github.com/mcpdev80/baseharbor/issues/883)
<!-- /generated:links -->

## Goal

Verify the provider-internal Podman Machine adapter contract on hosted Darwin while preserving the existing Linux Quadlet realization.

## Scope and ownership

Own only Podman Machine execution of the existing Quadlet realization, using the separate Machine endpoint proof and the merged local executor seam. Do not edit endpoint discovery or add a new implementation of Quadlet.

## Acceptance

Hosted Darwin fixtures prove that known owned VM endpoints receive the exact existing unit write/start/remove calls; invalid endpoints never receive an operation. Verify local parity using the existing real rootless Linux Podman regression. Live Mac runtime is deferred to core-884.

## Required checks

Existing targeted GitHub-hosted Darwin adapter check and existing Linux rootless Podman regression. No hosted Mac runtime VM.

Use the GitHub-hosted `macos-15` runner for the Darwin fixture checks. Do not start a runtime VM there.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
