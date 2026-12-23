---
id: t-20261213-r29-wsl-remote-offboard
card_number: "0429-031"
card_short_title: "WSL2 Remote scoped offboarding"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
depends_on: [t-20261213-r29-wsl-dev-remote]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2219"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2219"]
kanban_title: 0429-031 · WSL2 Remote scoped offboarding
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2219@031058154f06904c6f792fa053acc41d2700c195"]
---

- [x] t-20261213-r29-wsl-remote-offboard · WSL2 Remote scoped offboarding #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2219](https://github.com/mcpdev80/baseharbor/pull/2219)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2219)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2219](https://github.com/mcpdev80/baseharbor/pull/2219)  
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

2026-12-23: Trusted policy correction is owned by the independent reviewed [0429-039](t-20261223-r29-trusted-workstation-ci.md) / [#2220](https://github.com/mcpdev80/baseharbor/pull/2220). Keep the existing #2219 product PR active; re-evaluate its exact integration against the corrected, merged trusted base before retrying CI. Do not infer completion from the local planning proof.
