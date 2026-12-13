---
id: t-20261213-r29-wsl-remote-rotation
card_number: "0429-030"
card_short_title: "WSL2 Remote reconnect and"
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
kanban_title: 0429-030 · WSL2 Remote reconnect and
---

- [ ] t-20261213-r29-wsl-remote-rotation · WSL2 Remote reconnect and rotate #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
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

An enrolled WSL2 Dev Remote profile reconnects and rotates its scoped identity safely.

## Scope and ownership

Own Remote reconnect/renewal behavior and focused tests, not enrollment or deletion. Keep existing session as appropriate; no portable contract changes. Coordinate with offboarding only if both would modify a shared handler.

## Acceptance and required checks

Focused contract/Linux integration checks cover expired identity and rotation without cross-profile credential reuse. One small genuine WSL2 check only if WSL2-specific behavior changes; ten-minute hosted job cap.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules). Own one implementation PR and its existing CI flow.
