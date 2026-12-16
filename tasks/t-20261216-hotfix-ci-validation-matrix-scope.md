---
id: t-20261216-hotfix-ci-validation-matrix-scope
type: bug
areas: [ci, release]
release: v0.4.28.1
version: ""
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2115", "mcpdev80/baseharbor#2113"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49720556552", "https://github.com/mcpdev80/baseharbor/actions/runs/49721012232/job/153164453213"]
---

- [x] t-20261216-hotfix-ci-validation-matrix-scope · Preserve the trusted validation release scope during incremental CI selection #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #area/release #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2115](https://github.com/mcpdev80/baseharbor/pull/2115), [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49720556552), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232/job/153164453213)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2115](https://github.com/mcpdev80/baseharbor/pull/2115), [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113)  
**Source:** 
<!-- /generated:links -->

## Goal

Preserve the release-scoped validation row from trusted planning through the existing incremental controller and into its executor.

## Reproduction and scope

The hosted metadata run selected `demo-source-pin-validation` with the exact v0.4.28.1 release. The incremental controller rebuilt its validation matrix using only check IDs. The dedicated executor then received an empty release value and failed before validating the immutable Demo commit. The controller now uses the same trusted sibling check runner as the base planner to build the complete matrix. The existing logic keeps or reuses only admissible jobs. The scoped Demo pin check still executes when selected.

## Required checks

- **Test binding:** existing focused Python discovery in `scripts/test_pr_incremental_reuse.py` and the trusted check runner suite. Verify the full-check fallback preserves the v0.4.28.1 field, retains ordinary check rows, and leaves previous reuse semantics intact.
- The protected v0.4.28.1 metadata PR must run the dedicated validator with the selected release and resolve the exact Demo SHA.

## Public status history and evidence

- On 2026-12-16, the [hosted executor](https://github.com/mcpdev80/baseharbor/actions/runs/49720170822/job/153161713645) failed with an empty release value. The local fallback regression reproduced the dropped field. The corrected controller and check runner suites passed 67 tests with the original field intact.

- On 2026-12-16, [Core #2115](https://github.com/mcpdev80/baseharbor/pull/2115) switched the controller to its existing trusted check runner for validation rows. Hosted policy checks are in progress. The same executor also resolved Demo `7322fa6ee21f4c74f549c4243581bd5b5a28a750` directly from the candidate's exact v0.4.28.1 pin.

- On 2026-12-16, The exact metadata candidate passed. The dedicated verifier received `v0.4.28.1` from the trusted matrix and successfully resolved Demo `7322fa6ee21f4c74f549c4243581bd5b5a28a750`. [Protected metadata checks](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232) · [Core witness](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c)
