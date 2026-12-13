---
id: core-883
card_number: "0429-008"
card_short_title: "Mac Podman Machine Dev Local"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_lane: planned
kanban_summary: A Mac arm64 user can run and clean up one Dev Local application using the existing Quadlet flow inside Podman Machine.
kanban_status: planned
kanban_title: 0429-008 · Mac Podman Machine Dev Local
depends_on: [t-20261213-r29-podman-local-executor, t-20261213-r29-darwin-host, core-884, t-20261114-r28-cli-command-semantics]
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#883"]
source_updated: "2026-10-15T16:49:24Z"
labels: [kind/feature, area/runtime, area/compatibility]
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-883 · Mac Podman Machine Dev Local #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md), [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md), [core-884](core-884-tests-macos-runtime-real-mac.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md), [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md), [core-884](core-884-tests-macos-runtime-real-mac.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#883](https://github.com/mcpdev80/baseharbor/issues/883)
<!-- /generated:links -->

## Goal

A Mac arm64 user can run and clean up one Dev Local application using the existing Quadlet flow inside Podman Machine.

## Scope and ownership

Own only the Podman Machine adapter and its integration. Use the existing Quadlet/systemd realization through a provider-internal executor; no second Compose or generic remote-exec surface.

## Acceptance

Real init/plan/up/status/doctor/logs/sql/cache/owned destroy pass. Units match the local executor. Prove stopped/missing machine, mismatched endpoint/owner, insufficient capacity and unsafe file sharing produce actionable diagnostics. Canonical HTTPS and manual trust work.

## Required checks

Existing trusted real-Mac Podman Machine route plus affected Linux Quadlet regression.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
