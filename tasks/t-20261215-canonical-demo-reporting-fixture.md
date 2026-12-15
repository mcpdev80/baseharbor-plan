---
id: t-20261215-canonical-demo-reporting-fixture
card_number: "0428-456"
card_short_title: "qualification CLI fixtures"
type: task
areas: [ci]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: "Exercise both success and failure reporting for the pinned Demo and verify that the Podman lifecycle takes fresh,…"
kanban_title: 0428-456 · qualification CLI fixtures
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2067"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152299661243", "https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152299661304"]
---

- [ ] t-20261215-canonical-demo-reporting-fixture · Exercise the canonical CLI in qualification fixtures #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2067](https://github.com/mcpdev80/baseharbor/pull/2067)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152299661243), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152299661304)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Priority:** high  
**PRs:** [baseharbor#2067](https://github.com/mcpdev80/baseharbor/pull/2067)  
**Source:** 
<!-- /generated:links -->

## Goal

Exercise both success and failure reporting for the pinned Demo and verify that the Podman lifecycle takes fresh, operation-bound consent for each canonical command.

## Acceptance

- The static Demo reporting fixture recognizes the pinned Demo's `system version` and `target new` commands and exercises both a successful gate and an asserted failure with exit status 37.
- The Podman lifecycle regression verifies two separate `app up` requests under fresh consent, and retains independent checks for app down and `app setup destroy`.
- Preserve the existing hosted reporting and affected CI checks and their runtime coverage.

## Required checks

- **Test binding:** Existing regression checks. `pre-release-demo-reporting.sh` exercises the exact pinned Demo reporting and cleanup scripts and the two existing negative Go regressions. `test_ci_podman_typed_consent.py` runs the real workflow fragment under a scoped fixture and is executed by Affected CI when the test file changes in the release tree.
- The release qualifier must record passing Demo reporting and Affected CI for the updated source. Retain the earlier run as diagnostic evidence. The v0.4.28 qualifier executes the checks on the updated candidate.

## Public status history and evidence

- The qualification run showed two stale test fixtures for the canonical CLI. The reporting fixture aborted before the success/failure assertions and the Podman consent fixture rejected the first canonical convergence command. The source candidate returns to Prepare.
