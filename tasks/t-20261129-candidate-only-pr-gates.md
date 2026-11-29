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

- In scope, in existing Draft PR #1894: update `scripts/pr-candidate-advisory.py` so it derives candidate-only gate IDs from the verified candidate plan compared with the trusted base plan and emits a separate additive candidate-gate execution contract. For gate IDs absent from the base registry, obtain the concrete job binding from that ID's candidate `release-requirements.json` entry (`jobs`); derive/validate runtime from the gate classification. Do not reject a new ID merely because it has no base-registry entry, but fail closed if its candidate entry has no concrete job binding. Never accept or execute a candidate-supplied shell command. Keep all trusted base-plan duties intact; candidate additions are additive.
- Add one dedicated regression file `scripts/test_pr_candidate_advisory.py` covering selection, executor mapping, output contract, and fail-closed behavior.
- Contract with 0428-356: keep its trusted base/union result set intact and de-duplicate candidate IDs already executed there. For a genuinely new candidate-only gate absent from the trusted registry, the candidate-side contract supplies only `{id, runtime, jobs}` derived from that ID's candidate requirements row (job IDs, not commands); those jobs must be concrete same-PR workflow jobs that the Owner integrates and independently verifies.
- Owner-owned integration: `.github/workflows/ci.yml` and required-final verification wire and enforce every candidate-only job on the exact PR head. The Owner integrates these workflow/final-check changes in this same PR.
- Dispatch preference: Flash may use a fresh lane from the currently free laptop seat; canonical lane name follows `wNNN-0428-357-<short-title>`. Do not reuse another card's lane identity or write set.
- Out of scope: changes to `scripts/pr-selected-runtime-matrix.py`, `scripts/pr-stage-boundary.py`, executor registry, `.github/**`, arbitrary candidate shell-command execution, product auth/consent, releases or deployments. `required_validation_checks` and their current advisory behavior are not changed by this card.

## Acceptance

- Candidate-only gate IDs are the candidate plan's selected gate set minus the trusted base plan's selected set; all trusted base-plan obligations, including the base-plan unknown-source floor, are always retained and cannot be reduced by candidate input.
- A gate first introduced by the PR is not rejected merely because the trusted base registry has no entry. Its exact candidate requirements row must bind the ID to a nonempty list of concrete workflow job IDs; runtime is derived from a supported gate classification. Unknown IDs without that binding, malformed/duplicate entries, and unsupported runtimes fail closed.
- Emit `candidate_gate_include` as an array of `{id, runtime, jobs}` for candidate-only gates and `candidate_gate_required` as a boolean true exactly when that array is nonempty. Candidate job IDs are identifiers only, never commands; no candidate-supplied shell text is executed by this script.
- Owner-integrated workflow/final verification binds each emitted candidate gate ID to its concrete PR-safe job execution on the exact head. Missing, skipped, duplicate, or failed job results block final acceptance. IDs already executed by the trusted base/union path are de-duplicated in execution but remain in the exact required final set.
- Regressions cover: known candidate-only gate becomes required; a newly introduced gate absent from the base registry is included when it has a concrete job binding; the same gate without a job binding fails; trusted base gates remain unchanged; duplicate/malformed entries fail; missing/skipped/failed candidate job blocks; base-only plan produces no candidate-only jobs; candidate data cannot inject an executable shell command.
- Existing candidate-added validation checks remain outside this card and retain their current behavior; this task changes selected candidate-only gate execution only.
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
