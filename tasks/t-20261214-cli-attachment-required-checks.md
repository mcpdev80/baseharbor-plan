---
id: t-20261214-cli-attachment-required-checks
card_number: "0428-436"
card_short_title: "bind CLI attachment tests"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "The Trusted Plan resolves the exact checkout attachment patch in BaseHarbor #1969 and selects its required Go CLI contract…"
kanban_title: "0428-436 · bind CLI attachment tests"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2021]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2021@30c5d3ddc9ca2b82555a1b7d076f94b910319214"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49272213945", "https://github.com/mcpdev80/baseharbor/commit/0749be14cd1a242ea4b2e8971ee7c999935f6773"]
---

- [x] t-20261214-cli-attachment-required-checks · CI binds exact checkout attachment to its required CLI tests #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2021](https://github.com/mcpdev80/baseharbor/pull/2021)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49272213945), [proof 2](https://github.com/mcpdev80/baseharbor/commit/0749be14cd1a242ea4b2e8971ee7c999935f6773)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261202-shared-app-checkout-attachment](t-20261202-shared-app-checkout-attachment.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2021](https://github.com/mcpdev80/baseharbor/pull/2021)  
**Source:** 
<!-- /generated:links -->

## Goal

The Trusted Plan resolves the exact checkout attachment patch in [BaseHarbor #1969](https://github.com/mcpdev80/baseharbor/pull/1969) and selects its required Go CLI contract tests. Unreviewed changes to repository identity or mixed MCP execution remain unresolved.

## Scope

- Add the narrow qualification rule and focused regression to the existing PR gate planner in a single BaseHarbor CI PR.
- Bind the exact source changes in `cmd/baha/app_repository_identity.go` and `cmd/baha/mcp_adoption_tools.go` to the corresponding regression and Go shard changes. Verify the base and integration Git blobs for these paths.
- Preserve the existing application contract routing integrated in [BaseHarbor #1978](https://github.com/mcpdev80/baseharbor/pull/1978) and every existing runtime route, including the operator-authorization lifecycle route where selected. Product behavior and workload authorization are outside this CI correction.

## Acceptance

- The exact attachment projection selects `cli-package-tests`. The current ready PR workflow schedules the affected CLI shards and keeps all independently applicable native checks.
- An altered source, missing or altered test binding, invalid revision, rename or deletion cannot use the exact qualification.
- Record the exact CI correction head, successful required hosted checks and Core Maintainer acceptance. The product PR retains its separate qualification and acceptance.

## Required checks

- **Test binding** — Existing required planner suite. `ExactCLIAttachmentCoverageTest.test_attachment_coverage_requires_the_exact_shard_and_source_changes` in `scripts/test_pr_gate_plan.py` executes in `PR · Validation · pr-planner-tests` when the gate planner or its tests change on a ready PR.
- Verify `PR · Trusted Plan` and `PR Selected Checks` for the CI correction. On the exact product head, record `TestExplicitRepositoryAttachmentRejectsAmbiguousCoreRegistry` and `TestMCPAppAdoptExplicitAttachmentAcrossClients` in CLI shard 0, plus `TestExplicitRepositoryAttachmentReadsCurrentCoreRevision` and `TestMCPAppAdoptAttachmentChecksTheOwningAuthority` in CLI shard 2.

## Integration evidence

[BaseHarbor #2021](https://github.com/mcpdev80/baseharbor/pull/2021) passed its [planner validation](https://github.com/mcpdev80/baseharbor/actions/runs/49272213945/job/151593248487) and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49272213945/job/151594388492) at exact head `30c5d3ddc9ca2b82555a1b7d076f94b910319214`. The delegated Maintainer accepted the correction and merged it as [Develop commit 0749be14](https://github.com/mcpdev80/baseharbor/commit/0749be14cd1a242ea4b2e8971ee7c999935f6773), with the same tree as the tested integration. [BaseHarbor #1969](https://github.com/mcpdev80/baseharbor/pull/1969) retains its separate qualification.
