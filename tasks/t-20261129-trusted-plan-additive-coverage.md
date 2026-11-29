---
id: t-20261129-trusted-plan-additive-coverage
card_number: "0428-355"
card_short_title: "validate additive source"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: mcpdev80 Owner
kanban_status: wait
kanban_lane: wait
kanban_summary: Permit a product PR to add exact ownership rows for its new changed source paths while the Trusted Plan still protects trusted…
kanban_title: 0428-355 · validate additive source
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894]
sources: []
blocker: ""
wait_reason: "Owner fix required: prevent candidate surfaces from omitting required native gates; re-review exact head."
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1894", "https://github.com/mcpdev80/baseharbor/actions/runs/46282620242", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md"]
  - "https://github.com/mcpdev80/baseharbor/pull/1894"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/46282620242"
---

- [ ] t-20261129-trusted-plan-additive-coverage · 0428-355 CI: validate additive source coverage in same PR #task #release/v0-4-28 #status/wait #view/wait #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 Owner · **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
    **Waiting:** Owner fix required: prevent candidate surfaces from omitting required native gates; re-review exact head.  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** mcpdev80 Owner  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
**Source:** 
<!-- /generated:links -->

## Goal

Permit a product PR to add exact ownership rows for its new changed source paths while the Trusted Plan still protects trusted base gates and mappings. Prove the planner chooses the declared focused gates plus a conservative Go validation floor, and rejects unsafe or incomplete candidate data.

## Scope

- This card tracks the Owner-authored isolated CI fix in PR #1894; the implementation candidate is already open, so do not duplicate or rewrite its changes.
- Current PR files: `.github/workflows/ci.yml`, `scripts/pr-gate-plan.py`, `scripts/test_pr_ci_fallback.py`.
- Current implementation reads candidate additions from the authenticated integration candidate, admits only exact changed unowned `cmd/` or `internal/` source paths, merges those additions onto trusted catalog content, validates against trusted requirements, and retains conservative Go checks.
- Tests already added in `scripts/test_pr_ci_fallback.py`:
  - `ConservativeFallbackTests.test_same_pr_source_uses_additive_candidate_coverage_with_broad_floor`
  - `ConservativeFallbackTests.test_candidate_cannot_replace_trusted_gates_or_existing_source_ownership`
  - `ConservativeFallbackTests.test_mixed_pr_keeps_trusted_existing_gate_when_candidate_removes_it`
  - `ConservativeFallbackTests.test_candidate_workflow_is_backward_compatible_and_uses_verified_candidate`
  - `ConservativeFallbackTests.test_candidate_source_rejects_unknown_or_missing_trusted_gate`
- Out of scope: product candidate catalog rows (owned by their existing PR cards), changes to unrelated policy gates, any bypass/required-check relaxation, release or merge action. No worker may edit these three files in parallel with PR #1894.

## Acceptance

- The current candidate remains exact PR #1894 head `1662f4a3e70d236dba1994f054bae90d2c571844`; the earlier failed run 46282409206 at old head `af4f7d1fea8a08b06eac3ac01dcdb21de3d9b631` is stale and is not acceptance evidence.
- All five listed regression tests execute in the existing Hosted CI Python/planner test gates; exact current run 46282620242 is terminal success on the current SHA and includes `PR · Trusted Plan`, `PR Selected Checks`, `PR · Focused Python`, and `PR · Validation · pr-planner-tests` passing.
- Existing trusted catalog rows, gates, and requirements cannot be replaced, removed, or weakened by candidate input; candidate additions must be exact, unique, schema-valid, and for changed unowned source paths only.
- Candidate additions select their declared trusted gate surfaces and preserve conservative `go-unit-tests`, `go-vet`, and `go-build` checks.
- A PR without `--candidate-coverage` remains backward compatible; invalid schema/release, missing or duplicate rows, unrelated paths, unknown surfaces, and any missing gate fail closed.
- A candidate cannot determine the complete native gate set solely by self-declaring `surfaces`. Required native coverage must be derived from trusted policy or enforced fail-closed; omitting a required Docker/Podman surface may not turn the source change into a passing plan.
- Regression test must model a source whose required native gates are known, omit one or all required candidate surfaces, and prove the planner rejects the candidate or selects the full trusted minimum. A successful Go floor alone is insufficient.
- Codex review finding 1 is blocking: `scripts/pr-gate-plan.py:1897-1918` consumes candidate-declared surfaces; catalog validation verifies syntax, not completeness (`scripts/validate-pr-gate-coverage.py:213-239`, `:53-59`). Review evidence is recorded at `evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md`.
- Independent Codex review of exact head `1662f4a3e70d236dba1994f054bae90d2c571844` passes before any acceptance/merge decision. Product cards 0428-326/327/331/348/349 may integrate the landed planner fix using normal `git merge origin/develop`, then run their own exact-head gates.

## Owner correction required by independent review

- Implement a trusted `NEW_SOURCE_MINIMUMS` allowlist in the validator loaded from the trusted base. Start narrowly: `internal/coreupdate/**` requires both `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; any Native-area profile must name its exact engine and Native check. Do not add broad `cmd/**` or `internal/**` wildcards or a full matrix.
- Unknown new `cmd/` or `internal/` source areas without a trusted profile fail closed. Candidate-declared surfaces may add coverage, but cannot remove trusted minimum surfaces or required Native-check IDs.
- Validate exact changed unowned paths and minimums before returning from `candidate_source_additions`; missing profile, surface, or Native check must produce a path-specific `ValueError` and a nonzero plan result. No broad Go fallback may turn invalid candidate coverage green.
- Required regression: `test_candidate_source_rejects_omitted_trusted_minimum_surfaces` in `scripts/test_pr_ci_fallback.py`: an `internal/coreupdate/ha_spilo_compose.go` candidate omitting Podman fails with the missing surface named; full Docker+Podman coverage resolves and selects both focused gates; unknown-area source fails closed.
- Suggested trusted implementation seam from review: `scripts/validate-pr-gate-coverage.py` around `validate`/component and native-check validation; invoke it from `scripts/pr-gate-plan.py` in `candidate_source_additions`. These files remain Owner scope; no worker may edit them.

## Required checks

- Existing Hosted CI run 46282620242: `PR · Trusted Plan`, `PR Selected Checks`, `PR · Focused Python`, `PR · Validation · pr-planner-tests`, `PR · Validation · ci-policy`, `PR · Validation · ci-actionlint`, and `PR · Validation · ci-executor-tests` all pass at the exact current head.
- Monitor any future run through terminal status and record exact SHA/Run ID. Do not rerun unchanged inputs; no local tests.
- Independent review must inspect the complete current diff and the trusted/candidate data boundary; changed SHA invalidates the prior review and requires fresh exact-head evidence.

## Dependencies and file ownership

- Owned files in this candidate: `.github/workflows/ci.yml`, `scripts/pr-gate-plan.py`, `scripts/test_pr_ci_fallback.py` (Owner-authored PR #1894).
- Product catalog rows remain in their own existing PRs and are explicitly disjoint from this write-set.
- Integration owner for PR #1894: Owner; Plan tracking/disposition: Luna. Flash may not dispatch a conflicting worker to these files.

## Handoff

- PR #1894 OPEN, base `develop`, branch `codex/pr-ci-together-20261129`.
- Current head `1662f4a3e70d236dba1994f054bae90d2c571844`; Hosted CI run 46282620242 terminal success. Earlier run 46282409206 failed on superseded SHA `af4f7d1fea8a08b06eac3ac01dcdb21de3d9b631`.
- State: review candidate; no acceptance, merge, bypass, or release implied. Next: independent Codex review of exact head, then standard merge gates if all pass.

Owner implementation candidate at exact head 1662f4a3e70d236dba1994f054bae90d2c571844; run 46282620242 is terminal success on that head. Earlier failure 46282409206 is for superseded head af4f7d1fea8a08b06eac3ac01dcdb21de3d9b631. Independent Codex review remains required; no acceptance or merge.

Independent Codex review BLOCKED merge at exact head 1662f4a3e70d236dba1994f054bae90d2c571844. Finding: PR-controlled surfaces can omit required native gates; green aggregate checks do not prove complete source coverage. Owner-scope planner fix and negative regression test are required. Preserve current PR and CI evidence; no parallel CI-file edits, no acceptance, no merge.
