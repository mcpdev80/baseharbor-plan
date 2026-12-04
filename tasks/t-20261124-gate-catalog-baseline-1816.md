---
id: t-20261124-gate-catalog-baseline-1816
card_number: "0428-261"
card_short_title: "Perses Trusted Plan baseline"
type: task
areas: [ci, observability]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: "Make the changed Perses and environment source paths in Core #1816, #1810 and #1809 discoverable to the existing Docker and…"
kanban_title: 0428-261 · Perses Trusted Plan baseline
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1817]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
kanban_followup_needed: "#1817 and consuming #1816/#1810/#1809 are merged, but no hosted run is recorded on final PR head d76aea570adafb670af2e4a620bb1f1bd30e8ce1 or merge 6df6807e7651b38fc142559ea9780238264b6d8f. Run 45290693530 is on earlier draft head 3bae61a71a66913e50f92b94e486a15a3253d74f. Recover exact integration qualification and verify consuming PR check selection before review/acceptance."
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-24/0428-261-gate-catalog-baseline-1816/round-1.md", "https://github.com/mcpdev80/baseharbor/commit/6df6807e7651b38fc142559ea9780238264b6d8f", "https://github.com/mcpdev80/baseharbor/pull/1816", "https://github.com/mcpdev80/baseharbor/actions/runs/45290693530"]
---

- [ ] t-20261124-gate-catalog-baseline-1816 · CI/catalog: add 3 Trusted Plan rows to develop pr-gate-coverage.json #task #release/v0-4-28 #status/planned #view/planned #area/ci #area/observability #kind/task
    <!-- generated:card -->
    **PR:** [baseharbor#1817](https://github.com/mcpdev80/baseharbor/pull/1817)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-24/0428-261-gate-catalog-baseline-1816/round-1.md), [proof 2](https://github.com/mcpdev80/baseharbor/commit/6df6807e7651b38fc142559ea9780238264b6d8f), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1816), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/45290693530)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** not set  
**PRs:** [baseharbor#1817](https://github.com/mcpdev80/baseharbor/pull/1817)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the changed Perses and environment source paths in Core #1816, #1810 and #1809 discoverable to the existing Docker and rootless Podman data-capabilities checks.

## Scope

Core #1817 adds the seven source records in `scripts/pr-gate-coverage.json`. It uses the two existing data-capabilities checks. Product code, workflow definitions and gate scope remain outside this card.

## Acceptance

- Verify the catalog on the final #1817 head and verify that the integrated seven records reference the intended source files and existing gates.
- Record exact-head hosted qualification for #1817 or recover the corresponding exact integration receipt. Evidence from draft head `3bae61a7` covers that draft only.
- Verify how the consuming PRs select their required checks. Keep individual Perses and environment product acceptance on the consuming cards.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

Candidate green: #1817 draft, head 3bae61a7 on develop d4fa8c589, run 45290693530 terminal success; diff = ONLY scripts/pr-gate-coverage.json adding EXACTLY the 3 data.capabilities rows (verified). Trusted Plan aggregate SKIPPED while draft. MERGE-FROST: Owner advances #1817 to ready + merges when green -> then rebase #1816 -> exact-head Hosted green. No lane merge; no Codex.

Expanded: #1817 now carries 6 develop-baseline rows — 3 for #1816 (cmd/baha app_status_collect/_perses_alert_evaluator_0428_152_test/perses_lifecycle) + 3 for #1810 (internal/application/perses_lifecycle_go, internal/metrics/perses_backend_status_go + _test_go). ALL surfaces docker+podman data.capabilities (validator-exact). Draft to develop d4fa8c589. Owner advance+merge once -> unblocks #1816 (rebase) AND #1810 (Trusted Plan). No lane merge; no Codex.

#1817 = 7 develop-baseline rows total: 3 for #1816 (cmd/baha app_status_collect/_perses_alert_evaluator_0428_152_test/perses_lifecycle) + 3 for #1810 (internal/application/perses_lifecycle, internal/metrics/perses_backend_status + _test) + 1 for #1809 (cmd/baha/environment_operations). ALL docker+podman data.capabilities; scripts file only; draft to develop d4fa8c589. Owner advance+merge unblocks #1816+#1810+#1809 rebases. No lane merge; no Codex.

NOT owner-ready yet: head a54df7cf has 6 rows but MISSING source.cmd_baha_environment_operations_go (required by #1809 exact Trusted Plan run 45292500773, docker+podman data.capabilities). w51 re-nudged to push a 7-row head. OWNER: do NOT advance/merge #1817 until all 7 rows present + exact-head CI green. Draft CI now: 5 success/27 skipped/1 active. scripts file only; no lane merge; no Codex.

7 rows now present at head d76aea570 (env_operations 7th landed): 3 for #1816, 3 for #1810, 1 for #1809, all docker+podman data.capabilities, scripts file only, draft to develop d4fa8c589. Owner advance+merge once exact-head Hosted draft/ready checks green -> rebase #1816+#1810+#1809. No lane merge (frost); no Codex.


## Live reconciliation (2026-12-03)

- PR #1817 is `MERGED` to `develop` from head `d76aea570adafb670af2e4a620bb1f1bd30e8ce1`, merge commit `6df6807e7651b38fc142559ea9780238264b6d8f`. It carries seven rows, including the three for #1816 and rows for #1810/#1809. Those three consuming PRs are also merged to `develop` (#1816 merge `cd2fcda7e6704781ee59a9b4c25a38afbd09560e`, #1810 merge `951014e98b2fcdbbb870ed4355c6fca7106654c4`, #1809 merge `840c4a6b6f012a2c698a3b0ee5863c7b82753200`).
- The stored run 45290693530 is on earlier draft head `3bae61a71a66913e50f92b94e486a15a3253d74f`, not the final merged head. The live PR API exposes no reviews and no checks for #1817's branch. Keep Review pending independent review and exact final-head check evidence; catalog integration alone does not establish acceptance.


## Current reclassification — 2026-12-04

PR #1817 is merged at `6df6807e7651b38fc142559ea9780238264b6d8f` from exact final PR head `d76aea570adafb670af2e4a620bb1f1bd30e8ce1`; the seven catalog rows are integrated, and consumer PRs #1816, #1810, and #1809 are also merged. The only recorded hosted run, [45290693530](https://github.com/mcpdev80/baseharbor/actions/runs/45290693530), is on older draft head `3bae61a71a66913e50f92b94e486a15a3253d74f`; no run is associated with final head `d76aea570…` or merge commit `6df6807e…`. The review lane is therefore stale: remain planned until an exact final-head qualification or recoverable integration receipt and the consuming-check selection are verified. No consumer product acceptance is implied.
