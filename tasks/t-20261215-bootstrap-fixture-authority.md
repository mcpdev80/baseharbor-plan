---
id: t-20261215-bootstrap-fixture-authority
card_number: "0428-457"
card_short_title: "Bootstrap fixture authority"
type: task
areas: [ci]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: Exercise Core bootstrap and its required application lifecycle follow-ups with an explicit operator identity on Docker and Podman.
kanban_title: "0428-457 · Bootstrap fixture authority"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887905", "https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887465"]
---

- [ ] t-20261215-bootstrap-fixture-authority · Preserve operator authority in the Core bootstrap fixture #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887905), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887465)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Exercise Core bootstrap and its required application lifecycle follow-ups with an explicit operator identity on Docker and Podman.

## Acceptance

- The isolated cleanup operations retain the fixture operator, use a bounded timeout and authorize the current destruction plan before acting.
- The generated application uses the canonical `app up` command for convergence and retry. The required-secret checks distinguish an absent input from a ready workload without exposing its value.
- The release qualifier continues to execute the required follow-ups on both native runtimes.

## Required checks

- **Test binding:** Normal discovery for the existing Go fixture and its local helpers. The native `TestCoreOnlyBootstrapRuntimeAcceptance` runs in `integration/docker/core-bootstrap` and `integration/podman/core-bootstrap` with `BASEHARBOR_BUG_HUNT_LIFECYCLE_ACCEPTANCE=1`. The existing Targeted Integration Core bootstrap push route exercises the same opt-in fixture on both engines.
- Record the actual runtime results and exact source tree before accepting the change.

## Public status history and evidence

- Both native diagnostics reached initial startup and same-installation retry, then rejected application cleanup after the fixture dropped the operator context.
