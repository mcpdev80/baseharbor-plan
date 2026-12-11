---
id: t-20261128-hunt49-archived-gates-validator-blindspot
card_number: "0428-340"
card_short_title: "archived gate validation"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Refresh the archived-gate validator diagnosis against the current develop SHA. Establish whether the release-gate validator…
kanban_title: 0428-340 · archived gate validation
priority: "normal"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-340-w465-diagnostic.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-340-refresh.md"]
---

- [x] t-20261128-hunt49-archived-gates-validator-blindspot · 0428 hunt H-V49: archived gates in release-requirements.json invisible to validator (dead-name drift undetectable) #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-340-w465-diagnostic.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-340-refresh.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->


## Goal

Refresh the archived-gate validator diagnosis against the current `develop` SHA. Establish whether the release-gate validator detects stale or dead gate IDs retained in archived/retired catalog data, and identify the narrowest safe follow-up if it does not. Reconcile or supersede the 2026-11-30 report.

## Scope

- Execution: read-only
- In scope: refresh read-only inspection of `scripts/release-requirements.json`, `scripts/pre-release-check-plan.py`, `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, and directly relevant tests on current `develop`. Trace how active and archived/retired gate IDs are represented, loaded, validated, and selected; distinguish unknown IDs from valid historical IDs and identify any silent acceptance path. Compare against the 2026-11-30 report.
- Out of scope: edits to product or workflow files, tests, CI runs, PR operations, changing gate policy, or deciding which historical gates should be removed.
- Execution: read-only

## Required output

- Exact current `develop` SHA and relevant `file:line` references; identify any differences from the prior report.
- A compact table of catalog state, validator behavior, and whether stale/unknown IDs fail visibly or are ignored.
- One narrowly scoped implementation/test recommendation, clearly marked as a proposal for Coordinator; no code changes.

## Acceptance

- Record the exact current `develop` SHA and cite the catalog and validator behavior with `file:line` evidence.
- Trace archived/retired gate IDs through parsing and validation, including a concrete example or state why none exists.
- State whether dead names are rejected, reported, or silently ignored, and why.
- Deliver only the bounded read-only refresh at `evidence/2026-12-01/0428-340-refresh.md` and one follow-up recommendation; do not edit product files or run tests/CI.

## Required checks

- Read-only review only; no tests, CI, or PR are expected for this diagnostic card.

## Dependencies and file ownership

- Owned files or areas: `scripts/release-requirements.json`, `scripts/pre-release-check-plan.py`, `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, and directly relevant tests, read-only only.
- Shared files: none; report any proposed follow-up to Coordinator before implementation.

## Handoff

- Prior report: [2026-11-30 diagnosis](../evidence/2026-11-30/0428-340-w465-diagnostic.md), measured on develop `59205b274d004dc7c71bd6e114660e9c73440267`. Refresh against current develop and save to `evidence/2026-12-01/0428-340-refresh.md`; read-only, no tests/CI, implementation, or PR.


## Coordinator-Disposition / Abnahme — 2026-12-01

Der aktuelle Refresh wurde inhaltlich gegengeprüft; Coordinator bestätigt die Messung am aktuellen develop-Stand. Die vier Commits seit `59205b274d` ändern nur die beiden Development-Guidelines, nicht die geprüften Gate-/Workflow-Dateien. Der w465-Befund bleibt damit gültig: Fail-loud-Pfade bestehen, unreferenzierte tote Katalog-IDs bleiben ohne eigenständigen Flag. Read-only-Akzeptanz des Diagnoseauftrags; keine Produktänderung, CI oder PR-Aktion erfolgt. Die vorgeschlagene Self-Check-Implementierung ist ein Vorschlag und wird nicht stillschweigend in diesen abgeschlossenen Scope aufgenommen.
