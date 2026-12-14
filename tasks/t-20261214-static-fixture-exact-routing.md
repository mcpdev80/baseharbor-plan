---
id: t-20261214-static-fixture-exact-routing
card_number: "0428-450"
card_short_title: Route static fixture changes
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2036]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2036@a514a2ea23f3e0b41b19febd63ef4ac3095bf697"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49382982679/job/151988014972", "https://github.com/mcpdev80/baseharbor/commit/e8e24045929102b9d9c775c4f2dae5d8167aa150"]
kanban_title: 0428-450 · Route static fixture changes
---

- [x] t-20261214-static-fixture-exact-routing · Route static fixture changes #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2036](https://github.com/mcpdev80/baseharbor/pull/2036)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49382982679/job/151988014972), [proof 2](https://github.com/mcpdev80/baseharbor/commit/e8e24045929102b9d9c775c4f2dae5d8167aa150)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261214-config-matrix-fixture-authorization](t-20261214-config-matrix-fixture-authorization.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2036](https://github.com/mcpdev80/baseharbor/pull/2036)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Recognize the exact Shell UX and Config Matrix fixture correction in the trusted planner. Preserve the existing checks for the test operator and its runtime consumers. Continue rejecting unrelated changes to MCP registration.

## Required checks and acceptance

- **Test binding** — Existing PR planner validation. `ExactStaticDemoFixtureCoverageTest.test_exact_fixture_files_required_and_raw_blob_changes_rejected` verifies the exact source changes and rejects altered files and larger diffs.
- Require the selected policy and planner checks and a verified merge tree. Run the existing selected checks on the fixture implementation separately.

## Exact integration evidence

Core PR [#2036](https://github.com/mcpdev80/baseharbor/pull/2036) at head `a514a2ea23f3e0b41b19febd63ef4ac3095bf697` passed the [required aggregate check](https://github.com/mcpdev80/baseharbor/actions/runs/49382982679/job/151988014972). The protected [merge](https://github.com/mcpdev80/baseharbor/commit/e8e24045929102b9d9c775c4f2dae5d8167aa150) has the tested tree `4604451b02b2666fcaeb8b2e9d4078e3650e9ad2`. The fixture implementation still requires its selected checks.
