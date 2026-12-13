---
id: core-882
card_number: "0429-007"
card_short_title: "Darwin builds on both arches"
areas: [platform]
type: bug
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_lane: ready
kanban_summary: Restore Darwin compilation for arm64 and amd64 without changing guided backup or restore semantics.
kanban_status: planned
kanban_title: 0429-007 · Darwin builds on both arches
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#882"]
source_updated: "2026-10-15T16:49:30Z"
labels: [kind/bug, area/runtime, area/evidence, area/compatibility]
early: true
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-882 · Darwin builds on both arches #task #release/v0-4-29 #status/planned #view/ready #area/platform #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **Ready to assign** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [core-819](core-819-architecture-host-interface-guard.md), [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#882](https://github.com/mcpdev80/baseharbor/issues/882)
<!-- /generated:links -->

## Goal

Restore Darwin compilation for arm64 and amd64 without changing guided backup or restore semantics.

## Scope and ownership

Own the build-tagged backup/restore and terminal seams in cmd/baha, their package tests, and the Darwin build/vet step in the existing ci.yml. Keep the existing Linux path. No packaging or runtime support claim.

## Acceptance

Both Darwin builds and vet pass; Linux backup tests still pass. The Darwin native handoff keeps the validated password in operation-owned memory, not argv, env, logs or a generated file. Test repeated reads, cross-operation denial, failure, cancellation, buffer cleanup and terminal restoration. Real runtime proof belongs to qualification.

## Required checks

Existing PR CI: Darwin build/vet on both architectures and focused Linux/Darwin adapter tests.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
