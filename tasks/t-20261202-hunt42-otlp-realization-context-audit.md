---
id: t-20261202-hunt42-otlp-realization-context-audit
card_number: "0428-408"
card_short_title: "OTLP realization context audit"
type: review
areas: [telemetry, runtime]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine whether runtimeOTLPRealization.Apply's five-second diagnostic call from context.Background() after apply failure…"
kanban_title: 0428-408 · OTLP realization context audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/telemetry/realization.go#L75-L110
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-408-otlp-realization-context-audit.md
---

## Goal

Determine whether `runtimeOTLPRealization.Apply`'s five-second diagnostic call from `context.Background()` after apply failure delays cancellation or obscures the original error, and whether that detached work is necessary.

- [x] t-20261202-hunt42-otlp-realization-context-audit · 0428 hunt H-V42: assess OTLP realization diagnostic cancellation #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #area/telemetry #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/telemetry/realization.go#L75-L110), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-408-otlp-realization-context-audit.md)  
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
- Inspect `runtimeOTLPRealization.Apply`, its callers and failure/cleanup paths on current develop; trace caller cancellation, the detached diagnostics context and error composition.
- Determine whether cancellation can return promptly, whether diagnostics are needed after cancellation, and how the five-second timeout affects the final error and resource lifecycle.
- Recommend one bounded follow-up with exact source/tests only if a user-visible issue is supported, or document why detached diagnostics are appropriate.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace Apply caller context through failure and diagnostics completion.
- State the maximum additional wait after caller cancellation and the behavior if diagnostics time out.
- Save the report at `evidence/2026-12-02/0428-408-otlp-realization-context-audit.md` with source and test references.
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

H-V42 finding F5 identifies detached timeout contexts created from `context.Background()`. Current develop has a five-second diagnostics context in `internal/telemetry/realization.go:99`; this audit is limited to OTLP realization failures, separate from observer and Tempo diagnostics.


## Luna-Disposition — 2026-12-02

Diagnose angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. Die nachgeschaltete Diagnose ist auf dem Fehlerpfad höchstens fünf Sekunden begrenzt, bewahrt den ursprünglichen Fehler und liefert nützliche Collector-Logs nach einem fehlgeschlagenen Start. Diese begrenzte Post-Mortem-Latenz ist hier akzeptiert. Korrektur zur Berichtsempfehlung: `context.WithoutCancel(ctx)` wäre ebenfalls vom Abbruch entkoppelt und würde die zusätzliche Wartezeit nicht verkürzen; eine Änderung ist daher nicht beauftragt. Quelle: `evidence/2026-12-02/0428-408-otlp-realization-context-audit.md`.
