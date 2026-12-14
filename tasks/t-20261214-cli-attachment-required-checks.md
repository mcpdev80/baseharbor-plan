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
kanban_status: active
kanban_lane: active
kanban_summary: "The Trusted Plan resolves the exact checkout attachment patch in BaseHarbor #1969 and selects its required Go CLI contract…"
kanban_title: "0428-436 · bind CLI attachment tests"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261214-cli-attachment-required-checks · CI binds exact checkout attachment to its required CLI tests #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261202-shared-app-checkout-attachment](t-20261202-shared-app-checkout-attachment.md)  
**Priority:** high  
**PRs:** none  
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
