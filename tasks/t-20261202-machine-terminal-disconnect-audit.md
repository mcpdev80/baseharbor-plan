---
id: t-20261202-machine-terminal-disconnect-audit
card_number: "0428-413"
card_short_title: "Terminal disconnect audit"
type: review
areas: [runtime, security]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine whether removing the stream context's cancellation before applying the terminal deadline lets command execution…"
kanban_title: 0428-413 · Terminal disconnect audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/machinehttp/terminal.go#L35-L75
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-413-machine-terminal-disconnect-audit.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
---

## Goal

Determine whether removing the stream context's cancellation before applying the terminal deadline lets command execution continue after a client disconnect, and whether that is the intended session lifecycle contract.

- [x] t-20261202-machine-terminal-disconnect-audit · 0428 runtime: assess terminal client-disconnect cancellation #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #area/security #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/machinehttp/terminal.go#L35-L75), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-413-machine-terminal-disconnect-audit.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md)  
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
- Inspect terminal request/stream context construction, execution/session ownership, cancellation and close paths, callers, and focused existing tests at current develop.
- Distinguish the prior 0428-314 cancel-resource-leak disposition from client-disconnect semantics; determine the maximum execution lifetime after disconnect and whether output/session cleanup remains correct.
- Recommend one bounded follow-up with exact source/tests only if a user-visible resource or security issue is supported, or document why detaching from the stream is required.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace client disconnect through stream, execution context, terminal session, and cancellation cleanup.
- State the effective deadline and whether a disconnected client can leave execution running until that deadline.
- Save the report at `evidence/2026-12-02/0428-413-machine-terminal-disconnect-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, disconnect/deadline trace, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

Current develop creates a deadline context from `context.WithoutCancel(streamCtx)` in `internal/machinehttp/terminal.go:47`. The earlier 0428-314 task dispositioned a separate cancel-leak claim; this card examines only the client-disconnect/session-lifecycle contract.
