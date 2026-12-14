---
id: t-20261214-unified-cli-trusted-admission
card_number: "0428-440"
card_short_title: Qualify unified CLI changes
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: [t-20261214-pre-admission-catalog-test-fixtures]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2027]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2027@adeab8be90289a4c9c6b0fc86cefbbe30734a42f"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49325076726/job/151780446661", "https://github.com/mcpdev80/baseharbor/commit/d6791cebb85cc4319e60b5f51afb12c29a0f3ce5"]
kanban_title: 0428-440 · Qualify unified CLI changes
---

- [x] t-20261214-unified-cli-trusted-admission · Qualify the exact unified CLI change #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2027](https://github.com/mcpdev80/baseharbor/pull/2027)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49325076726/job/151780446661), [proof 2](https://github.com/mcpdev80/baseharbor/commit/d6791cebb85cc4319e60b5f51afb12c29a0f3ce5)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-pre-admission-catalog-test-fixtures](t-20261214-pre-admission-catalog-test-fixtures.md)  
**Required by:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md), [t-20261214-unified-cli-ha-catalog-admission](t-20261214-unified-cli-ha-catalog-admission.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2027](https://github.com/mcpdev80/baseharbor/pull/2027)  
**Source:** 
<!-- /generated:links -->

## Goal

Enable the Trusted Plan to select the required checks for the exact [unified CLI change](t-20261114-r28-cli2-cli-integration.md), including the typed environment retirement operation and its generated references.

## Scope and acceptance

- Limit the planner change to the complete, verified product delta on Develop. Keep protected exact PR, base and head admission for new native source minima.
- Keep the MCP inventory check in release qualification and require both Core-less lifecycle runtime bindings in the product PR. Keep the existing Go, registration and documentation checks. A different delta or missing protected admission must fail closed.
- Keep the product change and its source coverage on 0428-069. Its Demo compatibility, native execution and product acceptance remain part of that card.

## Required checks

- **Test binding** — Existing required planner suite. `ExactUnifiedCLIPatchTests.test_requires_protected_admission_and_complete_git_delta` executes in `PR · Validation · pr-planner-tests` on the ready CI correction.
- `CheckRoutingTests.test_selected_gates_have_pr_executors_or_an_explicit_release_route` runs in `PR · Validation · ci-executor-tests`. It verifies that the merge check rejects a missing required PR result and that release-only gates stay recorded for qualification.
- Record a successful required `PR Selected Checks` result for the CI correction and the merge of the same tested tree.

## Integration evidence

[BaseHarbor #2027](https://github.com/mcpdev80/baseharbor/pull/2027) passed the [planner tests](https://github.com/mcpdev80/baseharbor/actions/runs/49325076726/job/151778870238), [CI executor tests](https://github.com/mcpdev80/baseharbor/actions/runs/49325076726/job/151778870454), and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49325076726/job/151780446661) at head `adeab8be90289a4c9c6b0fc86cefbbe30734a42f`. The [Develop merge](https://github.com/mcpdev80/baseharbor/commit/d6791cebb85cc4319e60b5f51afb12c29a0f3ce5) has the tested integration tree.
