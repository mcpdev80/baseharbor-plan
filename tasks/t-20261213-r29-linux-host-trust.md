---
id: t-20261213-r29-linux-host-trust
card_number: "0429-028"
card_short_title: "Linux host trust adapter"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
depends_on: [core-819]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2206"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2206"]
kanban_title: 0429-028 · Linux host trust adapter
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2206@5de5690fe14d423da3d61e98d62ee9aeeea08d0e"]
---

- [x] t-20261213-r29-linux-host-trust · Linux host trust adapter #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2206](https://github.com/mcpdev80/baseharbor/pull/2206)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2206)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2206](https://github.com/mcpdev80/baseharbor/pull/2206)  
**Source:** 
<!-- /generated:links -->

## Goal

Linux CA and browser trust retain their existing safe behavior through the host boundary.

## Scope and ownership

Own internal/hosttrust and its dedicated trust callers, including the trust-specific login path where needed. Do not change generic XDG paths, browser launching, capacity, provider semantics or global Doctor assembly.

## Acceptance and required checks

Focused positive/negative CA and trust status tests cover denied permissions and read-only diagnosis. Run existing Linux trust checks and affected Docker/rootless Podman smoke where the trust path changed, in the same CI flow.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules). Own one implementation PR and its existing CI flow.
