---
id: t-20261213-r29-darwin-update
card_number: "0429-024"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: active
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2196"]
sources: []
blocker: ""
resolution: ""
evidence: []
card_short_title: "Update verified Darwin CLI"
depends_on: [t-20261213-r29-darwin-distribution]
kanban_title: 0429-024 · Update verified Darwin CLI
kanban_lane: active
---

- [ ] t-20261213-r29-darwin-update · Update verified Darwin CLI #task #release/v0-4-29 #status/active #view/active #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2196](https://github.com/mcpdev80/baseharbor/pull/2196)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2196](https://github.com/mcpdev80/baseharbor/pull/2196)  
**Source:** 
<!-- /generated:links -->

## Goal

An installed Darwin CLI updates to the correct verified artifact.

## Scope and ownership

Own Darwin selection in the updater and its tests; installer and packaging are separate.

## Acceptance

Test arm64/amd64 selection, checksum and provenance handling via the existing trust path, failure leaving the current binary usable, and one scoped GitHub Actions candidate update on a clean compatible runner under the ten-minute job cap.

## Required checks

Existing updater tests and one scoped GitHub Actions candidate update on a clean compatible runner under the ten-minute job cap; no publication.

Run the clean candidate self-update on GitHub Actions with `runs-on: macos-15`. An unsupported runner label requires a workflow correction in the existing implementation PR, not retries of the same job.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
