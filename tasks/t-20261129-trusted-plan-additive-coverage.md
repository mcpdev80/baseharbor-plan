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
kanban_summary: Allow a product PR to register coverage for the exact source paths it changes. The Trusted Plan must require every focused gate…
kanban_title: 0428-355 · validate additive source
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894, mcpdev80/baseharbor#1910, mcpdev80/baseharbor#1915]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
kanban_followup_needed: "Assignment awaits a reviewed exact changed-source witness for merged #1894, with independently justified focused gate IDs and a disposition of finding 1. The published evidence does not establish that candidate declarations cannot omit required coverage."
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

Allow a product PR to register coverage for the exact source paths it changes. The Trusted Plan must require every focused gate established by trusted evidence for those paths and preserve all obligations selected by the trusted base.

## Scope

- Review the merged source-coverage implementation in [BaseHarbor PR #1894](https://github.com/mcpdev80/baseharbor/pull/1894) against the [independent review finding on gate selection](../evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md).
- Assess new or previously unowned `cmd/` and `internal/` source paths and mixed changes that also touch trusted-owned paths. Cover exact same-PR ownership and the completeness of focused Area and Native gate selection through the blocking executor and final result. Derive the affected gate set by path and keep release-only checks on their existing routes. The Owner superseded the historical global union proposal on 2026-12-04.
- [0428-388](t-20261201-trusted-candidate-source-coverage.md) supplies same-PR source registration. [0428-367](t-20261201-trusted-base-candidate-gate-routing.md) supplies trusted-base and candidate-only dispatch separation. [0428-422](t-20261202-r28-ci-pr-integration-binding.md) supplies Owner-controlled native bindings for its named PRs. Source completeness for 0428-355 requires its own path-specific proof.

## Acceptance

- Identify each exact changed source path from the verified diff. For each path, record the trusted basis for the expected focused gate IDs, the exact tests and fixtures that cover the affected behavior, and the blocking jobs that execute them. The expectation must come from the verified base or independently reviewed trusted evidence bound to the exact candidate and paths. Candidate-declared `surfaces` and native associations are inputs to validate.
- Same-PR source entries must use exact, unique, schema-valid changed paths. Candidate input may add coverage while preserving every trusted-base mapping, selected gate, native obligation and blocking route. Fail closed when required path ownership, focused coverage or its blocking executor cannot be established, including missing, invalid, duplicate, unrelated or unresolved mappings. Preserve existing behavior for fully classified changes without candidate additions.
- The regression must use the same changed path and trusted expected gate set in both cases. Complete coverage must select the expected focused IDs and carry them through the planner, applicable matrix and required final check. Omitting or narrowing candidate-declared coverage must either leave every expected gate required through trusted selection or block the PR as unresolved. Include an applicable Native gate in this assertion and preserve trusted-base obligations in a mixed change. The final check must fail if an expected blocking result is missing, skipped or unsuccessful.
- Hosted evidence must identify the exact candidate and trusted base SHAs, changed paths, expected and actual focused gate IDs, exact regression test IDs, selected check or gate, selecting path or event, and terminal result. Show the positive and negative assertions executed without skips. Require actual Docker and rootless Podman/Quadlet gate execution when the reviewed path affects both. Independent exact-head review must link this evidence to the criterion before acceptance.

## Required checks

- **Test binding** — Contract via the existing required planner suite. Bind the regression in `scripts/test_pr_ci_fallback.py` to `PR · Validation · pr-planner-tests` and verify that the changed planner or test paths select that check on the applicable ready PR event.
- Verify `PR · Trusted Plan`, the applicable Native plan and the required `PR Selected Checks` using the exact expected gate IDs and blocking job results. Use the existing focused jobs selected by the paths.

## Public status history and evidence

[BaseHarbor PR #1894](https://github.com/mcpdev80/baseharbor/pull/1894) merged from `93c7d15625639fbdc7e52d056b4efb4cbad2368c` into `develop` at `5d7386ffed4531afe264a4195271cd19f9c5cb73`. The [independent review](../evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md) covered earlier head `1662f4a3e70d236dba1994f054bae90d2c571844`. It recorded missing Native coverage despite a successful aggregate in [run 46282620242](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242). In the merged implementation, `additive_candidate_coverage` validates the merged catalog and requires at least one focused gate for a newly added source. This leaves the path-specific minimum unproven.

**Assignment blocker.** The card remains Planned. The merged head has no inspectable independent review resolving finding 1. Before assigning a product follow-up, establish the exact source path or fixture and independently justified focused gate IDs that will demonstrate completeness, then review that witness against the merged planner and confirm the remaining product scope. The historical green run and the related cards cover other assertions.

[PR #1910](https://github.com/mcpdev80/baseharbor/pull/1910) merged as `00093abcedbbf7bb5992256bccfe9732d9ecf83f` after the [executor regression qualification](https://github.com/mcpdev80/baseharbor/actions/runs/46382657070). [PR #1915](https://github.com/mcpdev80/baseharbor/pull/1915) merged as `6f1fa7c89cf179aad2a1e6173ee268130669cd34` after [focused CI qualification](https://github.com/mcpdev80/baseharbor/actions/runs/46416613010). The earlier candidate, review and follow-up history remains available in the [prior published card](https://github.com/mcpdev80/baseharbor-plan/blob/4ca85a96e89d26cccfea0b1e0604f8f7d72cd674/tasks/t-20261129-trusted-plan-additive-coverage.md).
