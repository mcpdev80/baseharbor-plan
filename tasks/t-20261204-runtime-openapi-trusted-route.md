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
kanban_status: active
kanban_lane: active
kanban_summary: The trusted PR planner can classify a change to the canonical Runtime API OpenAPI file and run the existing Public Contracts…
kanban_title: 0428-426 · route Runtime API OpenAPI
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1956]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
active_pr: 1956
head_sha: da20ab55cf0a51beb99f66c8fb284ee26c270d0a
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1914", "https://github.com/mcpdev80/baseharbor/blob/67b33edca4d39848231b30fe68dcf632d52f5367/scripts/pr-gate-plan.py", "https://github.com/mcpdev80/baseharbor/blob/67b33edca4d39848231b30fe68dcf632d52f5367/scripts/pre-release-integration.py", "https://github.com/mcpdev80/baseharbor/pull/1956", "https://github.com/mcpdev80/baseharbor/actions/runs/47303800106"]
kanban_scope: [scripts/pr-gate-plan.py, scripts/test_pr_gate_plan.py]
---

- [ ] t-20261204-runtime-openapi-trusted-route · CI: verify the Runtime API OpenAPI contract #task #release/v0-4-28 #status/active #view/active #area/ci #area/testing #kind/bug
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor#1956](https://github.com/mcpdev80/baseharbor/pull/1956)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1914), [proof 2](https://github.com/mcpdev80/baseharbor/blob/67b33edca4d39848231b30fe68dcf632d52f5367/scripts/pr-gate-plan.py), [proof 3](https://github.com/mcpdev80/baseharbor/blob/67b33edca4d39848231b30fe68dcf632d52f5367/scripts/pre-release-integration.py), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1956), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47303800106)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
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

PR [#1956](https://github.com/mcpdev80/baseharbor/pull/1956) is the original implementation prerequisite for this route, open at exact head `da20ab55cf0a51beb99f66c8fb284ee26c270d0a` against Develop `e81f3da0f837efb440092f58750ca08a386765b6`. Hosted run [47303800106](https://github.com/mcpdev80/baseharbor/actions/runs/47303800106) is still in progress (the selected Docker data-capabilities job is running). This card is active for that live work; no downstream #1914 qualification or acceptance is claimed.
