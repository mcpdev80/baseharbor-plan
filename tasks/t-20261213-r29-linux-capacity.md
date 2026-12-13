---
id: t-20261213-r29-linux-capacity
card_number: "0429-017"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_status: planned
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
card_short_title: "Linux capacity observation"
depends_on: [core-819]
kanban_title: 0429-017 · Linux capacity observation
---

- [ ] t-20261213-r29-linux-capacity · Linux capacity observation #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [core-819](core-819-architecture-host-interface-guard.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md)  
**Required by:** [core-821](core-821-wsl2-host-behavior-windows-boundaries.md), [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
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
