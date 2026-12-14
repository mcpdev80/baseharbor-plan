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
kanban_status: active
kanban_lane: active
priority: high
depends_on: [t-20261214-unified-cli-ha-catalog-admission]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2032]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49366073679/job/151926285478"]
kanban_title: 0428-444 · Bind access regression patch
---

- [ ] t-20261214-unified-cli-access-test-admission · Bind the access regression patch #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2032](https://github.com/mcpdev80/baseharbor/pull/2032)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49366073679/job/151926285478)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-unified-cli-ha-catalog-admission](t-20261214-unified-cli-ha-catalog-admission.md)  
**Required by:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md)  
**Priority:** high  
**PRs:** [baseharbor#2032](https://github.com/mcpdev80/baseharbor/pull/2032)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Bind the exact unified CLI delta after its policy regression was updated for the canonical `access grant` routes. Keep the protected candidate admission and the existing runtime and release checks. The change only adds the complete verified patch fingerprint.

## Required checks and acceptance

- **Test binding** — Existing planner suite. `ExactUnifiedCLIPatchTests.test_requires_protected_admission_and_complete_git_delta` runs in `PR · Validation · pr-planner-tests` on the ready CI correction.
- Require `PR Selected Checks` and verify the Develop merge has the tested integration tree. The unified CLI product PR retains its required native and cross-repository qualification under card 0428-069.
