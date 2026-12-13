---
id: t-20261213-r29-linux-host-trust
card_number: "0429-028"
card_short_title: "Linux host trust adapter"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_status: planned
depends_on: [core-819]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
kanban_title: 0429-028 · Linux host trust adapter
---

- [ ] t-20261213-r29-linux-host-trust · Linux host trust adapter #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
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
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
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
