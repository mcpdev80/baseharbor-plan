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
kanban_status: planned
kanban_lane: ready
kanban_summary: "Candidate-only gates introduced by a PR run as real blocking checks on that same PR, in addition to every obligation from the…"
kanban_title: 0428-357 · require candidate-only PR
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261129-candidate-only-pr-gates · CI: require candidate-only PR gates additively #task #release/v0-4-28 #status/planned #view/ready #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
    **Ready to assign** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
**Source:** 
<!-- /generated:links -->

## Goal

Candidate-only gates introduced by a PR run as real blocking checks on that same PR, in addition to every obligation from the trusted base plan. A missing, skipped, failed, duplicate, or unsupported candidate-only gate cannot appear as a passing result.

## Scope

- In scope, in existing Draft PR #1894: update `scripts/pr-candidate-advisory.py` so it derives candidate-only gate IDs from the verified candidate plan compared with the trusted base plan, validates them against the trusted executor registry at `BASEHARBOR_TRUSTED_REGISTRY`, and emits a blocking candidate-only execution contract. Keep all trusted base-plan duties intact; candidate additions are additive.
- Add one dedicated regression file `scripts/test_pr_candidate_advisory.py` covering selection, executor mapping, output contract, and fail-closed behavior.
- Contract with 0428-356: consume its trusted executor registry and `{id, runtime, gate}` executor mapping; candidate plan data is a claim, never command authority. De-duplicate IDs already executed by the trusted base/union matrix while preserving each expected result.
- Owner-owned integration: `.github/workflows/ci.yml` and required-final verification wire and enforce every candidate-only job on the exact PR head. The Owner integrates these workflow/final-check changes in this same PR.
- Dispatch preference: Flash may use a fresh lane from the currently free laptop seat; canonical lane name follows `wNNN-0428-357-<short-title>`. Do not reuse another card's lane identity or write set.
- Out of scope: changes to `scripts/pr-selected-runtime-matrix.py`, `scripts/pr-stage-boundary.py`, executor registry, `.github/**`, arbitrary candidate shell-command execution, product auth/consent, releases or deployments. `required_validation_checks` and their current advisory behavior are not changed by this card.

## Acceptance

- Candidate-only gate IDs are the candidate plan's selected gate set minus the trusted base plan's selected set; the trusted base obligations are always retained and cannot be reduced by candidate input.
- Every candidate-only gate must map through the trusted controller registry to a concrete PR-safe executor and a blocking same-PR job. Unknown IDs, missing executors, invalid runtime/command keys, duplicates, absent jobs, skipped jobs, and failed results fail closed; no advisory-only candidate gate is reported as satisfied.
- The output contract contains each candidate-only expected `{id, runtime, gate}` once, with required status true exactly when candidate-only blocking jobs are present. IDs already executed by the trusted base/union path are not run twice but remain required in final verification.
- Candidate plan fields cannot supply executable shell text or override the trusted registry path. The script fails closed when `BASEHARBOR_TRUSTED_REGISTRY` is missing, invalid, or untrusted.
- Regressions cover: known candidate-only gate becomes required; trusted base gates remain unchanged; duplicate/unknown/unmapped IDs fail; missing/skipped/failed candidate job blocks; base-only plan produces no candidate-only jobs; controller registry is used even if the PR checkout contains a malicious replacement.
- Existing candidate-added validation checks remain outside this card and are not promoted or executed as arbitrary shell commands.
- The same Draft #1894 has Owner-integrated workflow and final-check wiring that actually runs and requires every expected candidate-only job on the exact head. Hosted CI proves a valid candidate-only gate executes and missing, skipped, or failed gate evidence blocks.

## Required checks

- Run only hosted CI for tests. `PR · Focused Python` and `PR · Validation · pr-planner-tests` execute `scripts/test_pr_candidate_advisory.py` on the integrated exact head.
- The Owner's workflow and final-check jobs must prove a candidate-only gate job is required and that missing/skipped/failure states block the final result. Preserve evidence-required runs through terminal status.


- Handoff records exact candidate SHA, test IDs, candidate gate/executor IDs, blocking job names, trigger, and terminal Hosted CI run URLs/outcomes. Missing or skipped evidence blocks acceptance.

## Dependencies and file ownership

- Owned files: `scripts/pr-candidate-advisory.py`, `scripts/test_pr_candidate_advisory.py`.
- Shared interface: `BASEHARBOR_TRUSTED_REGISTRY` and `{id, runtime, gate}` from 0428-356; confirm compatibility without editing its owned files.
- Owner-owned files: `.github/workflows/ci.yml` and trusted final-required-check verifier. Coordinate through the existing PR owner; do not modify them.
- No dependency blocks parallel implementation: code and tests have disjoint write sets from 0428-356; integration/acceptance occurs on the common #1894 head after Owner wiring.

## Handoff

- Current state, branch, PR and evidence links. Newest first.
