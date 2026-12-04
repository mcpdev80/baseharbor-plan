---
id: t-20261129-trusted-plan-additive-coverage
card_number: "0428-355"
card_short_title: "validate additive source"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: Permit a product PR to add exact ownership rows for its new changed source paths while the Trusted Plan still protects trusted…
kanban_title: 0428-355 · validate additive source
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894, mcpdev80/baseharbor#1910, mcpdev80/baseharbor#1915]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
kanban_followup_needed: "The historical 58 Area + 15 Native union proposal in this card is superseded by the Owner’s focused-only direction and must not be reintroduced. Preserve the actual product-facing requirement: exact changed-source ownership and complete path-to-test-to-focused-gate evidence, while all trusted base obligations remain additive and fail-closed. 0428-388 is the existing same-PR source-coverage implementation path; accepted 0428-367 supplies trusted-base/candidate-only separation; 0428-422 supplies owner-controlled same-PR native binding for its specifically assigned PRs. These do not prove this card’s source-completeness obligation, so leave it planned pending a focused-only re-scope/review of the merged #1894 implementation; do not add dependencies or claim acceptance."
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1894", "https://github.com/mcpdev80/baseharbor/actions/runs/46282620242", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46311565846", "https://github.com/mcpdev80/baseharbor/pull/1915", "https://github.com/mcpdev80/baseharbor/actions/runs/46416613010"]
  - "https://github.com/mcpdev80/baseharbor/pull/1894"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/46282620242"
---

- [ ] t-20261129-trusted-plan-additive-coverage · 0428-355 CI: validate additive source coverage in same PR #task #release/v0-4-28 #status/planned #view/planned #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894), [baseharbor#1910](https://github.com/mcpdev80/baseharbor/pull/1910), [baseharbor#1915](https://github.com/mcpdev80/baseharbor/pull/1915)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46311565846), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1915), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46416613010), [proof 7](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261122-native-plan-self-selection](t-20261122-native-plan-self-selection.md), [t-20261126-hunt46-destroy-data-loss-vocabulary](t-20261126-hunt46-destroy-data-loss-vocabulary.md)  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894), [baseharbor#1910](https://github.com/mcpdev80/baseharbor/pull/1910), [baseharbor#1915](https://github.com/mcpdev80/baseharbor/pull/1915)  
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

- Earlier heads `1662f4a3e70d236dba1994f054bae90d2c571844`, `260c72283565c1725f5356170071922119f0dafa`, and `26d05b5297330107a2d8d24da00dc6da362af856` and their successful workflow runs are historical only. Latest observed Draft #1894 head is `85e261468615bc760750b25e12e2fca5b250cdd2`; run 46287786419 completed success on that SHA, but `PR Selected Checks`, `PR · Focused Python`, `PR · Trusted Plan`, `PR · Native gate plan`, and `PR · Public Contracts` skip. This is not acceptance evidence.
- All required regression tests must execute in Hosted CI on the final integrated exact head; no earlier run establishes that requirement.
- Existing trusted catalog rows, gates, and requirements cannot be replaced, removed, or weakened by candidate input; candidate additions must be exact, unique, schema-valid, and for changed unowned source paths only.
- Candidate additions select their declared trusted gate surfaces and preserve conservative `go-unit-tests`, `go-vet`, and `go-build` checks.
- A PR without `--candidate-coverage` remains backward compatible; invalid schema/release, missing or duplicate rows, unrelated paths, unknown surfaces, and any missing gate fail closed.
- A candidate cannot determine the complete Area or Native gate set solely by self-declaring `surfaces`. Unknown-source coverage is the trusted union of every focused Area gate and every focused Native check; candidate coverage may add trusted gates but never remove a union member.
- Regression tests must model unknown sources with omitted or narrow candidate surfaces and prove the actual planner, matrix, and final checks preserve every trusted focused ID. A successful Go floor or Boolean `required` flag alone is insufficient.
- Codex review finding 1 is blocking: `scripts/pr-gate-plan.py:1897-1918` consumes candidate-declared surfaces; catalog validation verifies syntax, not completeness (`scripts/validate-pr-gate-coverage.py:213-239`, `:53-59`). Review evidence is recorded at `evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md`.
- Independent Codex review of exact head `1662f4a3e70d236dba1994f054bae90d2c571844` passes before any acceptance/merge decision. Product cards 0428-326/327/331/348/349 may integrate the landed planner fix using normal `git merge origin/develop`, then run their own exact-head gates.

## Historical Owner proposal — superseded 2026-12-04

The following 58 focused Area + 15 Native union proposal was later rejected by the Owner as a global fallback. It is retained only as history and is not a current acceptance criterion or permission to launch/require a broad union.


- Owner selected the trusted PR union for unknown new `cmd/` and `internal/` sources: derive unknown status from trusted base before applying candidate coverage; require 58 PR-focused Area IDs and all 15 trusted focused Native IDs. Five release-only Area IDs stay outside PR execution: `atomic/static/mcp` and `atomic/static/shell-ux` (historically mislabeled focused), plus `atomic/static/ci-fast-check`, `journey/docker`, and `journey/podman` (already selection_scope release-only). `integration/static/public-contracts` remains in the 58 and must use its blocking PR executor. Candidate additions may add trusted IDs, never subtract union members.
- The Owner owns trusted planner/validator/native/final-verifier and `.github/**` changes. Worker card 0428-356 owns disjoint PR executor mapping, stage-boundary handling, the real focused PR runner, focused tests, and exact source rows for the separately identified active requirements.
- Candidate-referenced gate IDs must resolve only through the trusted surface -> gate -> executor -> blocking-job chain. Missing/untrusted IDs, unsupported inputs, or advisory/missing executors fail closed; final verification compares exact expected IDs with actual blocking workflow results.
- Required regressions include `test_candidate_source_rejects_omitted_trusted_minimum_surfaces`, `test_unknown_source_uses_union_of_trusted_area_and_native_gates`, `test_candidate_coverage_cannot_reduce_unknown_source_union`, and `test_candidate_gate_requires_trusted_executor_and_blocks_final_check`; actual outputs and final required-member enforcement must be verified in Hosted CI.

## Required checks

- Run 46282620242 passed the listed checks only on historical head `1662f4a3e70d236dba1994f054bae90d2c571844`; do not reuse it as current evidence.
- Monitor new Hosted runs through terminal status and record exact SHA/Run ID. Do not rerun unchanged inputs; no local tests.
- Independent review must inspect the complete current diff and the trusted/candidate data boundary; changed SHA invalidates the prior review and requires fresh exact-head evidence.

## Dependencies and file ownership

- Owned files in this candidate: `.github/workflows/ci.yml`, `scripts/pr-gate-plan.py`, `scripts/test_pr_ci_fallback.py` (Owner-authored PR #1894).
- Product catalog rows remain in their own existing PRs and are explicitly disjoint from this write-set.
- Integration owner for PR #1894: Owner; Plan tracking/disposition: Luna. Flash may not dispatch a conflicting worker to these files.

## Handoff

- PR #1894 OPEN and Draft, base `develop`, branch `codex/pr-ci-together-20261129`; latest verified head `85e261468615bc760750b25e12e2fca5b250cdd2`.
- Run 46287786419 completed success on that head, but `PR Selected Checks`, `PR · Focused Python`, `PR · Trusted Plan`, `PR · Native gate plan`, and `PR · Public Contracts` are skipped, so no current acceptance evidence exists. Earlier failures and successes belong to prior heads.
- State: wait for 0428-356 executor coverage, Owner workflow/final-verifier integration, exact-head Hosted CI, and independent re-review. No acceptance, merge, bypass, or release implied.

Owner implementation candidate at exact head 1662f4a3e70d236dba1994f054bae90d2c571844; run 46282620242 is terminal success on that head. Earlier failure 46282409206 is for superseded head af4f7d1fea8a08b06eac3ac01dcdb21de3d9b631. Independent Codex review remains required; no acceptance or merge.

Independent Codex review BLOCKED merge at exact head 1662f4a3e70d236dba1994f054bae90d2c571844. Finding: PR-controlled surfaces can omit required native gates; green aggregate checks do not prove complete source coverage. Owner-scope planner fix and negative regression test are required. Preserve current PR and CI evidence; no parallel CI-file edits, no acceptance, no merge.

Owner later selected the trusted focused Area+Native union. Independent review found 19 focused Area gates without PR executor coverage and three active integration requirements without coverage; see `coordinator/evidence/reviews/review-1894-gate-selection.md` §HA-Adoption-Integration. Card 0428-356 tracks the disjoint executor work in this same draft. At latest verification for the new card, #1894 is Draft at `260c72283565c1725f5356170071922119f0dafa`; run 46285500435 is in progress on that SHA, and PR Selected Checks are currently skipped. No acceptance or merge.

## Follow-up evidence — 2026-11-29\n\nPR #1894 is now merged at `5d7386ffed4531afe264a4195271cd19f9c5cb73`. PR #1901 run [46311565846](https://github.com/mcpdev80/baseharbor/actions/runs/46311565846) reproduces a red failure in `PR · Validation · ci-executor-tests`: `ConservativeFallbackTests.test_deleted_source_with_base_cataloged_sibling_resolves_planner_green` fails because `ValueError` was not raised at `scripts/test_pr_ci_fallback.py:230`. This is outside PR #1901’s version-gate change; keep #1901 unaccepted until the Owner-owned planner test/regression has its own disposition and the required gate is green. Existing wait for 0428-356, final exact-head Hosted validation, and independent review remains.

## CI executor regression follow-up — 2026-11-30

PR #1894 merged at develop `5d7386ff`. PR #1901 run [46311565846](https://github.com/mcpdev80/baseharbor/actions/runs/46311565846) failed `ci-executor-tests` at `ConservativeFallbackTests.test_deleted_source_with_base_cataloged_sibling_resolves_planner_green` (expected `ValueError`, none raised). Codex is investigating this focused test independently; w417 retains ownership of PR #1901 and its planner/catalog work. Prior 0428-356 integration and acceptance evidence remain subject to review; this claim does not accept the card.

## Executor regression candidate — 2026-11-30

Focused follow-up [PR #1910](https://github.com/mcpdev80/baseharbor/pull/1910) is draft at `6f27511291ecf16a50b5540f4b45ebfe84032826`. It updates only the ordinary Go-test deletion expectation and retains the separate fail-loud negative coverage for unknown product/native sources. The original targeted test was reproduced failing on develop. The ready-PR plan has no selected runtime gates but selects planner and executor validation suites; assess their cost before enabling it. The PR remains unqualified; no merge or card closure is implied.

## Temporary CI PR disposition — 2026-11-30

Closed [#1896](https://github.com/mcpdev80/baseharbor/pull/1896) and [#1897](https://github.com/mcpdev80/baseharbor/pull/1897) as temporary verification PRs after #1894 merged. Both PR descriptions explicitly prohibit merging; #1896 exercised the draft CI repair, and #1897 was a conservative-floor canary. All observed runs were terminal. Their heads `a4e5bf32162eabe435bf84d1efd8deaeec55da52` and `a03bb328e108ca5c578854b908355c532315cc22`, branches and history remain available. This disposition does not accept 0428-355 or 0428-356, and does not assert that either experiment qualifies the merged candidate.

## Assignment clarification — 2026-11-30

`codex-ci-backlog` is the Owner-authorized independent Codex desktop session, not a Codeman worker or Flash child. This session owns only the focused executor test follow-up in PR #1910; w417 retains its existing #1901 assignment. An absent Codeman worker session for this owner is expected. Draft run [46377421198](https://github.com/mcpdev80/baseharbor/actions/runs/46377421198) passed its single draft job; ready-PR required checks and review remain outstanding. Two targeted local tests passed; hosted acceptance remains outstanding.

## Handoff while qualification is pending — 2026-11-30

The independent Codex session is switching to another non-overlapping open PR while #1910 remains draft. No product acceptance or CI bypass: resume this card when a focused qualification path is available, then complete required checks, independent review and merge before closure.


## PO disposition — Owner/Codex work paused — 2026-11-30

The independent Codex session is switching to another non-overlapping PR while draft #1910 remains open. Keep this card in `wait` until that session resumes it or a focused qualification path is ready. Run 46377421198 has only the draft source/routing job passing; `PR Selected Checks` and substantive checks are skipped. Do not dispatch a duplicate local worker. The PR remains unqualified; existing 0428-356 integration, exact-head Hosted checks, independent review and merge are still required before closure.

## Reason for qualification scope — 2026-11-30

On trusted develop `5d7386ffed4531afe264a4195271cd19f9c5cb73`, `scripts/pr-gate-plan.py` routes paths matching `scripts/test_pr_*` through the generic CI-executor branch and calls `require(CI_CHECKS)`. That fixed group includes `pr-planner-tests`, `ci-policy`, `ci-executor-tests` and `receipt-execution-tests` even for the one-file #1910 test change; `pr-planner-tests` includes the complete planner suite as well as the changed fallback test. The statically computed plan is resolved, `broad_required=false`, with no runtime gates. This is evidence of an overly broad validation selection, not permission to omit currently required checks. The shared planner is in the active #1901 lane: preserve its ownership and coordinate any focused routing correction before changing or qualifying it.

## Focused hosted qualification resumed — 2026-11-30

Observed exact CI executor failure in [PR #1913 job 141722615366](https://github.com/mcpdev80/baseharbor/actions/runs/46381822937/job/141722615366): the same deleted-ordinary-test assertion fails in 305 CI executor tests, run in 42.7 seconds. The comparable CI-only validation jobs on #1901 completed in about two minutes on Hosted CI. The verified #1910 selection has four CI validation checks and zero native/runtime gates; it is bounded to CI validation and is not a full gate matrix. The planner’s broad grouping remains an identified optimization issue; no existing required checks are removed or bypassed. Integrate current develop into #1910, request independent review, then qualify once on the updated head and merge if required checks and review pass.

## Current candidate and bounded selection — 2026-11-30

PR [#1910](https://github.com/mcpdev80/baseharbor/pull/1910) now has head `ec87a40e3d81628cdf4374f148362faac6aab278`, a normal merge of develop `939dc6a9c3e49a0530309facbd9360aff9e22ea1` into the prior test fix; the complete PR diff remains only `scripts/test_pr_ci_fallback.py`. A static target-base plan selects the four CI validation checks and zero runtime gates, with no unresolved or broad gate fallback. Existing hosted runs show those validations complete in roughly two minutes; their generic grouping still needs later optimization. Independent review is in progress. The PR remains draft and unaccepted until a bounded ready run, required checks and independent review are complete.

## Bounded ready qualification — 2026-11-30

An independent read-only Codex review session `01a22b92-3ef2-7bc1-acb9-bcfbfeb4bc42` assessed PR #1910 head `ec87a40e3d81628cdf4374f148362faac6aab278` against develop `939dc6a9c3e49a0530309facbd9360aff9e22ea1`. It found the changed assertion consistent with the planner contract and found that unknown product and native tests remain fail-loud; it also identified redundant broad CI-suite grouping, which should be optimized separately without bypassing the trusted required checks. The reviewer was asked for an explicit final review verdict. PR #1910 is now ready: [run 46382657070](https://github.com/mcpdev80/baseharbor/actions/runs/46382657070) is in progress on the exact head. Static planning selected four CI validation checks, no runtime gates and no full matrix. No acceptance or merge until required checks and independent review succeed.

## Independent code review — 2026-11-30

Separate Codex session `01a22b92-3ef2-7bc1-acb9-bcfbfeb4bc42` returned **APPROVE** for the complete #1910 diff at head `ec87a40e3d81628cdf4374f148362faac6aab278`, base `939dc6a9c3e49a0530309facbd9360aff9e22ea1`. It confirmed ordinary Go-test deletion remains covered by package validation and the existing sibling gates, while uncatalogued product/native sources remain fail-closed. It found no code-review blocker and separately identified redundant executor/planner suite selection. Its review explicitly does not treat the successful draft job as the pending ready-PR CI result. Run [46382657070](https://github.com/mcpdev80/baseharbor/actions/runs/46382657070) remains the current required Hosted qualification.

## Merged executor regression and remaining scope — 2026-11-30

[PR #1910](https://github.com/mcpdev80/baseharbor/pull/1910) merged as `00093abcedbbf7bb5992256bccfe9732d9ecf83f` after independent APPROVE and successful exact-head [run 46382657070](https://github.com/mcpdev80/baseharbor/actions/runs/46382657070). The four selected CI validation groups and final required check passed; no runtime gate ran. This closes the executor-test regression follow-up, but does not establish that this entire older card is complete. Earlier instructions above demanding the union of all focused gates were superseded by the Owner’s later focused-only policy. Reconcile the remaining acceptance and related card 0428-356 to that policy before deciding overall closure; do not run a full gate matrix.

## Same-PR coverage assessment — 2026-11-30

Independent read-only assessment of #1881/#1884 after #1894: candidate coverage can be admitted in the same PR for changed previously unowned paths, preserving trusted mappings. For a new source, existing validation demands at least one trusted focused gate but cannot by itself establish that all necessary surfaces were declared. The remaining 0428-355 acceptance must address this completeness risk under the Owner’s focused-only policy, without requiring a full gate matrix. See the 0428-310 and 0428-292 cards for candidate-specific observations.

## Focused trusted CI follow-up — 2026-11-30

The user-authorized visible desktop chat `01a22b92-3ef2-7bc1-acb9-bcfbfeb4bc42` takes this previously waiting card as `codex-ci-foundation` to prepare a narrowly scoped trusted CI improvement in an isolated worktree. Current #1901 owner w441 has a separate, explicit `cmd/baha` fixture-isolation write-set; preserve that worker and PR. Current trusted base merges candidate coverage additively but cannot replace existing broad mappings with a newly declared focused candidate gate; the #1884 local CI plan is unresolved and #0428-271 unnecessarily selects broad data-capabilities. Design fixed, reviewable focused executor/selection for the actual changed contracts and prove no unrelated required coverage is silently removed. Any reclassification must be technically justified on all affected paths, not merely suppress gates. Maintain same-PR test/CI additions, fail-closed behavior, and parallel work. No product push, CI run, duplicate dispatch, acceptance or merge is implied by this claim.

## Candidate-dispatch invariant — 2026-11-30

During review of the isolated in-progress CI follow-up, a proposed removal of the existing `MANIFEST in changed` branch would stop newly declared candidate gates from automatically running if none of their declared paths matched. That would weaken the Owner's requirement that new tests and CI changes be exercised in the same PR. The desktop owner has been directed to preserve that fail-closed invariant and add negative coverage; path-only activation must not allow newly introduced candidate gates to evade execution. The worktree is unpushed and no tests or CI have run. This review finding is not acceptance or permission to alter trusted requirements.

The active isolated CI worktree no longer contains the proposed deletion of the candidate-manifest execution rule; the base dispatcher protection is restored. Review must also resolve the bootstrap consequence: adding new gate declarations to the CI foundation PR causes the current rule to select those gates on that very PR, so their exact tests/jobs must exist and run without skip on that head. Do not publish an inevitably failing bootstrap or weaken same-PR gate enforcement. Work remains local and unqualified.

2026-11-30 independent local review: candidate `8a89607b590cdc5010af1d96cdb4521631739e86` remains unpublished. The trusted-base planner reports unresolved ownership for `.github/actions/pr-remote-consent-runtime/action.yml`; a correction is in progress. New manifest gates must still execute on the same PR, including bootstrap. No large CI run has been started for this work.

2026-11-30: [BaseHarbor #1915](https://github.com/mcpdev80/baseharbor/pull/1915) merged as `6f1fa7c89cf179aad2a1e6173ee268130669cd34` from exact head `a6a6ef0869699f2c435f9ac365244862c5f7a8d4`. Hosted PR run [46416613010](https://github.com/mcpdev80/baseharbor/actions/runs/46416613010) passed the selected source format, workflow policy, trusted plan, native gate plan, candidate-added checks, focused Python, five CI validation groups, candidate workflow contract, candidate workflow result, and final PR Selected Checks. Independent exact-head review approved the change. Docker/Podman remote-consent runtime jobs were skipped because no product gate declarations selected them; this merge does not qualify real remote consent runtime behavior. Keep this broader card active: its candidate-specific 0428-292 acceptance and related 0428-356 executor integration remain outstanding.

## Development reset disposition

Core PRs [#1894](https://github.com/mcpdev80/baseharbor/pull/1894), [#1910](https://github.com/mcpdev80/baseharbor/pull/1910), and [#1915](https://github.com/mcpdev80/baseharbor/pull/1915) are integrated into develop. Reconcile their exact qualification and current behavior with this card before recording acceptance.


## Current focused-only disposition — 2026-12-04

The former full union acceptance procedure is superseded by the Owner’s focused-only policy. The 0428-355 product requirement remains: candidate source coverage must be exact and complete for the changed path, with the trusted base plan preserved and no candidate-controlled omission. Use the existing 0428-388 same-PR source-coverage work for the concrete registration path, 0428-367 (accepted) for candidate-only dispatch semantics, and 0428-422 only for its named owner-controlled check bindings. None is a blanket substitute for a path-specific completeness proof. PRs #1894, #1910 and #1915 are merged, but #1894’s final head has no inspectable independent review record; this card is no longer ready for review of the rejected broad-union proposal. It remains planned until the focused-only contract is reconciled against the merged exact implementation and reviewed. No requirement was deleted, no dependency added, and no acceptance is claimed.
