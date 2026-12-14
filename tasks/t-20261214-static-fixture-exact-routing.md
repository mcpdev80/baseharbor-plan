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
kanban_status: active
kanban_lane: active
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2036]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-450 · Route static fixture changes
---

- [ ] t-20261214-static-fixture-exact-routing · Route static fixture changes #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2036](https://github.com/mcpdev80/baseharbor/pull/2036)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261214-config-matrix-fixture-authorization](t-20261214-config-matrix-fixture-authorization.md)  
**Priority:** high  
**PRs:** [baseharbor#2036](https://github.com/mcpdev80/baseharbor/pull/2036)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Recognize the exact Shell UX and Config Matrix fixture correction in the trusted planner. Preserve the existing checks for the test operator and its runtime consumers. Continue rejecting unrelated changes to MCP registration.

## Required checks and acceptance

- **Test binding** — Existing PR planner validation. `ExactStaticDemoFixtureCoverageTest.test_exact_fixture_files_required_and_raw_blob_changes_rejected` verifies the exact source changes and rejects altered files and larger diffs.
- Require the selected policy and planner checks and a verified merge tree. Run the existing selected checks on the fixture implementation separately.
