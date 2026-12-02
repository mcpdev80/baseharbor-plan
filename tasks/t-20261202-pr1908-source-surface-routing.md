---
id: t-20261202-pr1908-source-surface-routing
card_number: "0428-398"
card_short_title: "identify existing surfaces for"
type: review
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Find an evidence-backed existing trusted source surface for the two prerequisite guards in PR #1908, or establish that the…"
kanban_title: 0428-398 · identify existing surfaces for
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1908]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1908", "https://github.com/mcpdev80/baseharbor/actions/runs/46328195859"]
---

- [x] t-20261202-pr1908-source-surface-routing · CI: identify existing surfaces for PR 1908 #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/review
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1908](https://github.com/mcpdev80/baseharbor/pull/1908)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1908), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46328195859)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1908](https://github.com/mcpdev80/baseharbor/pull/1908)  
**Source:** 
<!-- /generated:links -->

## Goal

Find an evidence-backed existing trusted source surface for the two prerequisite guards in PR #1908, or establish that the current gate model has no matching surface and state the precise missing capability.

## Scope

- Execution: read-only.
- Refresh PR #1908 head/base/develop and 0428-294 ownership before analysis.
- Inspect the current develop catalog, supported trusted-planner mapping rules, existing package/unit checks and related source rows for `internal/development/pinned_git_archive.go` and `cmd/baha/dev_hosts.go`.
- Distinguish source classification from executable gate routing; propose only existing surface IDs supported by their actual semantics, or mark UNKNOWN with the exact evidence needed.
- Out of scope: product or Plan edits, catalog/workflow/planner changes, tests/builds, CI dispatch/reruns, comments/reviews, branch/PR updates or cleanup.

## Acceptance

- Record exact PR head/base/develop SHAs, changed paths and source file:line caller/effect evidence.
- Enumerate the relevant existing surface IDs and executable gate routes; justify any proposed mapping or explicitly state why none fits.
- State whether 0428-294 can safely add rows without misclassifying the guards and identify any shared write-set coordination.
- Save a redacted report under coordinator/evidence/handoff-2026-12-02/ and return its path to Luna through V2.

## Required checks

Read-only inspection only. No tests, builds, CI dispatch/reruns, comments, reviews or mutations.

## Dependencies and file ownership

- Dependencies: none; read-only diagnosis can run alongside 0428-294 without writing its files.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Luna PO-Disposition — Handoff 2461

The read-only diagnosis is accepted as a diagnosis only. Both changed paths are host-side guards; no existing surface ID semantically fits. Keep the source class `other` and executable surface mapping UNKNOWN; do not map to Docker/Podman data-capabilities or invent a new ID without Planner semantics. Prefer the existing 0428-388 forward-registration route only after its current dependencies and same-PR behavior are verified. PR #1908 remains open and unaccepted; no CI rerun was authorized by this diagnosis.
