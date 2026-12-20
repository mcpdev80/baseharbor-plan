---
id: t-20261213-r29-darwin-distribution
card_number: "0429-022"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2193"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2193"]
card_short_title: "Darwin archives and provenance"
depends_on: [core-882]
kanban_title: 0429-022 · Darwin archives and provenance
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2193@c12ead87060e98e21ca137bad561922d752f89a0"]
---

- [x] t-20261213-r29-darwin-distribution · Darwin archives and provenance #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2193](https://github.com/mcpdev80/baseharbor/pull/2193)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2193)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-882](core-882-macos-fix-darwin-builds-build-vet.md)  
**Required by:** [t-20261213-r29-darwin-install](t-20261213-r29-darwin-install.md), [t-20261213-r29-darwin-update](t-20261213-r29-darwin-update.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2193](https://github.com/mcpdev80/baseharbor/pull/2193)  
**Source:** 
<!-- /generated:links -->

## Goal

Release builds emit Darwin arm64 and amd64 archives with checksums and provenance.

## Scope and ownership

Own packaging definitions and required release-workflow artifact selection. No installer/self-update changes or Developer ID signing/notarization. Coordinate shared workflow files with the existing owner.

## Acceptance

Verify both candidate archives, digests and provenance; keep existing Linux artifacts unchanged. Ad-hoc signing is not notarization.

## Required checks

Existing packaging/candidate verification route for both architectures; no publication.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
