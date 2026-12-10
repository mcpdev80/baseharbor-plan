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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Make the changed Perses and environment source paths in Core #1816, #1810 and #1809 discoverable to the existing Docker and…"
kanban_title: 0428-261 · Perses Trusted Plan baseline
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1817, mcpdev80/baseharbor#1980]
merge_heads: ["mcpdev80/baseharbor#1817@d76aea570adafb670af2e4a620bb1f1bd30e8ce1", "mcpdev80/baseharbor#1980@ccc3b694f6acf969789ae57a00d2a26f594caa23"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
kanban_followup_needed: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-24/0428-261-gate-catalog-baseline-1816/round-1.md", "https://github.com/mcpdev80/baseharbor/commit/6df6807e7651b38fc142559ea9780238264b6d8f", "https://github.com/mcpdev80/baseharbor/pull/1816", "https://github.com/mcpdev80/baseharbor/actions/runs/45290693530", "https://github.com/mcpdev80/baseharbor/pull/1980", "https://github.com/mcpdev80/baseharbor/actions/runs/47892793085", "https://github.com/mcpdev80/baseharbor/actions/runs/47894463537", "https://github.com/mcpdev80/baseharbor/commit/4ea3e2820bdc3af149f4551aa06c4fd19002672b"]
---

- [x] t-20261124-gate-catalog-baseline-1816 · CI/catalog: add 3 Trusted Plan rows to develop pr-gate-coverage.json #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/observability #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1817](https://github.com/mcpdev80/baseharbor/pull/1817), [baseharbor#1980](https://github.com/mcpdev80/baseharbor/pull/1980)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-24/0428-261-gate-catalog-baseline-1816/round-1.md), [proof 2](https://github.com/mcpdev80/baseharbor/commit/6df6807e7651b38fc142559ea9780238264b6d8f), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1816), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/45290693530), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1980), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47892793085), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537), [proof 8](https://github.com/mcpdev80/baseharbor/commit/4ea3e2820bdc3af149f4551aa06c4fd19002672b)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1817](https://github.com/mcpdev80/baseharbor/pull/1817), [baseharbor#1980](https://github.com/mcpdev80/baseharbor/pull/1980)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the changed Perses and environment source paths in Core #1816, #1810 and #1809 discoverable to the existing Docker and rootless Podman data-capabilities checks.

## Scope

Core #1817 adds the seven source records in `scripts/pr-gate-coverage.json`. It uses the two existing data-capabilities checks. Product code, workflow definitions and gate scope remain outside this card.

## Acceptance

- Verify the catalog on the final #1817 head and verify that the integrated seven records reference the intended source files and existing gates.
- Record exact-head hosted qualification for #1817 or recover the corresponding exact integration receipt if one exists. If it cannot be recovered, preserve that historical gap and qualify a corrected candidate without claiming a retroactive PASS. Evidence from draft head `3bae61a7` covers that draft only.
- Verify how the consuming PRs select their required checks. Keep individual Perses and environment product acceptance on the consuming cards.
- For a corrected candidate, record test → check or native gate → source or integration trigger → exact SHA → terminal result. Require successful Docker and rootless Podman execution, a verified merge witness on `develop`, and independent acceptance. The corrected candidate does not retroactively qualify #1817.

- **Test binding (select exactly one):** ☒ normal (auto-discovered in the existing `PR · Validation · pr-planner-tests` check for `scripts/test_pr_gate_plan.py`). Native runtime acceptance uses the existing Docker and rootless Podman Data Capabilities gates.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

Candidate green: #1817 draft, head 3bae61a7 on develop d4fa8c589, run 45290693530 terminal success; diff = ONLY scripts/pr-gate-coverage.json adding EXACTLY the 3 data.capabilities rows (verified). Trusted Plan aggregate SKIPPED while draft. MERGE-FROST: Owner advances #1817 to ready + merges when green -> then rebase #1816 -> exact-head Hosted green. No lane merge; no review worker.

Expanded: #1817 now carries 6 develop-baseline rows — 3 for #1816 (cmd/baha app_status_collect/_perses_alert_evaluator_0428_152_test/perses_lifecycle) + 3 for #1810 (internal/application/perses_lifecycle_go, internal/metrics/perses_backend_status_go + _test_go). ALL surfaces docker+podman data.capabilities (validator-exact). Draft to develop d4fa8c589. Owner advance+merge once -> unblocks #1816 (rebase) AND #1810 (Trusted Plan). No lane merge; no review worker.

#1817 = 7 develop-baseline rows total: 3 for #1816 (cmd/baha app_status_collect/_perses_alert_evaluator_0428_152_test/perses_lifecycle) + 3 for #1810 (internal/application/perses_lifecycle, internal/metrics/perses_backend_status + _test) + 1 for #1809 (cmd/baha/environment_operations). ALL docker+podman data.capabilities; scripts file only; draft to develop d4fa8c589. Owner advance+merge unblocks #1816+#1810+#1809 rebases. No lane merge; no review worker.

NOT owner-ready yet: head a54df7cf has 6 rows but MISSING source.cmd_baha_environment_operations_go (required by #1809 exact Trusted Plan run 45292500773, docker+podman data.capabilities). w51 re-nudged to push a 7-row head. OWNER: do NOT advance/merge #1817 until all 7 rows present + exact-head CI green. Draft CI now: 5 success/27 skipped/1 active. scripts file only; no lane merge; no review worker.

7 rows now present at head d76aea570 (env_operations 7th landed): 3 for #1816, 3 for #1810, 1 for #1809, all docker+podman data.capabilities, scripts file only, draft to develop d4fa8c589. Owner advance+merge once exact-head Hosted draft/ready checks green -> rebase #1816+#1810+#1809. No lane merge (frost); no review worker.

## CQO qualification — 2026-12-06

- **Disposition: not accepted; exact qualification remains incomplete.** Option C is rejected because the missing execution evidence cannot be accepted as business risk by Quality.
- GitHub API recheck found zero workflow runs for #1817 final head `d76aea570adafb670af2e4a620bb1f1bd30e8ce1`, merge `6df6807e7651b38fc142559ea9780238264b6d8f`, and each consuming PR's final head and merge commit. The sole recorded run `45290693530` is for the earlier draft head only.
- Independently checked out Core merge `6df6807e7651b38fc142559ea9780238264b6d8f`, reconstructed the exact consumer diffs from their PR base/head commits, and executed the trusted-base `scripts/pr-native-gate-plan.py` with the base commit's catalog and requirements. Results: #1816 → `include: []`; #1810 → `native/docker/perses-runtime-smoke` only; #1809 → `include: []`.
- The seven catalog rows declare Docker and Podman data-capabilities surfaces, but `scripts/validate-pr-gate-coverage.py::resolve_native_checks` selects native gates by component ID membership in each native check's `source_components`. The new rows are absent from those lists. The declared surfaces alone therefore do not select Docker/Podman data-capabilities for the affected consumer paths.
- The separate `scripts/pr-gate-plan.py` output for all three exact consumer diffs also reported `coverage_status: unresolved`; this is not a passing Hosted result. No runtime tests were run in this planning workspace.
- **Required next step:** correct the native gate catalog bindings in the Core routing follow-up, then run the native Docker and Podman gates on the accepted candidate and capture the exact candidate SHA and terminal Hosted results. Independent CQO recheck follows. Individual Perses/environment product acceptance stays on the consumer cards.

- Evidence detail: [CQO exact-head and selector qualification](../evidence/2026-12-06/0428-261-trusted-plan-cqo-qualification.md).

## Corrected candidate qualification before integration — 2026-12-07

- At this qualification stage, [Core #1980](https://github.com/mcpdev80/baseharbor/pull/1980) was open at head `ccc3b694f6acf969789ae57a00d2a26f594caa23` against base `e89cefe2ada6b28327bf8ce2d49f35025b50b31c`. Its write-set was limited to `scripts/pr-gate-coverage.json`, `scripts/pr-gate-plan.py`, and `scripts/test_pr_gate_plan.py`.
- Exact changed-file replays for #1816, #1810, and #1809 resolve coverage and select both existing Data Capabilities gates. The regression test `test_exact_perses_consumer_pr_diffs_resolve_with_existing_gates` ran in [PR Planner Tests](https://github.com/mcpdev80/baseharbor/actions/runs/47892793085/job/146887441701) at the candidate head: 75 tests, `OK`. The same PR-triggered run's [Focused Python job](https://github.com/mcpdev80/baseharbor/actions/runs/47892793085/job/146887441692) completed 362 tests, `OK (skipped=2)`; the unrelated skips are not counted as native gate evidence.
- The targeted [native runtime run](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537) used that exact candidate head and the pinned Demo SHA. Its [Docker Data Capabilities job](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537/job/146895098534) and [rootless Podman Data Capabilities job](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537/job/146895098630) each executed the runtime gate and ended `PASS` with an evidence manifest.
- Independent quality review classified the candidate routing as qualified but the product card as **not accepted at that stage**: #1980 had not been merged, so an integrated `develop` witness was still missing. The historical #1817 final head and merge remain without an original hosted CI pass.

## Accepted corrected integration — 2026-12-07

- [Core #1980](https://github.com/mcpdev80/baseharbor/pull/1980) merged the reviewed head `ccc3b694f6acf969789ae57a00d2a26f594caa23` into `develop` from base `e89cefe2ada6b28327bf8ce2d49f35025b50b31c`. The [merge commit](https://github.com/mcpdev80/baseharbor/commit/4ea3e2820bdc3af149f4551aa06c4fd19002672b) is `4ea3e2820bdc3af149f4551aa06c4fd19002672b`, also verified as the post-merge `develop` tip. Its write-set is exactly the three Planner and catalog files listed above. Independent post-merge quality review passed without findings.
- The exact changed-path replays for [#1816](https://github.com/mcpdev80/baseharbor/pull/1816), [#1810](https://github.com/mcpdev80/baseharbor/pull/1810), and [#1809](https://github.com/mcpdev80/baseharbor/pull/1809) are `resolved` and select both existing Data Capabilities gates. The #1810 replay also selects both Observability gates and `integration/static/public-contracts`; #1809 also selects `integration/docker/coreless-lifecycle`. Unmapped neighboring paths remain unresolved.

| Test | Check or gate | Selection trigger | Exact candidate SHA | Execution result |
| --- | --- | --- | --- | --- |
| `test_exact_perses_consumer_pr_diffs_resolve_with_existing_gates` and the Planner regression suite | [PR Validation · pr-planner-tests](https://github.com/mcpdev80/baseharbor/actions/runs/47892793085/job/146887441701) | PR #1980 changes `scripts/pr-gate-plan.py` and `scripts/test_pr_gate_plan.py`; normal package discovery | `ccc3b694f6acf969789ae57a00d2a26f594caa23` | 75 tests, `OK`; job `success` |
| Trusted source and selected-check planning | [PR Trusted Plan](https://github.com/mcpdev80/baseharbor/actions/runs/47892793085/job/146887244858) and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47892793085/job/146899786589) | PR #1980 catalog/Planner diff against the trusted base | `ccc3b694f6acf969789ae57a00d2a26f594caa23` | Both jobs `success` |
| Demo Data Capabilities on Docker | [Native Docker Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537/job/146895098534) | #1816/#1810/#1809 changed-path replays select the gate; targeted Pre-Release dispatch executes the exact candidate | `ccc3b694f6acf969789ae57a00d2a26f594caa23` | Runtime gate `PASS`; [manifest](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537/artifacts/16095650632) |
| Demo Data Capabilities on rootless Podman | [Native Podman Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537/job/146895098630) | #1816/#1810/#1809 changed-path replays select the gate; targeted Pre-Release dispatch executes the exact candidate | `ccc3b694f6acf969789ae57a00d2a26f594caa23` | Runtime gate `PASS`; [manifest](https://github.com/mcpdev80/baseharbor/actions/runs/47894463537/artifacts/16095484097) |

The targeted runtime workflow started from the then-current base but used the explicit candidate ref above for both executed gates. Post-merge Docker and Podman Core selector jobs ran at the merge SHA, while their native Single Default test jobs were skipped; those runs are not additional runtime passes. The original #1817 final head and merge still have no original hosted CI pass and are not retroactively qualified. The maintainer accepts the corrected gate-routing baseline after independent post-merge quality review and the verified integration witness. Individual Perses and environment product acceptance remains on the consumer cards; this record authorizes no release, promotion, tagging, or product publication.


## Live reconciliation (2026-12-03)

- PR #1817 is `MERGED` to `develop` from head `d76aea570adafb670af2e4a620bb1f1bd30e8ce1`, merge commit `6df6807e7651b38fc142559ea9780238264b6d8f`. It carries seven rows, including the three for #1816 and rows for #1810/#1809. Those three consuming PRs are also merged to `develop` (#1816 merge `cd2fcda7e6704781ee59a9b4c25a38afbd09560e`, #1810 merge `951014e98b2fcdbbb870ed4355c6fca7106654c4`, #1809 merge `840c4a6b6f012a2c698a3b0ee5863c7b82753200`).
- The stored run 45290693530 is on earlier draft head `3bae61a71a66913e50f92b94e486a15a3253d74f`, not the final merged head. The live PR API exposes no reviews and no checks for #1817's branch. Keep Review pending independent review and exact final-head check evidence; catalog integration alone does not establish acceptance.


## Current reclassification — 2026-12-04

PR #1817 is merged at `6df6807e7651b38fc142559ea9780238264b6d8f` from exact final PR head `d76aea570adafb670af2e4a620bb1f1bd30e8ce1`; the seven catalog rows are integrated, and consumer PRs #1816, #1810, and #1809 are also merged. The only recorded hosted run, [45290693530](https://github.com/mcpdev80/baseharbor/actions/runs/45290693530), is on older draft head `3bae61a71a66913e50f92b94e486a15a3253d74f`; no run is associated with final head `d76aea570…` or merge commit `6df6807e…`. The review lane is therefore stale: remain planned until an exact final-head qualification or recoverable integration receipt and the consuming-check selection are verified. No consumer product acceptance is implied.
