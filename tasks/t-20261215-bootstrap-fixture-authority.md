---
id: t-20261215-bootstrap-fixture-authority
card_number: "0428-457"
card_short_title: "Native qualification fixtures"
type: task
areas: [ci]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Exercise Core bootstrap and its required application lifecycle follow-ups with an explicit operator identity on Docker and…
kanban_title: "0428-457 · Native qualification fixtures"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2068"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2068@902f0b99307ad8ec82bc48bc26f614711c146c74"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887905", "https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887465", "https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152304525783", "https://github.com/mcpdev80/baseharbor/actions/runs/49480250566/job/152321695585", "https://github.com/mcpdev80/baseharbor/actions/runs/49480249711/job/152321692833", "https://github.com/mcpdev80/baseharbor/actions/runs/49480249711/job/152321693198", "https://github.com/mcpdev80/baseharbor/actions/runs/49481875811/job/152340054086", "https://github.com/mcpdev80/baseharbor/commit/1e50fd9e560758daa01632b22583ebf7b77e130c"]
---

- [x] t-20261215-bootstrap-fixture-authority · Repair native release qualification fixtures #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2068](https://github.com/mcpdev80/baseharbor/pull/2068)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887905), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49476690344/job/152309887465), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152304525783), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49480250566/job/152321695585), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49480249711/job/152321692833), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49480249711/job/152321693198), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/49481875811/job/152340054086), [proof 8](https://github.com/mcpdev80/baseharbor/commit/1e50fd9e560758daa01632b22583ebf7b77e130c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2068](https://github.com/mcpdev80/baseharbor/pull/2068)  
**Source:** 
<!-- /generated:links -->

## Goal

Exercise Core bootstrap and its required application lifecycle follow-ups with an explicit operator identity on Docker and Podman. Pass the exact release version and source to the Go test executables that exercise the candidate runtime.

## Acceptance

- The isolated cleanup operations retain the fixture operator, use a bounded timeout and authorize the current destruction plan before acting.
- Each application fixture resolves its normal repository deployment inputs before the test binds candidate and provider impact consent. The generated application uses the canonical `app up` command for convergence and retry. The required-secret checks distinguish an absent input from a ready workload without exposing its value.
- The recovery fixture starts with an empty Core installation state on both engines. The regular guided operation creates the owner.
- The Podman multi-instance PostgreSQL test checks the reported host-config delta and the full effective capability set separately, then verifies that the server runs without effective capabilities.
- The release qualifier compiles the existing backup, application lifecycle and observability follow-up executables with the exact candidate version and source where the published release comparison applies. Ordinary development PRs keep their existing build identity. The runtime compatibility check and the requirements for actual native test execution remain in place.

## Required checks

- **Test binding:** Normal discovery for the existing Go fixture and its local helpers. The native `TestCoreOnlyBootstrapRuntimeAcceptance` runs in `integration/docker/core-bootstrap` and `integration/podman/core-bootstrap` with `BASEHARBOR_BUG_HUNT_LIFECYCLE_ACCEPTANCE=1`. The existing Targeted Integration Core bootstrap push route exercises the same opt-in fixture on both engines.
- The existing Python regression `test_targeted_gate_ref.py` executes the workflow shell block for both promotion and ordinary PR inputs. Verify the Go test linker binds the intended version and source, and retain the actual Docker and Podman follow-up results in release qualification.

## Public status history and evidence

- Both native diagnostics reached initial startup and same-installation retry, then rejected application cleanup after the fixture dropped the operator context.
- The Docker recovery follow-up in the first qualification reached the recovered application startup. The broker compatibility check rejected the default `dev` identity of the Go test executable against the versioned runtime. The test job must carry the release identity without changing that check.

- The second bootstrap diagnostics reached native startup and retry but rejected consent collected before repository deployment input initialization. The repair preserves the production stale-consent check. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49477730952/job/152313320122) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49477730952/job/152313319618).
- The Podman recovery diagnostics found a Core identity preseeded for Docker. The Podman lifecycle diagnostics separately found a Docker-shaped assertion on Podman's host-config capability delta. [Recovery](https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152304526236) · [Lifecycle](https://github.com/mcpdev80/baseharbor/actions/runs/49473557099/job/152304525950).
- The dedicated Podman recovery job used a removed target-creation flag before the native test could start. The native test owns its isolated target and checks the selected runtime, so the redundant outer target creation is removed. [Diagnostic](https://github.com/mcpdev80/baseharbor/actions/runs/49479267008/job/152318447284).
- After the fixture began acknowledging the initialized inputs, both provider-only applications reached READY and Doctor identified the missing operator policy. The fixture configures the isolated operator boundary for the application follow-ups. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49479027611/job/152317656725) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49479027611/job/152317656306).
- The Podman recovery job now uses the existing checksum-verified ORAS installer and publishes the exact inspected image to the job-local registry before exercising the real guided startup. [Missing prerequisite](https://github.com/mcpdev80/baseharbor/actions/runs/49479687329/job/152319870992).
- Rootless Podman native disaster recovery passed on source `63d460dfa3b3d439ba2f8c56e88595c0a3f33b7d` with the repaired fixture and verified local OCI input. The test completed backup, destruction, restoration and readiness checks. Cleanup removed the owned Core and preserved the unrelated native volume. [Executed recovery](https://github.com/mcpdev80/baseharbor/actions/runs/49480250566/job/152321695585).

- The native bootstrap test passed on source `3f184abc1016d96dc2bec9c8f72ea803b5476476` under Docker and rootless Podman. Both runs completed Core startup and retry in the development and deployment roles, provider-only health verification, encrypted backup with runtime broker restoration and managed-secret delivery after a required-secret failure. The tested bootstrap file matches Core #2068. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49480249711/job/152321692833) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49480249711/job/152321693198).
- The selected Docker backup and recovery job for Core #2068 executed the real CLI disaster-recovery follow-up. It completed native startup, backup, destruction, restoration and readiness checks while preserving the unrelated native volume. [Executed Docker recovery](https://github.com/mcpdev80/baseharbor/actions/runs/49481875811/job/152328078341).

- Core [#2068](https://github.com/mcpdev80/baseharbor/pull/2068) merged from `902f0b99307ad8ec82bc48bc26f614711c146c74` as `1e50fd9e560758daa01632b22583ebf7b77e130c`. Both have the verified tree `df006c51ae1f8b647413a09c13d233f6113e656c`. The required aggregate, affected Go and Python, workflow checks, and the selected Docker and Podman lifecycle and data-capability jobs passed. The promotion qualifier must still rerun the selected release checks and publish exact candidate evidence. [Required checks](https://github.com/mcpdev80/baseharbor/actions/runs/49481875811/job/152340054086).
