---
id: t-20261128-hunt49-archived-gates-validator-blindspot
card_number: "0428-340"
card_short_title: "archived gate validation"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: "Luna (handoff; no active worker)"
kanban_status: wait
kanban_lane: wait
kanban_summary: Establish with current-source evidence whether the release-gate validator detects stale or dead gate IDs retained in…
kanban_title: 0428-340 · archived gate validation
priority: "normal"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: "Read-only report and exact source citations are published; Maintainer disposition is pending. The review state requires a PR, which this no-PR diagnostic contract excludes."
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-340-w465-diagnostic.md"]
---

- [ ] t-20261128-hunt49-archived-gates-validator-blindspot · 0428 hunt H-V49: archived gates in release-requirements.json invisible to validator (dead-name drift undetectable) #task #release/v0-4-28 #status/wait #view/wait #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Luna (handoff; no active worker) · **Priority:** normal  
    **Waiting:** Read-only report and exact source citations are published; Maintainer disposition is pending. The review state requires a PR, which this no-PR diagnostic contract excludes.  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-340-w465-diagnostic.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (handoff; no active worker)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->


## Goal

Establish with current-source evidence whether the release-gate validator detects stale or dead gate IDs retained in archived/retired catalog data, and identify the narrowest safe follow-up if it does not.

## Scope

- In scope: read-only inspection of `scripts/release-requirements.json`, `scripts/pre-release-check-plan.py`, `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, and directly relevant tests on the current `develop` SHA. Trace how active and archived/retired gate IDs are represented, loaded, validated, and selected; distinguish unknown IDs from valid historical IDs and identify any silent acceptance path.
- Out of scope: edits to product or workflow files, tests, CI runs, PR operations, changing gate policy, or deciding which historical gates should be removed.
- Execution: read-only

## Required output

- Exact `develop` SHA and relevant `file:line` references.
- A compact table of catalog state, validator behavior, and whether stale/unknown IDs fail visibly or are ignored.
- One narrowly scoped implementation/test recommendation, clearly marked as a proposal for Luna; no code changes.

## Acceptance

- Record the exact current `develop` SHA and cite the catalog and validator behavior with `file:line` evidence.
- Trace archived/retired gate IDs through parsing and validation, including a concrete example or state why none exists.
- State whether dead names are rejected, reported, or silently ignored, and why.
- Deliver only the bounded read-only report and one follow-up recommendation; do not edit files or run tests/CI.

## Required checks

- Read-only review only; no tests, CI, or PR are expected for this diagnostic card.

## Dependencies and file ownership

- Owned files or areas: `scripts/release-requirements.json`, `scripts/pre-release-check-plan.py`, `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, and directly relevant tests, read-only only.
- Shared files: none; report any proposed follow-up to Luna before implementation.

## Handoff

- Read-only report complete for `develop` `59205b274d004dc7c71bd6e114660e9c73440267`; exact source lines and a bounded follow-up proposal are recorded in [0428-340 evidence](../evidence/2026-11-30/0428-340-w465-diagnostic.md). No implementation or PR. Maintainer disposition remains pending.
