---
id: t-20261129-candidate-only-pr-gates
card_number: "0428-357"
card_short_title: "require candidate-only PR"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Candidate-only gates introduced by a PR run as real blocking checks on that same PR, in addition to every obligation from the…"
kanban_title: 0428-357 · require candidate-only PR
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894, mcpdev80/baseharbor#1962]
merge_heads: ["mcpdev80/baseharbor#1894@93c7d15625639fbdc7e52d056b4efb4cbad2368c", "mcpdev80/baseharbor#1962@d49c5d0196a77171ae711be6db2065a1857f8cde"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/1894-merge-review-reconcile.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46307028736"]
---

- [x] t-20261129-candidate-only-pr-gates · CI: require candidate-only PR gates additively #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894), [baseharbor#1962](https://github.com/mcpdev80/baseharbor/pull/1962)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/1894-merge-review-reconcile.md), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46307028736)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894), [baseharbor#1962](https://github.com/mcpdev80/baseharbor/pull/1962)  
**Source:** 
<!-- /generated:links -->

## Goal

Candidate-only gates introduced by a PR run as real blocking checks on that same PR, in addition to every obligation from the trusted base plan. A missing, skipped, failed, duplicate, or unsupported candidate-only gate cannot appear as a passing result.

## Scope

- In scope, in existing Draft PR #1894: update `scripts/pr-candidate-advisory.py` and add `scripts/pr-candidate-gate-checks.json`, a candidate-side manifest of additive, typed check declarations. The trusted dispatcher compares candidate declarations with the target-base manifest and candidate plan. A gate first introduced in the PR has no base-registry entry by definition; do not reject it for that reason. Require nonempty, bounded check declarations (Go test targets, Python unittest targets, or concrete workflow-job IDs) for each selected candidate-only gate. Never accept or execute candidate-supplied shell commands. Keep every trusted base-plan duty intact; candidate additions are additive. The card-owned helper `scripts/pr-candidate-gate-dispatch.py` implements the typed declaration validation and bounded argument construction required by this acceptance contract. `scripts/pr-required-final.py` and `.github/**` remain Owner-owned and outside this card.
- Add one dedicated regression file `scripts/test_pr_candidate_advisory.py` covering selection, executor mapping, output contract, and fail-closed behavior.
- Contract with 0428-356: keep its trusted base/union result set intact and de-duplicate candidate IDs already executed there. A genuinely new candidate-only gate absent from the trusted registry is bootstrapped by its candidate manifest entry with `{id, runtime, checks}`; each check is a bounded typed Go/Python test target or a concrete workflow-job ID, never a command string. The Owner integrates and independently verifies the same-PR jobs.
- Owner-owned integration: `.github/workflows/ci.yml` and required-final verification wire and enforce every candidate-only job on the exact PR head. The Owner integrates these workflow/final-check changes in this same PR.
- Dispatch preference: Coordinator may use a fresh lane from the currently free laptop seat; canonical lane name follows `wNNN-0428-357-<short-title>`. Do not reuse another card's lane identity or write set.
- Out of scope: changes to `scripts/pr-selected-runtime-matrix.py`, `scripts/pr-stage-boundary.py`, executor registry, `.github/**`, arbitrary candidate shell-command execution, product auth/consent, releases or deployments. `required_validation_checks` and their current advisory behavior are not changed by this card.

## Acceptance

- Candidate-only gate IDs are the candidate plan's selected gate set minus the trusted base plan's selected set; all trusted base-plan obligations, including the base-plan unknown-source floor, are always retained and cannot be reduced by candidate input.
- A gate first introduced by the PR is not rejected merely because the trusted base registry has no entry. It needs a nonempty, bounded manifest entry with an allowed runtime and at least one executable test target or concrete workflow-job ID. Unknown IDs without that contract, malformed/duplicate entries, missing tests, and unsupported runtimes fail closed.
- Manifest check kinds are limited to `go_test`, `python_unittest`, and `workflow_job`. The dispatcher builds fixed argument vectors, validates package/module paths and exact test IDs, confirms each declared test exists and actually ran, and rejects empty or unmatched test selections. It never evaluates candidate shell text.
- Emit `candidate_gate_include` for the selected candidate-only `{id, runtime, checks}` entries and `candidate_gate_required=true` exactly when the list is nonempty. Run typed Go/Python checks in an isolated hosted PR job with no secrets and read-only permissions. Owner-integrated workflow/final verification must observe concrete results for workflow-job entries on the exact head; missing, skipped, duplicate, or failed results block.
- Candidate manifests may add declarations but cannot remove or change target-base entries. A missing target-base manifest is treated as empty only for the one-time bootstrap that introduces this file; malformed or unexpectedly absent later inputs fail closed. IDs already executed by the trusted base/union path are de-duplicated in execution but remain in the exact required final set.
- Regressions cover: a newly introduced gate absent from the base registry is executed from typed declarations; missing/invalid target and nonexistent or unmatched test ID fail; trusted base gates remain unchanged; candidate cannot remove or edit a base declaration; missing/skipped/failed workflow job blocks; base-only plan produces no candidate-only jobs; candidate data cannot inject shell commands.
- Existing candidate-added validation checks remain outside this card and retain their current behavior; this task changes selected candidate-only gate execution only.
- The same Draft #1894 has Owner-integrated workflow and final-check wiring that actually runs and requires every expected candidate-only job on the exact head. Hosted CI proves a valid candidate-only gate executes and missing, skipped, or failed gate evidence blocks.

## Required checks

- Run only hosted CI for tests. `PR · Focused Python` and `PR · Validation · pr-planner-tests` execute `scripts/test_pr_candidate_advisory.py` on the integrated exact head.
- The Owner's workflow and final-check jobs must prove a candidate-only gate job is required and that missing/skipped/failure states block the final result. Preserve evidence-required runs through terminal status.


- Handoff records exact candidate SHA, test IDs, candidate gate/executor IDs, blocking job names, trigger, and terminal Hosted CI run URLs/outcomes. Missing or skipped evidence blocks acceptance.

## Dependencies and file ownership

- Owned files: `scripts/pr-candidate-advisory.py`, `scripts/pr-candidate-gate-checks.json`, `scripts/pr-candidate-gate-dispatch.py` (typed candidate-only gate dispatcher), and `scripts/test_pr_candidate_advisory.py`.
- Shared interface: `BASEHARBOR_TRUSTED_REGISTRY` and `{id, runtime, gate}` from 0428-356; confirm compatibility without editing its owned files.
- Owner-owned files: `.github/workflows/ci.yml` and trusted final-required-check verifier. Coordinate through the existing PR owner; do not modify them.
- No dependency blocks parallel implementation: code and tests have disjoint write sets from 0428-356; integration/acceptance occurs on the common #1894 head after Owner wiring.

## Handoff

- Current state, branch, PR and evidence links. Newest first.



## Earlier Review-lane check — 2026-12-04

The same merged #1894 head `93c7d15625639fbdc7e52d056b4efb4cbad2368c` passed run [46307028736](https://github.com/mcpdev80/baseharbor/actions/runs/46307028736), including `PR · Candidate-added checks`, `PR · Candidate workflow results`, `Candidate gate · candidate_same_pr_gate_contract`, and `PR Selected Checks`. 0428-367 is independently accepted for trusted-base/candidate-only separation. GitHub reported no #1894 reviews. At that checkpoint, this card remained in Review pending independent review of its exact merged implementation and Maintainer disposition. Preserve the additive candidate-only requirement and focused check selection.

## Earlier Develop follow-up — 2026-12-04

Read-only review is bound to Core Develop `67b33edca4d39848231b30fe68dcf632d52f5367` and published Plan main `2e572721e1223dd1ffd25f63477eceba835a3ea0`. The exact #1894 positive Hosted evidence remains valid. The existing finalizer is fail-closed in code: it requires one completed candidate job on the expected head, successful conclusion and exactly one successful `Run candidate gate` step; missing jobs remain pending through the polling limit and then fail, while skipped, failed, duplicate or wrong-head results fail. `PR Selected Checks` requires both the candidate evaluation and its workflow-result job when a workflow job is declared.

- #1924 merged as `df7b974c0a3c4dc67d7595465f27bc710509acb8`; exact run [46620765200](https://github.com/mcpdev80/baseharbor/actions/runs/46620765200) passed, including the same-PR candidate gate job. The official regression `test_candidate_workflow_finalizer_is_fail_closed_for_exact_head` is structural: it checks source fragments for expected-head wiring, selectors, poll limit, failure exit and empty-list skip handling. It does not feed synthetic missing, skipped, failed, duplicate or wrong-head job results through the finalizer.
- #1952 exact run [47276996814](https://github.com/mcpdev80/baseharbor/actions/runs/47276996814) and #1953 exact run [47296553842](https://github.com/mcpdev80/baseharbor/actions/runs/47296553842) passed, but both skipped all candidate workflow jobs because those changes declared none. They add no negative outcome regression.
- #1894's final merge remains `5d7386ffed4531afe264a4195271cd19f9c5cb73` from exact tested head `93c7d15625639fbdc7e52d056b4efb4cbad2368c`; GitHub has no review record. The older BLOCK review was for a different head and is not transferred here.

The card remained in Review at this checkpoint. The remaining proof was a fixture-driven regression through the existing candidate-job result classifier for exact success, absent through timeout, skipped, failed, duplicate, wrong-head and missing/non-success step cases. Only the exact successful result may pass. Keep the existing workflow route and required `PR Selected Checks`.

## Current disposition — 2026-12-04

Return to Planned pending the result-classifier fixtures. #1940 run [47323251142](https://github.com/mcpdev80/baseharbor/actions/runs/47323251142) passed at its exact head; candidate gate job [145008148916](https://github.com/mcpdev80/baseharbor/actions/runs/47323251142/job/145008148916) executed 22 tests from `scripts/test_pr_candidate_advisory.py`. `test_candidate_workflow_finalizer_is_fail_closed_for_exact_head` checks workflow text structurally. `test_candidate_workflow_finalizer_retries_one_transient_fetch` exercises one 502 retry, persistent 502, 503, and malformed response, but each valid response contains only an exact-success job result. There are still no result fixtures for missing, skipped, failed, duplicate, wrong-head, or missing/non-success step outcomes. #1960 changed only `scripts/test_pr_gate_plan.py`; its [run 47349595125](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125) fixes planner test isolation and supplies no candidate-result classifier cases. Keep the existing workflow/final-check route; add the specific missing outcome fixtures before acceptance.

## PO disposition — 2026-11-30

Owner integration and exact-head Hosted checks are complete: PR #1894 merged from head `93c7d15625639fbdc7e52d056b4efb4cbad2368c` as `5d7386ffed4531afe264a4195271cd19f9c5cb73`; `PR Selected Checks`, candidate-only checks, focused Python, planner tests, and candidate workflow results were successful on that head. The older written independent review is blocked/request-changes on head `1662f4a3e70d236dba1994f054bae90d2c571844`; I found no inspectable final-head review record, and the live PR API reports no reviews. Do not accept from merge/green CI alone. Await Maintainer disposition after an independent exact-final-candidate review record is available.
