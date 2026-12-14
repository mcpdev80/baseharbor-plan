---
id: t-20261214-cli-manual-check-routing
card_number: "0428-448"
card_short_title: Route CLI manual checks
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2035]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2035@67bad23a5466f971bd458107c602da95b7f1bffa"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49381591682/job/151982546105", "https://github.com/mcpdev80/baseharbor/commit/809335a5eccb11f6e509b8c0650ce4957fb67944"]
kanban_title: 0428-448 · Route CLI manual checks
---

- [x] t-20261214-cli-manual-check-routing · Route CLI manual checks #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2035](https://github.com/mcpdev80/baseharbor/pull/2035)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49381591682/job/151982546105), [proof 2](https://github.com/mcpdev80/baseharbor/commit/809335a5eccb11f6e509b8c0650ce4957fb67944)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261109-r31-cli-manpage-after-consolidation](t-20261109-r31-cli-manpage-after-consolidation.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2035](https://github.com/mcpdev80/baseharbor/pull/2035)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Route the manual page and GoReleaser snapshot configuration through the existing CLI package and documentation checks. The trusted base currently leaves both paths unresolved. Scope the rule to the two exact files and preserve rejection of unrelated unclassified paths.

## Required checks and acceptance

- **Test binding** — Existing PR planner validation. `MappingTests.test_manual_and_snapshot_packaging_select_docs_and_cli_checks` checks both exact paths. `MappingTests.test_unrelated_manpage_does_not_inherit_manual_routing` proves that other unknown files remain unresolved.
- Require the selected planner and policy checks, the aggregate required check, and a verified merge tree. The manual implementation separately verifies both Linux archive contents and the installed manual.

## Exact integration evidence

Core PR [#2035](https://github.com/mcpdev80/baseharbor/pull/2035) at head `67bad23a5466f971bd458107c602da95b7f1bffa` passed the [required aggregate check](https://github.com/mcpdev80/baseharbor/actions/runs/49381591682/job/151982546105), including the planner and CI policy checks. The protected [merge](https://github.com/mcpdev80/baseharbor/commit/809335a5eccb11f6e509b8c0650ce4957fb67944) has the tested tree `3deda7c9aa403246b75abcb213f5626b3c073760`.
