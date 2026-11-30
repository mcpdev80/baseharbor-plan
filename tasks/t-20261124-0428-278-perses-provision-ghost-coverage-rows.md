---
id: t-20261124-0428-278-perses-provision-ghost-coverage-rows
card_number: "0428-278"
card_short_title: "gate-plan ghost source rows"
type: bug
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: "laptop-worker-2 (LobeHub BHR-5 completed)"
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-278 · gate-plan ghost source rows
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1889]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-24/postmerge-verify-2b9a2c6d.md
  - https://github.com/mcpdev80/baseharbor/actions/runs/46426940914
  - https://github.com/mcpdev80/baseharbor/pull/1889
  - https://github.com/mcpdev80/baseharbor/commit/a8e96547f1f586d83f08d77a382755cd8dbb7552
---

- [x] t-20261124-0428-278-perses-provision-ghost-coverage-rows · gate-plan ghost source rows #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** laptop-worker-2 (LobeHub BHR-5 completed) · **Priority:** low  
    **PR:** [baseharbor#1889](https://github.com/mcpdev80/baseharbor/pull/1889)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-24/postmerge-verify-2b9a2c6d.md), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46426940914), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1889), [proof 4](https://github.com/mcpdev80/baseharbor/commit/a8e96547f1f586d83f08d77a382755cd8dbb7552)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** laptop-worker-2 (LobeHub BHR-5 completed)  
**Priority:** low  
**PRs:** [baseharbor#1889](https://github.com/mcpdev80/baseharbor/pull/1889)  
**Source:** 
<!-- /generated:links -->

## Problem (read-only post-merge desk finding, §3.3.5 Fund→Karte)

- Where: `scripts/pr-gate-plan.py` — when a `scripts/pr-gate-coverage.json` row declares `source.internal_metrics_perses_dashboard_provision_go` → `internal/metrics/perses_dashboard_provision.go` (and the `_test.go` twin) but that file is ABSENT on the current develop tree, the tool matches the changed file via `changed.startswith(row["path"])` longest-prefix absorption and silently maps it to the parent `internal/metrics` data-capabilities gate, WITHOUT flagging the missing declared file.
- Consequence: #1822 (6-row baseline) currently carries TWO ghost rows (perses_dashboard_provision.go + _test.go) that own no gate until #1819 (which adds those files) merges. A typo'd or stale path would likewise be tolerated instead of failing loud.
- Severity: Low. The rows are intended forward-registration for the stacked #1819 producer; they become live on #1819 merge. Risk is the silent-tolerance of a wrong/missing path.

## Owner decision — 2026-11-25

Choose the fail-loud behavior. The planner must report a clear error when a coverage row points to a source absent from the candidate tree; it must not silently absorb a missing/typoed path into a parent gate. Forward registration is valid only when the declared source is present in the same candidate and its intended gate is selected.

## Acceptance

- Add the candidate-tree presence guard in `scripts/pr-gate-plan.py` and cover missing and present source rows.
- The missing source case fails with the path and source ID; the present source case selects its declared gate.
- Use the existing Trusted Plan and selected-check workflows; no new pipeline or self-hosted runner.
- Prove positive selection for a relevant source change and that unrelated changes do not select unnecessary native gates.
- Record exact candidate SHA, test, selected gate, trigger, and actual run.

## Handoff

- **Lösung (Codex-Lane w118):** Befund: Kartenloesung = ghost-Zeilen in scripts/pr-gate-plan.py entfernen/fixen -> scripts/** Owner-Scope; Lane hat keine Aenderung gesetzt (Disjunktheit zu 0428-265-Selector-Konflikt gewahrt). Owner-Entscheidung noetig, dann Re-Kommissionierung.

## Handoff to Codeman (2026-11-29)

Historical handoff: #1889 was open at `5520284b9df3048a65de364a4160a6d64042151e`. The final candidate no longer changes `.github/workflows/ci.yml`; planner writes were reviewed against the paused 0428-272 lane.

## Accepted and closed — 2026-11-30

- Exact candidate `8250cf4df90c9529c20c3ad33edb47ebf068917f`; merged to `develop` as `a8e96547f1f586d83f08d77a382755cd8dbb7552`.
- Focused run [46426940914](https://github.com/mcpdev80/baseharbor/actions/runs/46426940914): `PR Selected Checks` passed. Selected validations `ci-executor-tests`, `ci-policy`, `pr-planner-tests`, and `receipt-execution-tests` passed; Docker, Podman, Go-runtime and unrelated release checks were skipped by the Trusted Plan.
- Acceptance binding: missing candidate source fails with its path/source ID; a same-candidate source selects `atomic/docker/data-capabilities`; unrelated documentation selects no runtime gate. Covered by `pr-planner-tests` on the exact candidate SHA.
