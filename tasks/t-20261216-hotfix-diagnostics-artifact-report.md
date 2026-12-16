---
id: t-20261216-hotfix-diagnostics-artifact-report
type: bug
areas: [ci]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2124", "mcpdev80/baseharbor#2125"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49736906326#summary-153216213655", "https://github.com/mcpdev80/baseharbor/actions/runs/49739238444", "https://github.com/mcpdev80/baseharbor/actions/runs/49739261800"]
---

- [x] t-20261216-hotfix-diagnostics-artifact-report · HF-23 · Remove the false diagnostic artifact claim from CI summaries #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2124](https://github.com/mcpdev80/baseharbor/pull/2124), [baseharbor#2125](https://github.com/mcpdev80/baseharbor/pull/2125)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326#summary-153216213655), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49739238444), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49739261800)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2124](https://github.com/mcpdev80/baseharbor/pull/2124), [baseharbor#2125](https://github.com/mcpdev80/baseharbor/pull/2125)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The targeted Podman reference workflow reported that detailed diagnostics were attached as an artifact. Its GitHub run contained no artifacts. The caller collects diagnostics in the runner workspace, and the shared collector unconditionally adds the artifact claim to its job summary. The existing per-group table already displays the actual PASS, ERROR and BLOCKED results. [Hosted summary](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326#summary-153216213655)

## Acceptance

- Render the captured diagnostics without claiming an upload or retention period. Preserve existing collection, redaction and callers' artifact policy.
- Exercise the actual collector against an isolated mock runtime and verify that the hosted summary publication path preserves the snapshot. No new artifact publication is required.
- Run the selected source and workflow CI. Keep the product and runtime gates intact, and forward-port the correction to develop.

## Verified correction

The collector regression reproduced the false publication statement against the actual shell summary and then passed after the sentence was removed. The summary still publishes the bounded runtime snapshot. No artifact uploads or workflow runtime requirements changed.

Both protected PRs passed all selected source, workflow, executor and planner checks. The hotfix merge `8eadbaf0231d83ba12721f5bc46724537965f84f` and develop merge `dd8475f3bdea51491880d5d3583e1c81cbe2d06b` each preserve the tested tree. The planner correctly selected no runtime jobs for the two diagnostic paths. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49739238444) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49739261800)
