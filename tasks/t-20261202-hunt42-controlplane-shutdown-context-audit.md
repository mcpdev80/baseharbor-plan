---
id: t-20261202-hunt42-controlplane-shutdown-context-audit
card_number: "0428-409"
card_short_title: "Control-plane shutdown audit"
type: review
areas: [runtime]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: Determine the real aggregate shutdown delay and cancellation behavior when serveControlPlaneServers uses detached five-second…
kanban_title: 0428-409 · Control-plane shutdown audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/controlplaneruntime/server_run.go#L492-L529
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-409-controlplane-shutdown-context-audit.md
---

## Goal

Determine the real aggregate shutdown delay and cancellation behavior when `serveControlPlaneServers` uses detached five-second contexts to stop the docs and control-plane servers after its parent run context is canceled.

- [x] t-20261202-hunt42-controlplane-shutdown-context-audit · 0428 runtime: assess aggregate control-plane shutdown bound #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/controlplaneruntime/server_run.go#L492-L529), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-409-controlplane-shutdown-context-audit.md)  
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
- Inspect `serveControlPlaneServers`, its callers and lifecycle tests at current develop; trace parent cancellation, both shutdown closures, error-channel collection, and the ordering of docs/server shutdown.
- Calculate the maximum aggregate shutdown delay from the actual control flow and per-server timeout, and determine whether timeout errors or goroutine results can be lost.
- Recommend one bounded follow-up with exact source/tests only if shutdown can exceed its intended lifecycle budget or lose errors; otherwise document why detached shutdown contexts are necessary and bounded.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments.

## Acceptance

- Record current develop SHA and trace parent cancellation through both shutdown calls and goroutine completion.
- State the maximum aggregate delay and exact timeout/error behavior.
- Save the report at `evidence/2026-12-02/0428-409-controlplane-shutdown-context-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, shutdown call ordering and aggregate bound, and disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

Current develop's `serveControlPlaneServers` creates separate background-derived timeout contexts in its docs/server shutdown closures at `internal/controlplaneruntime/server_run.go:496,512`. The audit determines whether their sequential/parallel execution and final error collection preserve the intended shutdown contract.


## Luna-Disposition — 2026-12-02

Diagnose angenommen und geschlossen; keine Produktänderung und kein Folgeauftrag. Shutdown der Control-plane- und Docs-Server erfolgt bewusst sequenziell mit je frischem `shutdownTimeout()`-Context. Bei 10 s Standardwert beträgt der aggregierte Maximalverzug 20 s; Timeout-/Shutdownfehler werden zurückgegeben. Das ist begrenzt und erhält graceful drain nach Parent-Cancel. Quelle: `evidence/2026-12-02/0428-409-controlplane-shutdown-context-audit.md`.
