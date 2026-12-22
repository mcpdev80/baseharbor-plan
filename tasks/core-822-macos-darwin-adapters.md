---
id: core-822
card_number: "0429-005"
card_short_title: "Darwin Docker Desktop adapter"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Qualify the Darwin Docker Desktop adapter behavior that hosted macOS CI can exercise without starting a runtime VM.
kanban_status: closed
kanban_title: 0429-005 · Darwin Docker Desktop adapter
depends_on: [t-20261213-r29-docker-desktop-probe, t-20261114-r28-cli-command-semantics]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2217"]
sources: ["mcpdev80/baseharbor#822"]
source_updated: "2026-10-15T16:50:17Z"
labels: [kind/feature, area/runtime, area/compatibility]
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2217"]
merge_heads: ["mcpdev80/baseharbor#2217@aaa0b8e571a2aac5bc47b370767c571e029b20e6"]
---

- [x] core-822 · Darwin Docker Desktop adapter #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2217](https://github.com/mcpdev80/baseharbor/pull/2217)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2217)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-docker-desktop-probe](t-20261213-r29-docker-desktop-probe.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2217](https://github.com/mcpdev80/baseharbor/pull/2217)  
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
