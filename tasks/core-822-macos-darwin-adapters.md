---
id: core-822
card_number: "0429-005"
card_short_title: "Darwin Docker Desktop adapter"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_lane: planned
kanban_summary: Qualify the Darwin Docker Desktop adapter behavior that hosted macOS CI can exercise without starting a runtime VM.
kanban_status: planned
kanban_title: 0429-005 · Darwin Docker Desktop adapter
depends_on: [t-20261213-r29-docker-desktop-probe, t-20261114-r28-cli-command-semantics]
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#822"]
source_updated: "2026-10-15T16:50:17Z"
labels: [kind/feature, area/runtime, area/compatibility]
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-822 · Darwin Docker Desktop adapter #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-docker-desktop-probe](t-20261213-r29-docker-desktop-probe.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-docker-desktop-probe](t-20261213-r29-docker-desktop-probe.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#822](https://github.com/mcpdev80/baseharbor/issues/822)
<!-- /generated:links -->

## Goal

Qualify the Darwin Docker Desktop adapter behavior that hosted macOS CI can exercise without starting a runtime VM.

## Scope and ownership

Own Docker Desktop local integration and EN/DE guidance with explicit verification limits. Podman Machine, distribution, automatic trust and Mac Dev Remote are separate. Do not advertise Dev Local runtime support from hosted tests.

## Acceptance

On hosted macOS Actions, exercise Darwin-side command selection, endpoint parsing, fail-closed ownership and unavailable/insufficient VM diagnostics with deterministic fixtures. No real engine or end-to-end startup claim. Live engine smoke and actual HTTPS/owned cleanup are deferred to core-884.

## Required checks

Existing targeted GitHub-hosted Darwin adapter/conformance job; five-minute target, ten-minute cap. No runtime VM or full suite.

Use the GitHub-hosted `macos-15` runner for the targeted native Darwin adapter checks.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
