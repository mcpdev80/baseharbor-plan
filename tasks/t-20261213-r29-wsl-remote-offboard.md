---
id: t-20261213-r29-wsl-remote-offboard
card_number: "0429-031"
card_short_title: "WSL2 Remote scoped offboarding"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_status: planned
depends_on: [t-20261213-r29-wsl-dev-remote]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
kanban_title: 0429-031 · WSL2 Remote scoped offboarding
---

- [ ] t-20261213-r29-wsl-remote-offboard · WSL2 Remote scoped offboarding #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Removing one WSL2 Dev Remote profile revokes only its own access and removes only its owned local state.

## Scope and ownership

Own the Remote revoke/remove path and fixtures, not enrollment or renewal. Do not touch shared handlers in parallel with another writer.

## Acceptance and required checks

Focused contract/Linux integration test proves repeat-safe owned cleanup and leaves another profile and its trust intact. Add a short genuine WSL2 check only for WSL2-specific behavior; ten-minute hosted job cap.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules). Own one implementation PR and its existing CI flow.
