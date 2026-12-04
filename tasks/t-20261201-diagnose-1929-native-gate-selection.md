---
id: t-20261201-diagnose-1929-native-gate-selection
card_number: "0428-383"
card_short_title: "diagnose PR 1929 native gate"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-383 · diagnose PR 1929 native gate
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1929]
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: [https://github.com/mcpdev80/baseharbor/pull/1929, https://github.com/mcpdev80/baseharbor/actions/runs/46697287939, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533344, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533522, https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-04/0428-383-pr1929-current-cli-negative.md, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144729899534, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329584, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329501, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329519, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329617, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799437, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799411, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799414, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799456]
---

- [x] t-20261201-diagnose-1929-native-gate-selection · CI: diagnose PR 1929 native gate selection failure #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1929](https://github.com/mcpdev80/baseharbor/pull/1929)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1929), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46697287939), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533344), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533522), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-04/0428-383-pr1929-current-cli-negative.md), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144729899534), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329584), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329501), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329519), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329617), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799437), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799411), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799414), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799456)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1929](https://github.com/mcpdev80/baseharbor/pull/1929)  
**Source:** 
<!-- /generated:links -->

## Archived diagnosis

Retired historical gate diagnosis; its old-head artifact finding is historical, while the current two CLI-shard failures are recorded in 0428-286 without a product-status claim.

## Consolidated into

- [0428-286](t-20261116-r28-bug-failed-apply-destroy.md)

## Current exact-head evidence (2026-12-04)

- PR API: [#1929](https://github.com/mcpdev80/baseharbor/pull/1929), open at head `e5e7a3987202d2749309f46898c20ab93e9994e0`, base `b4263688ac53e352e795251c77e1f1f146df4f1d`.
- Run API: [47237230718](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718), `pull_request`, head matches the PR; completed `failure`, run attempt 1, at 2026-12-04T01:07:05Z.
- [CLI-1 job 144719533344](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533344) completed `failure`: `TestW128DestroyAfterInterruptedFirstApplyReconcilesRetainedOwners` failed because the second destroy could not establish never-delivered state after the first destroy removed that evidence.
- [CLI-0 job 144719533522](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533522) completed `failure`: `TestAppDestroyRequiresNeverDeliveredProofForRetainedRepositoryIdentity` expected fail-closed behavior but observed `Application already absent`. This is a separate negative safety assertion.
- All four [Selected Runtime jobs](../evidence/2026-12-04/0428-383-pr1929-current-cli-negative.md#exact-runtime-matrix-and-aggregate-check) and all four Native Docker/Podman guided/data-capabilities jobs passed. [PR Selected Checks job 144729899534](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144729899534) failed.
- Exact job-page logs and API snapshots are summarized in [`0428-383-pr1929-current-cli-negative.md`](../evidence/2026-12-04/0428-383-pr1929-current-cli-negative.md).
- This completed read-only diagnosis is closed as a diagnostic record only. Neither this diagnostic archive nor the terminally failed run implies that 0428-286 is accepted or qualified.

