---
id: t-20261204-pr1914-planner-fixture
card_number: "0428-427"
card_short_title: "isolate PR 1914 fixture"
type: maintenance
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Keep the existing fail-closed planner regression meaningful when the integrated Core catalog legitimately registers the runtime…
kanban_title: "0428-427 · isolate PR 1914 fixture"
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1960]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: [mcpdev80/baseharbor#1960@cbc73551c21f41a952098171edd72f91ce08ef56]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1960", "https://github.com/mcpdev80/baseharbor/actions/runs/47349595125", "https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145098436338", "https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145099196074", "https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145110328110", "https://github.com/mcpdev80/baseharbor/commit/14bb6b983bec8e9ed8422e1daa4e1e7490eb5c81", "https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145093307297", "https://github.com/mcpdev80/baseharbor-plan/actions/runs/47355097623", "https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869641"]
kanban_scope: [scripts/test_pr_gate_plan.py]
---

- [x] t-20261204-pr1914-planner-fixture · 0428-427 · isolate PR 1914 fixture #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1960](https://github.com/mcpdev80/baseharbor/pull/1960)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1960), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145098436338), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145099196074), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145110328110), [proof 6](https://github.com/mcpdev80/baseharbor/commit/14bb6b983bec8e9ed8422e1daa4e1e7490eb5c81), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145093307297), [proof 8](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47355097623), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869641)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1960](https://github.com/mcpdev80/baseharbor/pull/1960)  
**Source:** 
<!-- /generated:links -->

## Goal

Keep the existing fail-closed planner regression meaningful when the integrated Core catalog legitimately registers the runtime API handler source.

## Scope

- In scope: isolate the unregistered-source negative fixture in `scripts/test_pr_gate_plan.py` so the test exercises a disposable catalog without the legitimate handler mapping.
- Out of scope: product behavior, `scripts/pr-gate-plan.py`, the production coverage catalog, workflow files, check selection, and changes to #1914's eight-path product scope.

## Acceptance

- The existing `test_new_cmd_entrypoint_and_sensitive_runtime_api_stay_fail_closed` still rejects both the synthetic new command source and the unregistered runtime API source with the expected uncataloged-source error.
- The negative case uses a temporary catalog/planner root and does not remove or alter the legitimate handler row in the real integrated catalog.
- No production planner, catalog, workflow, check-selection, or product files change in the care PR.
- The exact care PR head passes the existing Hosted planner test selection and its required aggregate; selected existing Docker Data Capabilities also completes successfully.

## Required checks

- **Test binding:** `scripts/test_pr_gate_plan.py::test_new_cmd_entrypoint_and_sensitive_runtime_api_stay_fail_closed` runs through the existing `pr-planner-tests` selection (`PR · Validation · pr-planner-tests`) when `scripts/test_pr_gate_plan.py` changes. Keep the existing Trusted Plan and Required checks; retain any existing selected Docker Data Capabilities gate. No new check or workflow is introduced.

## Dependencies and scope

- This care card is the only dependency that parks 0428-343 for the observed Hosted fixture failure. Its acceptance does not accept or merge product PR #1914.
- Preserve the existing fail-closed planner contract and the legitimate integrated source mapping; only the negative test fixture is isolated.

## Public status history and evidence

- Core #1914 head `36f82571f31b0dec292f6978f55dcbd2ce342a3f` on Develop `95f57dcf7f18d90bf786bb86de717755f548e85e` ended run `47348150455` in failure solely because `test_new_cmd_entrypoint_and_sensitive_runtime_api_stay_fail_closed` failed in [planner job 145093307297](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145093307297); the dependent [Required aggregate 145103665968](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145103665968) failed too. The actual [Docker Data Capabilities job 145094301321](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145094301321) passed, as did affected Go packages, Public Contracts and documentation checks. The integrated tree contains the legitimate handler catalog row, so the negative test must use an isolated unregistered fixture.
- Core #1960 contains only the fixture correction at exact head `cbc73551c21f41a952098171edd72f91ce08ef56` on `95f57dcf7f18d90bf786bb86de717755f548e85e`. The existing planner regression [145098436338](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145098436338), actual Docker Data Capabilities gate [145099196074](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145099196074), and Required aggregate [145110328110](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145110328110) (App 15368) succeeded. The protected merge [14bb6b983bec8e9ed8422e1daa4e1e7490eb5c81](https://github.com/mcpdev80/baseharbor/commit/14bb6b983bec8e9ed8422e1daa4e1e7490eb5c81) preserves the tested integration tree and both exact parents.

## Acceptance evidence — 2026-12-04

- Independent review confirmed the exact fixture retains both unregistered-source negative cases and leaves the trusted catalog and production planner intact. The published Review on `d4fee4d2f69a84efad3ce629cf151e6fd6b8f83e` passed [Validate planning](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47355097623). The merge witness binds the reviewed head to the protected Develop integration.
- #1914's follow-up [planner job 145111869641](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869641) also passed with the real handler registration in its integrated catalog. The remaining product checks are tracked in [0428-343](t-20261128-hunt48-unify-runtime-error-envelope.md).
