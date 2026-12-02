---
id: t-20261202-coreupdate-mixed-transaction-cancellation-audit
card_number: "0428-414"
card_short_title: "Mixed update cancel audit"
type: review
areas: [runtime, deployment]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: Determine whether RunMixedProviderUpdates intentionally detaches its mixed-provider transaction from caller cancellation while…
kanban_title: 0428-414 · Mixed update cancel audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/coreupdate/provider_mixed_transaction.go#L90-L145
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-414-mixed-provider-cancellation-audit.md
---

## Goal

Determine whether `RunMixedProviderUpdates` intentionally detaches its mixed-provider transaction from caller cancellation while applying a two-minute bound, and whether rollback and journal state remain correct if the caller cancels.

- [x] t-20261202-coreupdate-mixed-transaction-cancellation-audit · 0428 runtime: assess mixed provider update cancellation semantics #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/deployment #area/runtime #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/coreupdate/provider_mixed_transaction.go#L90-L145), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-414-mixed-provider-cancellation-audit.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO disposition)  
**Priority:** low  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Scope

- Execution: read-only.
- Inspect `RunMixedProviderUpdates`, its direct callers, provider transition/rollback logic, journal writes, and focused existing tests at current develop.
- Trace whether the incoming context is replaced before side effects, how cancellation propagates through the mixed-provider operation, and what recovery state remains if the operation continues after cancellation.
- Recommend one bounded follow-up with exact source/tests only if a defect is supported; otherwise document why detaching the transaction is required and safe.
- Out of scope: edits to `RunNativeProviderUpdates`, source/tests, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace caller context through mixed provider operations, rollback, and journal updates.
- Explain the maximum detached duration and cancellation/partial-progress semantics for this entry point.
- Save the report at `evidence/2026-12-02/0428-414-mixed-provider-cancellation-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, cancellation/rollback trace, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

Current develop's separate `RunMixedProviderUpdates(ctx context.Context, ...)` entry point replaces its context with a two-minute Background-derived context at `internal/coreupdate/provider_mixed_transaction.go:106`. This task is limited to the mixed transaction path, separate from 0428-410's `RunNativeProviderUpdates` entry point.
