---
id: t-20261202-hunt42-log-realization-context-audit
card_number: "0428-411"
card_short_title: "Log realization context audit"
type: review
areas: [runtime, telemetry]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine whether runtimeLokiRealization.Apply's five-second diagnostic call from context.Background() after failure delays…"
kanban_title: 0428-411 · Log realization context audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/logs/realization.go#L125-L153
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-411-log-realization-context-audit.md
---

## Goal

Determine whether `runtimeLokiRealization.Apply`'s five-second diagnostic call from `context.Background()` after failure delays cancellation or obscures the original error, and whether that detached work is necessary.

- [x] t-20261202-hunt42-log-realization-context-audit · 0428 hunt H-V42: assess Loki realization diagnostic cancellation #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #area/telemetry #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/logs/realization.go#L125-L153), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-411-log-realization-context-audit.md)  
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
- Inspect `runtimeLokiRealization.Apply`, its callers and failure/cleanup paths at current develop; trace caller cancellation, detached diagnostics, and error composition.
- Determine whether cancellation can return promptly, whether diagnostics are needed after cancellation, and how the five-second timeout affects the final error and resource lifecycle.
- Recommend one bounded follow-up with exact source/tests only if a user-visible issue is supported, or document why detached diagnostics are appropriate.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace Apply caller context through failure and diagnostics completion.
- State the maximum additional wait after caller cancellation and behavior if diagnostics time out.
- Save the report at `evidence/2026-12-02/0428-411-log-realization-context-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, cancellation/error trace, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

Current develop creates a five-second diagnostics context from `context.Background()` in `internal/logs/realization.go:142`. This card is limited to Loki realization failures, separate from log-query probing and OTLP realization.


## Luna-Disposition — 2026-12-02

Diagnose angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. Korrektur des Berichts zu F1: `waitLokiReady` erkennt Caller-Cancel, danach führt `Apply` jedoch synchron `DiagnosticsProject` aus, bevor es den Fehler zurückgibt. Der tatsächliche zusätzliche Rücklauf kann daher bis zu 5 s dauern; der Originalfehler bleibt im `%w`-Fehlerpfad erhalten. Diese begrenzte Post-Failure-Log-/Status-Erfassung wird hier beibehalten, weil sie nach Abbruch nützliche Ursacheninformationen sichert. Der Hinweis des Berichts, diese Stelle hätte 0 s Zusatzlatenz, ist nicht übernommen. Quelle und Codepfad: `evidence/2026-12-02/0428-411-log-realization-context-audit.md`.
