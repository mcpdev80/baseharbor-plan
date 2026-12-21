---
id: t-20261213-r29-linux-capacity
card_number: "0429-017"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2204"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2204"]
card_short_title: "Linux capacity observation"
depends_on: [core-819]
kanban_title: 0429-017 · Linux capacity observation
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2204@8897877a27f270c2579f907e3b5e28d17b44ccf8"]
---

- [x] t-20261213-r29-linux-capacity · Linux capacity observation #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2204](https://github.com/mcpdev80/baseharbor/pull/2204)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2204)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md)  
**Required by:** [core-821](core-821-wsl2-host-behavior-windows-boundaries.md), [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2204](https://github.com/mcpdev80/baseharbor/pull/2204)  
**Source:** 
<!-- /generated:links -->

## Goal

Linux capacity admission consumes the selected engine and its actual constraints.

## Scope and ownership

Own internal/hostresource and the dedicated capacity/preflight tests. Do not edit trust, packaging or global Doctor assembly.

## Acceptance

Existing /proc and PSI behavior is preserved. Tests distinguish total/free/available, check cgroup and engine constraints, and reject stale/partial claims that would incorrectly produce SAFE.

## Required checks

Existing PR CI: focused resource/admission tests and applicable Linux capacity regression.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
