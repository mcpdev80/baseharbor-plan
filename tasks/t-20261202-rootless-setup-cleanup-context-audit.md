---
id: t-20261202-rootless-setup-cleanup-context-audit
card_number: "0428-416"
card_short_title: "Rootless setup cleanup audit"
type: review
areas: [runtime, security]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine whether runApprovedRootlessSetup's Background-derived restoration context guarantees cleanup after a canceled or…"
kanban_title: 0428-416 · Rootless setup cleanup audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-416-rootless-setup-cleanup-context-audit.md
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/cmd/baha/rootless_bootstrap.go#L215-L260
---

## Goal

Determine whether `runApprovedRootlessSetup`'s Background-derived restoration context guarantees cleanup after a canceled or failed setup tool, and whether that cleanup can exceed the caller's expected operation lifetime.

- [x] t-20261202-rootless-setup-cleanup-context-audit · 0428 runtime: assess rootless bootstrap cleanup bound #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #area/security #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-416-rootless-setup-cleanup-context-audit.md), [proof 2](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/cmd/baha/rootless_bootstrap.go#L215-L260)  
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
- Inspect `runApprovedRootlessSetup`, the setup tool contract, restoration callback, callers, and focused existing tests at current develop; trace success, tool failure, and caller-cancellation paths.
- Determine the restoration timeout, whether cleanup preserves the original setup error, and what state remains if restoration itself times out.
- Recommend one bounded follow-up with exact source/tests only if cleanup safety or caller-visible behavior is defective; otherwise document why detached restoration is required.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace caller cancellation through setup and restoration.
- State the maximum cleanup delay and how restoration errors combine with the setup result.
- Save the report at `evidence/2026-12-02/0428-416-rootless-setup-cleanup-context-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, restoration timeout/result trace, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

Current develop uses `context.WithTimeout(context.Background(), ...)` in the rootless setup restoration path and documents that restoration should run even when the setup tool exits with an error. This audit verifies that lifecycle contract without changing setup or security behavior.
