---
id: t-20261202-hunt42-log-probe-context-audit
card_number: "0428-403"
card_short_title: "Log probe context audit"
type: review
areas: [runtime, telemetry]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Verify whether H-V42's alleged overwritten 20-second log-probe context exists in current code, and determine whether any probe…"
kanban_title: 0428-403 · Log probe context audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/logs/query.go#L163-L178
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/logs/query.go#L255-L275
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-403-log-probe-context-audit.md
---

## Goal

Verify whether H-V42's alleged overwritten 20-second log-probe context exists in current code, and determine whether any probe cancel function or caller deadline is lost.

- [x] t-20261202-hunt42-log-probe-context-audit · 0428 hunt H-V42: verify log-query probe context cancellation #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #area/telemetry #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/logs/query.go#L163-L178), [proof 2](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/logs/query.go#L255-L275), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-403-log-probe-context-audit.md)  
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
- Inspect the current log-query retry/probe functions around both cited paths, their callers and existing tests; distinguish separate functions from reassignment within one function.
- Trace each `WithTimeout` return and cancel call on success, error, and retry paths, and identify how the caller deadline bounds the probes.
- Recommend a bounded implementation follow-up with exact files/tests only if current code demonstrates a resource or behavior defect; otherwise document why the report is stale or already handled.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and map each cited context creation to its function and cancel call.
- Explicitly resolve whether the 20-second context is overwritten by the 3-second probe context in the same execution path.
- Save the report at `evidence/2026-12-02/0428-403-log-probe-context-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, function/cancellation trace, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

H-V42 finding F2 alleges that a 20-second `probeCtx` is replaced by a 3-second context in `internal/logs/query.go`. The earlier 0428-314 card addressed cancel-not-deferred/leak claims, not whether these source locations belong to distinct functions or the alleged context replacement is present.


## Luna-Disposition — 2026-12-02

Diagnose angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. Die behauptete Ersetzung des 20-s-Probe-Contexts durch 3 s liegt nicht vor: 20 s gehört zu `waitForStream`, während 3 s in `waitForSeries` und `waitForQuery` jeweils eigene Funktionen mit eigenen 45-s-Deadlines und Cancel-Funktionen betreffen. Der Caller-Context bleibt Eltern-Deadline; keine verlorene Cancellation. Ein zusätzlicher Test würde nur künftige Werte gegen versehentliche Änderung absichern, ohne einen aktuellen Defekt zu beheben. Quelle: `evidence/2026-12-02/0428-403-log-probe-context-audit.md`.
