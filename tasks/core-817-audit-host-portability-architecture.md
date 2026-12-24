---
id: core-817
card_number: "0429-001"
card_short_title: "Audit portability boundaries"
areas: [platform]
type: acceptance
release: v0.4.29
version: ""
parent: v0.4.29
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: The reviewed source and supported-platform matrix agree with D1–D5 and the portable contract.
kanban_status: closed
kanban_title: 0429-001 · Audit portability boundaries
depends_on: [core-823]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2231"]
sources: ["mcpdev80/baseharbor#817"]
source_updated: "2026-10-15T16:50:49Z"
labels: [kind/acceptance, area/evidence, area/compatibility]
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2231"]
merge_heads: ["mcpdev80/baseharbor#2231@91aeade8e40a9a7d93ba01df0929ce9c88b30674"]
---

- [x] core-817 · Audit portability boundaries #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2231](https://github.com/mcpdev80/baseharbor/pull/2231)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2231)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [core-823](core-823-tests-platform-conformance-support.md)  
**Required by:** [t-20261017-release-0-4-29-qualify](t-20261017-release-0-4-29-qualify.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2231](https://github.com/mcpdev80/baseharbor/pull/2231)  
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
