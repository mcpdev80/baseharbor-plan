---
id: t-20261202-hunt42-observer-probe-context-audit
card_number: "0428-402"
card_short_title: "Observer probe context audit"
type: review
areas: [runtime, telemetry]
release: v0.4.28
version: ""
parent: v0.4.28
owner: w568-0428-402-observerprobe
kanban_status: active
kanban_lane: active
kanban_summary: "Establish whether the runtime observer's bounded probe can outlive a caller operation because its context starts from…"
kanban_title: 0428-402 · Observer probe context audit
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/runtimeobservability/observer.go#L248-L260
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md
---

## Goal

Establish whether the runtime observer's bounded probe can outlive a caller operation because its context starts from `context.Background`, and whether that behavior has a user-visible consequence.

- [ ] t-20261202-hunt42-observer-probe-context-audit · 0428 hunt H-V42: assess observer probe caller-cancellation behavior #task #release/v0-4-28 #status/active #view/active #area/runtime #area/telemetry #kind/review
    <!-- generated:card -->
    **Owner:** w568-0428-402-observerprobe · **Priority:** low  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/64a16557d2a1493a15acbb8dffb464866c2471ee/internal/runtimeobservability/observer.go#L248-L260), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w568-0428-402-observerprobe  
**Priority:** low  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Scope

- Execution: read-only.
- Inspect the observer probe and its callers on current develop, including the probe's five-second bound, shutdown behavior, and relevant existing tests.
- Determine whether a caller context exists at the probe boundary, whether cancellation should propagate, and whether the probe can delay shutdown or report stale health.
- Recommend one bounded follow-up with exact source/tests if a defect is demonstrated, or disposition the finding with evidence.
- Out of scope: source/test edits, builds, test runs, CI, PR operations, and runtime experiments that change process or observer state.

## Acceptance

- Record current develop SHA and trace the probe entry point and caller lifecycle.
- Explain the Background-derived context behavior and the practical maximum delay or stale-result risk.
- Save the report at `evidence/2026-12-02/0428-402-observer-probe-context-audit.md` with source and test references.
- Make one explicit disposition: narrow implementation follow-up with exact write set and regression, or no product change with rationale.

## Required checks

Read-only source and existing-test inspection only. No tests, builds, CI runs, PR operations, or runtime experiments.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Link the report, measured develop SHA, caller-lifecycle trace, and bounded disposition. This diagnosis does not authorize implementation, acceptance, or merge.

## Source evidence

H-V42 finding F5 identifies `context.WithTimeout(context.Background(), 5*time.Second)` in `internal/runtimeobservability/observer.go:250`. Card 0428-314 dispositioned the separate explicit-cancel leak hypothesis; this card examines only caller cancellation and probe lifecycle semantics.
