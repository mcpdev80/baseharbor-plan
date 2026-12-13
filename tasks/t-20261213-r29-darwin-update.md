---
id: t-20261213-r29-darwin-update
card_number: "0429-024"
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
card_short_title: "Update verified Darwin CLI"
depends_on: [t-20261213-r29-darwin-distribution]
kanban_title: 0429-024 · Update verified Darwin CLI
---

- [ ] t-20261213-r29-darwin-update · Update verified Darwin CLI #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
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

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
