---
id: t-20261202-hunt42-runtime-port-retry-audit
card_number: "0428-401"
card_short_title: "Runtime port retry audit"
type: review
areas: [runtime]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: Establish whether the bounded loopback port allocation retry can produce an avoidable runtime failure when excluded ports…
kanban_title: 0428-401 · Runtime port retry audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/application/runtime_contract.go#L751-L765
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-401-runtime-port-retry-audit.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-401-luna-disposition.md
---

## Goal

- [x] t-20261202-hunt42-runtime-port-retry-audit · 0428 hunt H-V42: assess bounded loopback port collision retry #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/application/runtime_contract.go#L751-L765), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-401-runtime-port-retry-audit.md), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-401-luna-disposition.md)  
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

Establish whether the bounded loopback port allocation retry can produce an avoidable runtime failure when excluded ports collide with OS-assigned ephemeral ports, and whether the caller needs a different allocation strategy.

## Scope

- Execution: read-only.
- Inspect `allocateLoopbackPort` and its callers on current develop, including the listener lifecycle, exclusion set construction, supported OS behavior, and focused existing tests.
- Quantify the retry bound and determine whether repeated excluded-port collisions are possible in normal supported operation or only theoretical.
- Recommend one narrowly scoped follow-up with exact source/tests if a user-visible defect is supported, or disposition the finding with evidence.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments that reserve ports or mutate shared state.

## Acceptance

- Record current develop SHA and trace every caller and the data used to construct `exclude`.
- Explain the 16-attempt terminal error and assess collision probability/possibility from the inspected code and OS contract.
- Save the report at `evidence/2026-12-02/0428-401-runtime-port-retry-audit.md` with source and test references.
- Make one explicit disposition: bounded implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, caller/exclusion trace, and bounded disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

H-V42 finding F3 noted the 16-attempt loop in `internal/application/runtime_contract.go:751`. The loop obtains a port from the OS, closes the listener, and retries only when the port appears in `exclude`; this card determines whether that bounded behavior presents a supported user-visible failure mode.


## Luna-Disposition — 2026-12-02

Diagnose angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. Der vom Worker behauptete Socket-Leak ist im zitierten Code widerlegt: `listener.Close()` läuft bei Zeile 757-759 vor dem Collision-`continue` in Zeile 760-762. Die Retry-Schleife hat 16 synchrone Versuche ohne Sleep und endet mit einem Fehler. Fehlender `context.Context`-Durchgriff ist ein struktureller Unterschied, aber wegen des kurzen, begrenzten lokalen Port-Probes kein belegter Nutzerdefekt. Die vorgeschlagenen Context- und FD-Tests sind deshalb kein gerechtfertigter Folgeauftrag. Reviewbericht und Korrektur: `evidence/2026-12-02/0428-401-runtime-port-retry-audit.md` und `evidence/2026-12-02/0428-401-luna-disposition.md`.
