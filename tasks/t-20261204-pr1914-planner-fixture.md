---
id: t-20261204-pr1914-planner-fixture
card_number: "0428-427"
card_short_title: "isolate PR 1914 fixture"
type: maintenance
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: active
kanban_lane: active
kanban_summary: Keep the existing fail-closed planner regression meaningful when the integrated Core catalog legitimately registers the runtime…
kanban_title: "0428-427 · isolate PR 1914 fixture"
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1960]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
active_pr: 1960
head_sha: cbc73551c21f41a952098171edd72f91ce08ef56
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1960", "https://github.com/mcpdev80/baseharbor/actions/runs/47349595125", "https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145093307297"]
kanban_scope: [scripts/test_pr_gate_plan.py]
---

- [ ] t-20261204-pr1914-planner-fixture · 0428-427 · isolate PR 1914 fixture #task #release/v0-4-28 #status/active #view/active #area/ci #kind/maintenance
    <!-- generated:card -->
    **PR:** [baseharbor#1960](https://github.com/mcpdev80/baseharbor/pull/1960)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1960), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145093307297)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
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
- Core #1960 contains only the fixture correction at exact head `cbc73551c21f41a952098171edd72f91ce08ef56` on `95f57dcf7f18d90bf786bb86de717755f548e85e`. In run `47349595125`, Trusted Plan and [planner tests 145098436338](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145098436338), CI Policy, Executor, Receipt, Candidate and Demo Pin checks passed; the existing [Docker Data Capabilities job 145099196074](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125/job/145099196074) remains in progress. No acceptance is recorded before the full selected run and required aggregate finish.
