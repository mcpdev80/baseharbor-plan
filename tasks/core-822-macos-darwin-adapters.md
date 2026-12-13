---
id: core-822
card_number: "0429-005"
card_short_title: "Mac Docker Desktop Dev Local"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_lane: planned
kanban_summary: A Mac arm64 user can run and clean up one Dev Local application with Docker Desktop.
kanban_status: planned
kanban_title: 0429-005 · Mac Docker Desktop Dev Local
depends_on: [t-20261213-r29-docker-desktop-probe, core-884, t-20261114-r28-cli-command-semantics]
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#822"]
source_updated: "2026-10-15T16:50:17Z"
labels: [kind/feature, area/runtime, area/compatibility]
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-822 · Mac Docker Desktop Dev Local #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-docker-desktop-probe](t-20261213-r29-docker-desktop-probe.md), [core-884](core-884-tests-macos-runtime-real-mac.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-docker-desktop-probe](t-20261213-r29-docker-desktop-probe.md), [core-884](core-884-tests-macos-runtime-real-mac.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#822](https://github.com/mcpdev80/baseharbor/issues/822)
<!-- /generated:links -->

## Goal

A Mac arm64 user can run and clean up one Dev Local application with Docker Desktop.

## Scope and ownership

Own Docker Desktop local integration and its EN/DE walkthrough. Podman Machine, packaging, automatic trust, and Mac Dev Remote are outside this card.

## Acceptance

On GitHub Actions, verify the Darwin Docker Desktop adapter can discover its own running engine and run/stop one small workload with owned cleanup. Check one canonical HTTPS route only when that host integration changes. Cover stopped VM, capacity, path and trust negatives with targeted fixtures; run the broad lifecycle elsewhere on Linux. No independent manual walkthrough.

## Required checks

Existing trusted Mac GitHub Actions route, changed path only on PRs and one short candidate smoke. Ten-minute job cap; no full BaseHarbor suite.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
