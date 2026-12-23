---
id: t-20261213-r29-wsl-remote-rotation
card_number: "0429-030"
card_short_title: "WSL2 Remote reconnect and"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
depends_on: [t-20261213-r29-wsl-dev-remote]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2218"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2218"]
kanban_title: 0429-030 · WSL2 Remote reconnect and
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2218@62ddec4c4e1a4456c81f5876835700a720e2ad51"]
---

- [x] t-20261213-r29-wsl-remote-rotation · WSL2 Remote reconnect and rotate #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2218](https://github.com/mcpdev80/baseharbor/pull/2218)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2218)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2218](https://github.com/mcpdev80/baseharbor/pull/2218)  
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
