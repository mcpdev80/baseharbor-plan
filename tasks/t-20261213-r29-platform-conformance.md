---
id: t-20261213-r29-platform-conformance
card_number: "0429-026"
areas: [testing]
type: acceptance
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
card_short_title: "Platform conformance CI"
depends_on: [core-819]
kanban_title: 0429-026 · Platform conformance CI
---

- [ ] t-20261213-r29-platform-conformance · Platform conformance CI #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/testing #kind/acceptance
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

The existing CI distinguishes native adapters, real WSL2, Linux/arm64 containers and real Mac evidence.

## Scope and ownership

Own the shared conformance harness and its exact-source lane routing in existing workflows. Do not own product adapters. Coordinate shared workflow writes with Darwin build and runner smoke; adapters own their regressions.

## Acceptance

Run only targeted Mac/Windows host-specific conformance on GitHub Actions. Prove Linux cross-platform fixtures cannot satisfy a real runtime lane, and skip or missing evidence cannot yield PASS. Add an explicit ten-minute maximum to costly platform jobs. Scope selection must not launch the full matrix per PR.

## Required checks

Existing planning/PR CI for harness regressions and existing trusted execution for real runtime lanes.

Use GitHub-hosted `macos-15` for native Darwin conformance; retain separate platform evidence and existing trusted execution for real runtime checks.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
