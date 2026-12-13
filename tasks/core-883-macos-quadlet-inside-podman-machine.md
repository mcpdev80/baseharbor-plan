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
kanban_summary: Verify the provider-internal Podman Machine adapter contract on hosted Darwin while preserving the existing Linux Quadlet…
kanban_status: planned
kanban_title: 0429-008 · Mac Podman Machine Dev Local
depends_on: [t-20261213-r29-podman-local-executor, t-20261213-r29-darwin-host, t-20261114-r28-cli-command-semantics]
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
    **Needs:** [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md), [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md), [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#883](https://github.com/mcpdev80/baseharbor/issues/883)
<!-- /generated:links -->

## Goal

Verify the provider-internal Podman Machine adapter contract on hosted Darwin while preserving the existing Linux Quadlet realization.

## Scope and ownership

Own the machine adapter only. Use existing Quadlet/systemd units through the provider executor; no second realization or generic remote-exec surface. Treat Mac runtime behavior as unverified until the separate follow-up.

## Acceptance

On hosted Darwin, use a fake machine endpoint to prove identical unit rendering, correct provider command routing, handling for absent/stopped machines, and rejection of mismatched or unsafe bindings. Exercise existing Linux rootless regression using real Podman. Real Mac engine and workload are deferred to core-884.

## Required checks

Existing targeted GitHub-hosted Darwin adapter check and existing Linux rootless Podman regression. No hosted Mac runtime VM.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
