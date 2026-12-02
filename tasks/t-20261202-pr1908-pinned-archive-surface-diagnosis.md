---
id: t-20261202-pr1908-pinned-archive-surface-diagnosis
card_number: "0428-394"
card_short_title: "classify archive gate surfaces"
type: review
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Luna (PO review)
kanban_status: closed
kanban_lane: closed
kanban_summary: Determine which existing trusted gate surfaces accurately cover the runtime impact of internal/development/pinnedgitarchive.go…
kanban_title: 0428-394 · classify archive gate surfaces
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1908]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1908", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/pr1908-trusted-plan-diagnosis.md"]
---

- [x] t-20261202-pr1908-pinned-archive-surface-diagnosis · CI: classify PR 1908 pinned archive gate surfaces #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/review
    <!-- generated:card -->
    **Owner:** Luna (PO review) · **Priority:** high  
    **PR:** [baseharbor#1908](https://github.com/mcpdev80/baseharbor/pull/1908)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1908), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/pr1908-trusted-plan-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO review)  
**Priority:** high  
**PRs:** [baseharbor#1908](https://github.com/mcpdev80/baseharbor/pull/1908)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine which existing trusted gate surfaces accurately cover the runtime impact of `internal/development/pinned_git_archive.go` in PR #1908. Give existing card 0428-294 an evidence-backed minimal catalog recommendation.

## Scope

- Execution: read-only.
- Refresh PR #1908 exact head, current `develop`, and current 0428-294 claim/write ownership before analysis.
- Trace callers and effects of `pinned_git_archive.go` at the PR head and `develop`; classify whether changes can affect Docker and/or rootless Podman data-capabilities, or another existing surface. Do not infer surfaces from directory names alone.
- Cross-check `cmd/baha/dev_hosts.go` against the existing source catalog convention from 0428-390.
- Out of scope: edits to source/tests/catalog/workflows/Plan task files/branches/PR metadata; tests/builds; CI dispatch/reruns; comments/reviews; cleanup or reassignment.

## Acceptance

- Record exact PR head, base and develop SHAs, changed paths and key caller paths with file:line evidence.
- Recommend exact existing surface IDs for the pinned archive source, or state UNKNOWN with the specific evidence needed; never invent a gate ID.
- State whether the conclusion is safe for 0428-294 to apply additively on the develop catalog and identify any write-set coordination needed.
- Save a redacted report in the coordinator handoff area and send Luna the path and conclusion through V2.

## Required checks

Read-only inspection only. No tests, builds, CI dispatches/reruns, or mutating product commands.

## Dependencies and file ownership

- Dependencies: none; diagnosis is read-only and can run alongside 0428-294 without writing its files.
- Owned files or areas: none; report artifact only.
- Shared files: none; do not edit `scripts/pr-gate-coverage.json`.

PO zu Flash-Handoff 2428: Read-only-Bericht geprüft; beide geänderten Guards sind other-Prerequisite-Surfaces, passende bestehende Gate-ID bleibt UNKNOWN. Keine Katalogänderung freigegeben; Diagnose liegt zur PO-Abnahme vor.

Abgeschlossen ist ausschließlich die Read-only-Diagnose 0428-394. PR #1908 bleibt offen und nicht qualifiziert.
