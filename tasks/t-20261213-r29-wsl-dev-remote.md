---
id: t-20261213-r29-wsl-dev-remote
card_number: "0429-020"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2216"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2216"]
card_short_title: "WSL2 Dev Remote journey"
depends_on: [t-20261213-r29-wsl-detection, core-820, t-20261114-r28-cli-command-semantics]
kanban_title: 0429-020 · WSL2 Dev Remote journey
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2216@e673878bc89745b372d65026a28cd12f527872da"]
---

- [x] t-20261213-r29-wsl-dev-remote · WSL2 Dev Remote journey #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2216](https://github.com/mcpdev80/baseharbor/pull/2216)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2216)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-wsl-detection](t-20261213-r29-wsl-detection.md), [core-820](core-820-linux-host-adapters-regressions.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md), [t-20261213-r29-wsl-remote-offboard](t-20261213-r29-wsl-remote-offboard.md), [t-20261213-r29-wsl-remote-rotation](t-20261213-r29-wsl-remote-rotation.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2216](https://github.com/mcpdev80/baseharbor/pull/2216)  
**Source:** 
<!-- /generated:links -->

## Goal

A genuine WSL2 client imports a scoped Dev Remote profile and makes its first authorized request in GitHub Actions.

## Scope and ownership

Own WSL2 profile import/enrollment and the first connected request. Keep browser/host trust separate and use existing Core mTLS. Renewal and offboarding have separate increments; do not change Dev Local runtime callbacks.

## Acceptance

Run one short genuine WSL2 GitHub Actions job to import the profile and make a scoped request against a prepared target. Missing or invalid profiles fail without mutating unrelated state. No full remote test stack provisioned in the Windows job.

## Required checks

Existing targeted GitHub Actions WSL2 remote route, ten-minute maximum, plus affected Linux/client contract checks.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
