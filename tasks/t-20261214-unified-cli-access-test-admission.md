---
id: t-20261214-unified-cli-access-test-admission
card_number: "0428-444"
card_short_title: Bind access regression patch
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: [t-20261214-unified-cli-ha-catalog-admission]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2032]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2032@1dd1416cc47ebe96a8df3b289d8fd63a890c31e6"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49367353229/job/151930728607", "https://github.com/mcpdev80/baseharbor/actions/runs/49367353229/job/151932148450", "https://github.com/mcpdev80/baseharbor/commit/8725d4e590fe30166798a9e22f048e837c22cc2d", "https://github.com/mcpdev80/baseharbor/actions/runs/49366073679/job/151926285478"]
kanban_title: 0428-444 · Bind access regression patch
---

- [x] t-20261214-unified-cli-access-test-admission · Bind the access regression patch #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2032](https://github.com/mcpdev80/baseharbor/pull/2032)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49367353229/job/151930728607), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49367353229/job/151932148450), [proof 3](https://github.com/mcpdev80/baseharbor/commit/8725d4e590fe30166798a9e22f048e837c22cc2d), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49366073679/job/151926285478)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-unified-cli-ha-catalog-admission](t-20261214-unified-cli-ha-catalog-admission.md)  
**Required by:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2032](https://github.com/mcpdev80/baseharbor/pull/2032)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Bind the exact unified CLI delta after its policy regression was updated for the canonical `access grant` routes. Keep the protected candidate admission and the existing runtime and release checks. The change only adds the complete verified patch fingerprint.

## Required checks and acceptance

- **Test binding** — Existing planner suite. `ExactUnifiedCLIPatchTests.test_requires_protected_admission_and_complete_git_delta` runs in `PR · Validation · pr-planner-tests` on the ready CI correction.
- Require `PR Selected Checks` and verify the Develop merge has the tested integration tree. The unified CLI product PR retains its required native and cross-repository qualification under card 0428-069.

[Core #2032](https://github.com/mcpdev80/baseharbor/pull/2032) passed the [planner tests](https://github.com/mcpdev80/baseharbor/actions/runs/49367353229/job/151930728607) and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49367353229/job/151932148450) at `1dd1416cc47ebe96a8df3b289d8fd63a890c31e6`. The [Develop merge](https://github.com/mcpdev80/baseharbor/commit/8725d4e590fe30166798a9e22f048e837c22cc2d) has the tested integration tree `b27272da024d08f59e15f3408b6060a1474fae88`.
