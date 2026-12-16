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
prs: []
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49736906326#summary-153216213655"]
---

- [ ] t-20261216-hotfix-diagnostics-artifact-report · HF-23 · Remove the false diagnostic artifact claim from CI summaries #task #release/v0-4-28-1 #status/active #view/active #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326#summary-153216213655)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Reproduction

The targeted Podman reference workflow reported that detailed diagnostics were attached as an artifact. Its GitHub run contained no artifacts. The caller collects diagnostics in the runner workspace, and the shared collector unconditionally adds the artifact claim to its job summary. The existing per-group table already displays the actual PASS, ERROR and BLOCKED results. [Hosted summary](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326#summary-153216213655)

## Acceptance

- Render the captured diagnostics without claiming an upload or retention period. Preserve existing collection, redaction and callers' artifact policy.
- Exercise the actual collector against an isolated mock runtime and verify that the hosted summary publication path preserves the snapshot. No new artifact publication is required.
- Run the selected source and workflow CI. Keep the product and runtime gates intact, and forward-port the correction to develop.
