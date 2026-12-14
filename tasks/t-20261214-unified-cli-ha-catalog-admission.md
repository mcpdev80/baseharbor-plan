---
id: t-20261214-unified-cli-ha-catalog-admission
card_number: "0428-443"
card_short_title: Bind CLI to the HA catalog
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: [t-20261129-trusted-plan-additive-coverage, t-20261214-unified-cli-trusted-admission]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2031]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2031@52ed970e4c5d232bbf5aaf01802d4802769166dc"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49359777402/job/151903539042", "https://github.com/mcpdev80/baseharbor/actions/runs/49359777402/job/151904734684", "https://github.com/mcpdev80/baseharbor/commit/bc0ff852e636a3b4fbdc0f6785c640fd7b9cb01d"]
kanban_title: 0428-443 · Bind CLI to the HA catalog
---

- [x] t-20261214-unified-cli-ha-catalog-admission · Bind CLI admission to the trusted HA catalog #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2031](https://github.com/mcpdev80/baseharbor/pull/2031)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49359777402/job/151903539042), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49359777402/job/151904734684), [proof 3](https://github.com/mcpdev80/baseharbor/commit/bc0ff852e636a3b4fbdc0f6785c640fd7b9cb01d)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261129-trusted-plan-additive-coverage](t-20261129-trusted-plan-additive-coverage.md), [t-20261214-unified-cli-trusted-admission](t-20261214-unified-cli-trusted-admission.md)  
**Required by:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md), [t-20261214-unified-cli-access-test-admission](t-20261214-unified-cli-access-test-admission.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2031](https://github.com/mcpdev80/baseharbor/pull/2031)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Bind the exact unified CLI delta on the catalog introduced by the accepted HA recovery fixture. Keep the prior reviewed digest, protected native-minima admission, and the complete-delta match. A missing admission or a different delta must fail closed.

## Required checks and acceptance

- **Test binding** — Existing planner suite. `ExactUnifiedCLIPatchTests.test_requires_protected_admission_and_complete_git_delta` runs in `PR · Validation · pr-planner-tests` on the ready CI correction.
- [BaseHarbor #2031](https://github.com/mcpdev80/baseharbor/pull/2031) passed the [planner suite](https://github.com/mcpdev80/baseharbor/actions/runs/49359777402/job/151903539042) and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49359777402/job/151904734684) at head `52ed970e4c5d232bbf5aaf01802d4802769166dc`. The [Develop merge](https://github.com/mcpdev80/baseharbor/commit/bc0ff852e636a3b4fbdc0f6785c640fd7b9cb01d) matches the tested integration tree `6392fd2fe1ca570df5fe0ee99723c5b18fea75d7`.
- The unified CLI product PR retains its required native and cross-repository qualification under card 0428-069.
