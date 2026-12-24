---
id: core-819
card_number: "0429-002"
card_short_title: "Minimal shared host contract"
areas: [architecture]
type: architecture
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Publish the smallest shared host and observation interfaces needed by the adapters.
kanban_status: closed
kanban_title: 0429-002 · Minimal shared host contract
depends_on: [core-882]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2194"]
sources: ["mcpdev80/baseharbor#819"]
source_updated: "2026-10-15T16:50:35Z"
labels: [kind/architecture, area/runtime, area/compatibility]
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2194"]
merge_heads: ["mcpdev80/baseharbor#2194@47eec26f157329db5123ac1bab08e4dd5dcf8393"]
---

- [x] core-819 · Minimal shared host contract #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/architecture #kind/architecture
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2194](https://github.com/mcpdev80/baseharbor/pull/2194)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2194)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-882](core-882-macos-fix-darwin-builds-build-vet.md)  
**Required by:** [core-820](core-820-linux-host-adapters-regressions.md), [t-20261213-r29-darwin-host](t-20261213-r29-darwin-host.md), [t-20261213-r29-linux-capacity](t-20261213-r29-linux-capacity.md), [t-20261213-r29-linux-host-trust](t-20261213-r29-linux-host-trust.md), [t-20261213-r29-platform-conformance](t-20261213-r29-platform-conformance.md), [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md), [t-20261213-r29-wsl-detection](t-20261213-r29-wsl-detection.md), [t-20261224-r29-podman-backend-workload-start](t-20261224-r29-podman-backend-workload-start.md), [t-20261224-r29-podman-multi-capability-observation](t-20261224-r29-podman-multi-capability-observation.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2194](https://github.com/mcpdev80/baseharbor/pull/2194)  
**Source:** [baseharbor#819](https://github.com/mcpdev80/baseharbor/issues/819)
<!-- /generated:links -->

## Goal

Publish the smallest shared host and observation interfaces needed by the adapters.

## Scope and ownership

Own shared host interfaces, their fake and architecture guard. Record D1 endpoint/VM ownership and D2 effective runtime capacity in the pinned spec. Classify current host-specific call sites by ownership. No portable intent fields, plugin system, platform callers or provider implementation.

## Acceptance

Contract and reference tests are usable by consumers; unknown VM ownership, endpoint mismatch, stale/partial capacity and privileged fallback fail safely. Avoid making a runtime VM budget a generic host property.

## Required checks

Existing PR CI: fake-host contract and architecture guard tests.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
