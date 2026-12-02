---
id: t-20261202-etcd-recovery-cleanup-context-audit
card_number: "0428-417"
card_short_title: "Etcd recovery cleanup audit"
type: review
areas: [runtime, deployment]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine whether the Etcd recovery bootstrap's 30-second Background-derived cleanup context reliably stops the isolated…"
kanban_title: 0428-417 · Etcd recovery cleanup audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-417-etcd-recovery-cleanup-context-audit.md
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/cmd/baha/update_etcd_recovery_boot.go#L110-L145
---

## Goal

Determine whether the Etcd recovery bootstrap's 30-second Background-derived cleanup context reliably stops the isolated recovery cluster after caller cancellation or boot failure, and whether cleanup failures remain visible.

- [x] t-20261202-etcd-recovery-cleanup-context-audit · 0428 runtime: assess Etcd recovery cleanup bound #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/deployment #area/runtime #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-417-etcd-recovery-cleanup-context-audit.md), [proof 2](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/cmd/baha/update_etcd_recovery_boot.go#L110-L145)  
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
- Inspect the recovery bootstrap entry point, cluster startup and cleanup order, caller context, recovery state transitions, and focused existing tests at current develop.
- Determine the actual cleanup bound, whether cancellation reaches boot operations, and how cleanup errors combine with recovery errors or partial state.
- Recommend one bounded follow-up with exact source/tests only if a liveness or recovery-integrity defect is supported; otherwise document why cleanup detaches from the caller.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace caller cancellation through boot and cleanup.
- State the maximum additional cleanup delay and the error/state outcome when cleanup times out.
- Save the report at `evidence/2026-12-02/0428-417-etcd-recovery-cleanup-context-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, boot/cleanup ordering and bound, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

Current develop creates a 30-second cleanup context from `context.Background()` in `cmd/baha/update_etcd_recovery_boot.go:131` to stop the recovery cluster. This audit checks bounded cleanup and failure preservation separately from rootless setup restoration.
