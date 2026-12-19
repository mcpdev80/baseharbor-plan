---
id: t-20261217-r29-runtime-secret-scope
card_number: "0429-032"
card_short_title: "Runtime secret isolation"
type: bug
areas: [security]
release: v0.4.29
version: ""
parent: v0.4.29
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: ready
kanban_summary: Keep workload-only credentials in workload configuration and outside image-build environments. Preserve intended runtime delivery.
kanban_title: 0429-032 · Runtime secret isolation
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2189]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
early: true
evidence: []
---

- [ ] t-20261217-r29-runtime-secret-scope · Keep runtime credentials out of build environments #task #release/v0-4-29 #status/planned #view/ready #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** critical  
    **PR:** [baseharbor#2189](https://github.com/mcpdev80/baseharbor/pull/2189)  
    **Ready to assign** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** none  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** critical  
**PRs:** [baseharbor#2189](https://github.com/mcpdev80/baseharbor/pull/2189)  
**Source:** 
<!-- /generated:links -->

## Goal

Keep workload-only credentials in workload configuration and outside image-build environments. Preserve intended runtime delivery.

## Scope and ownership

Own credential projection at the build/runtime boundary and its regression coverage. Keep explicitly configured build credentials separate. Do not change consent semantics or backup authorization.

## Acceptance

- A synthetic workload-only credential is absent from the environment prepared for the image build and present in the intended workload configuration.
- Validate normal startup with the intended runtime credential without logging its value; cover affected runtime adapters.
- No production credentials, endpoints, or private logs enter fixtures or public evidence.
- Assert that a synthetic runtime-only marker is absent from captured build output and CI logs. Verify the capture sees a harmless control marker; report only pass/fail for the runtime marker. Keep credentials out of build inputs as the primary control; redaction is defense in depth.

## Required checks

- **Test binding: contract.** Add each acceptance regression in the package’s required test set or existing native gate catalog as appropriate. Name each test and map it to its existing selected check or runtime gate and trigger. Record exact candidate SHA, non-skipped execution and the outcome. Use only affected CI lanes; no separate pipeline.

## Dependencies

- No additional task prerequisite. Coordinate shared-file ownership before starting.
