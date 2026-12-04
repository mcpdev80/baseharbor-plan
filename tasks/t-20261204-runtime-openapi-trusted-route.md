---
id: t-20261204-runtime-openapi-trusted-route
card_number: "0428-426"
card_short_title: "route Runtime API OpenAPI"
type: bug
areas: [ci, testing]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: The trusted PR planner can classify a change to the canonical Runtime API OpenAPI file and run the existing Public Contracts…
kanban_title: 0428-426 · route Runtime API OpenAPI
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1956]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
active_pr: 1956
head_sha: da20ab55cf0a51beb99f66c8fb284ee26c270d0a
merge_heads: ["mcpdev80/baseharbor#1956@da20ab55cf0a51beb99f66c8fb284ee26c270d0a"]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1914", "https://github.com/mcpdev80/baseharbor/pull/1956", "https://github.com/mcpdev80/baseharbor/commit/0fc22adcc57444bee8c24cdf67cfcac5f0400ab2", "https://github.com/mcpdev80/baseharbor/actions/runs/47303800106/job/144941811126", "https://github.com/mcpdev80/baseharbor/actions/runs/47303800106/job/144942498496", "https://github.com/mcpdev80/baseharbor/actions/runs/47303800106/job/144952315593"]
kanban_scope: [scripts/pr-gate-plan.py, scripts/test_pr_gate_plan.py]
---

- [x] t-20261204-runtime-openapi-trusted-route · CI: verify the Runtime API OpenAPI contract #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1956](https://github.com/mcpdev80/baseharbor/pull/1956)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1914), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1956), [proof 3](https://github.com/mcpdev80/baseharbor/commit/0fc22adcc57444bee8c24cdf67cfcac5f0400ab2), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47303800106/job/144941811126), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47303800106/job/144942498496), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47303800106/job/144952315593)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1956](https://github.com/mcpdev80/baseharbor/pull/1956)  
**Source:** 
<!-- /generated:links -->

## Goal

The trusted PR planner can classify a change to the canonical Runtime API OpenAPI file and run the existing Public Contracts checks. On `67b33edca4d39848231b30fe68dcf632d52f5367`, that path is reported as unknown impact for the existing runtime-resource error correction in [0428-343](t-20261128-hunt48-unify-runtime-error-envelope.md).

## Scope

- Classify only `spec/runtime-api/v1/openapi.yaml` in `scripts/pr-gate-plan.py`. Use the existing `integration/static/public-contracts` gate and its existing source-contract validation.
- Add focused cases to `scripts/test_pr_gate_plan.py`. Preserve every other trusted route, unknown-impact decision, and required check. The OpenAPI document, handler, catalog, workflows and gate definitions stay in their existing scopes.

## Acceptance

- The exact OpenAPI path resolves with the existing Public Contracts and source-contract checks. An unrelated neighboring specification remains unresolved, and the change does not add a runtime gate.
- Independent review and exact-head Hosted planner and required checks pass for the route patch. An exact-tree planner replay of #1914 against this policy confirms that Public Contracts is selected.

## Required checks

- Test binding is normal discovery in the existing Python planner test suite. Record both test names, the exact route PR head and Hosted results.
- Use the existing `PR · Validation · pr-planner-tests` and `PR Selected Checks`. The downstream Public Contracts run and actual error-envelope behavior belong to the acceptance of 0428-343.

## Dependencies and scope

- This is a technical prerequisite for 0428-343. Coordinate its two shared planner files with other active planner fixes.

## Public status history and evidence

- The affected Core product PR is [#1914](https://github.com/mcpdev80/baseharbor/pull/1914). Its runtime-resource contract and implementation remain in that PR.

## Live status — 2026-12-04

PR [#1956](https://github.com/mcpdev80/baseharbor/pull/1956) merged to Develop at `0fc22adcc57444bee8c24cdf67cfcac5f0400ab2` after independent review and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47303800106/job/144952315593) passed on exact head `da20ab55cf0a51beb99f66c8fb284ee26c270d0a`. The real Docker Data Capabilities gate and the Hosted planner suite passed. The planner cases `test_exact_runtime_openapi_contract_selects_existing_public_contract_gate` and `test_neighboring_spec_path_remains_unresolved` bind the route and adjacent-path behavior.

An independent exact-tree replay for [#1914](https://github.com/mcpdev80/baseharbor/pull/1914) selected Public Contracts and included the runtime error contract test in `./contracts/...`. Its separate full runtime-impact check still reports missing coverage for the two runtime-resource documentation paths and the OpenAPI file when the product's runtime gate is also selected. That remaining mixed-scope qualification belongs to 0428-343.

The [published review validation](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47308230413) passed. The live merge witness confirms the exact reviewed #1956 head and ordered merge on Develop. This accepts the OpenAPI classification and its focused tests under 0428-426.
