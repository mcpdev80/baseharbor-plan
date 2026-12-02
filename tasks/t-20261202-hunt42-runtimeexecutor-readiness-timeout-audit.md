---
id: t-20261202-hunt42-runtimeexecutor-readiness-timeout-audit
card_number: "0428-404"
card_short_title: "Executor readiness timeout"
type: review
areas: [runtime]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine whether the runtime executor's /readyz resource check is correctly bounded by both the incoming request and the fixed…"
kanban_title: 0428-404 · Executor readiness timeout
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/runtimeexecutor/server.go#L101-L118
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-404-runtimeexecutor-readiness-timeout-audit.md
---

## Goal

Determine whether the runtime executor's `/readyz` resource check is correctly bounded by both the incoming request and the fixed three-second cap, and whether timeout outcomes accurately represent readiness.

- [x] t-20261202-hunt42-runtimeexecutor-readiness-timeout-audit · 0428 hunt H-V42: assess runtime executor readiness timeout contract #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/runtimeexecutor/server.go#L101-L118), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-404-runtimeexecutor-readiness-timeout-audit.md)  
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
- Inspect the `/readyz` handler, `resources.Check`, request-context behavior, caller/probe configuration, and focused existing tests at current develop.
- Determine the effective deadline, error/status response on expiration, and whether the three-second bound can cause false-ready, false-unready, or delayed shutdown behavior.
- Recommend one bounded follow-up with exact source/tests if a user-visible defect is supported, or disposition the timeout as appropriate.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace the request, fixed timeout, resource check, and response path.
- Explain how caller cancellation and the three-second limit interact, including the actual timeout outcome.
- Save the report at `evidence/2026-12-02/0428-404-runtimeexecutor-readiness-timeout-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, deadline calculation, and timeout disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

H-V42 finding F6 identified the inline `3*time.Second` `checkCtx` in `internal/runtimeexecutor/server.go:105`. This focused task determines its actual API contract and user-visible effect; it is separate from the log probe, observer probe, and port retry cards.


## Luna-Disposition — 2026-12-02

Diagnose angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. `GET /readyz` leitet den Probe-Context aus `r.Context()` ab, kappt ihn auf drei Sekunden, meldet Fehler einschließlich Timeout als 503 und nur erfolgreiche Dependency-Prüfung als 200. Der einzige aktuelle CLI-Aufrufer hat eine engere Zwei-Sekunden-Clientfrist. Der Probe-Check ist nicht Teil des Shutdown-Pfads. Ein benannter Timeout wäre nur eine optionale Konfigurations-/Lesbarkeitsänderung ohne belegten Defekt und wird nicht aufgemacht. Quelle: `evidence/2026-12-02/0428-404-runtimeexecutor-readiness-timeout-audit.md`.
