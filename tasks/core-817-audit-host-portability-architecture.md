---
id: core-817
card_number: "0429-001"
card_short_title: "Audit portability boundaries"
areas: [platform]
type: acceptance
release: v0.4.29
version: ""
parent: v0.4.29
owner: ""
kanban_lane: planned
kanban_summary: The reviewed source and supported-platform matrix agree with D1–D5 and the portable contract.
kanban_status: planned
kanban_title: 0429-001 · Audit portability boundaries
depends_on: [core-823]
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#817"]
source_updated: "2026-10-15T16:50:49Z"
labels: [kind/acceptance, area/evidence, area/compatibility]
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-817 · Audit portability boundaries #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [core-823](core-823-tests-platform-conformance-support.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [core-823](core-823-tests-platform-conformance-support.md)  
**Required by:** [t-20261017-release-0-4-29-qualify](t-20261017-release-0-4-29-qualify.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#817](https://github.com/mcpdev80/baseharbor/issues/817)
<!-- /generated:links -->

## Goal

The reviewed source and supported-platform matrix agree with D1–D5 and the portable contract.

## Scope and ownership

Own the final audit record, not another runtime or implementation PR. Verify every platform claim against its source and evidence.

## Acceptance

No host-specific policy leaks into Application Intent, Target/Access, provider contracts or result semantics. Negative coverage, ownership, manual trust, isolated runtime and effective capacity claims match evidence. Signing/notarization, automatic trust and Mac Dev Remote stay deferred. Verify hosted macOS evidence is reported as portability only, with live engine checks deferred to core-884.

## Required checks

Use the existing reviewed evidence and plan validation; do not rerun an already accepted matrix.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
