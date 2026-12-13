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
kanban_lane: planned
kanban_summary: Restore Darwin compilation for arm64 and amd64 by replacing the guided password source on Darwin after the terminal seam lands.…
kanban_status: planned
kanban_title: 0429-007 · Darwin builds on both arches
depends_on: [t-20261213-r29-backup-terminal-portability]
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

- [ ] core-882 · Darwin builds on both arches #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-backup-terminal-portability](t-20261213-r29-backup-terminal-portability.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-backup-terminal-portability](t-20261213-r29-backup-terminal-portability.md)  
**Required by:** [core-819](core-819-architecture-host-interface-guard.md), [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#882](https://github.com/mcpdev80/baseharbor/issues/882)
<!-- /generated:links -->

## Goal

Restore Darwin compilation for arm64 and amd64 by replacing the guided password source on Darwin after the terminal seam lands. Preserve guided backup and restore behavior.

## Scope and ownership

Own the guided password-source seam in cmd/baha and its package tests, plus the lightweight exact Darwin build/vet selection in the existing ci.yml. Preserve Linux memfd behavior. On Darwin pass a private operation-scoped in-memory source to the same-process call; keep the public password-file checks unchanged. No disk-backed fallback, global secret registry or terminal rewrite.

## Acceptance

Darwin build/vet pass on both architectures and Linux backup/restore tests still pass. Repeated authorized reads work; external or cross-operation access is denied. Cancellation and errors zero operation-owned buffers. Do not put secrets in files, argv, env, logs or output; preserve encryption, consent and restore-before-mutation checks.

## Required checks

Existing PR CI: Darwin build/vet on both architectures and focused Linux/Darwin adapter tests.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
