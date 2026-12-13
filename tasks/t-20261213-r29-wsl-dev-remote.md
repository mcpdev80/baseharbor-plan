---
id: t-20261213-r29-wsl-dev-remote
card_number: "0429-020"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_status: planned
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
card_short_title: "WSL2 Dev Remote journey"
depends_on: [t-20261213-r29-wsl-detection, core-820, t-20261114-r28-cli-command-semantics]
kanban_title: 0429-020 · WSL2 Dev Remote journey
---

- [ ] t-20261213-r29-wsl-dev-remote · WSL2 Dev Remote journey #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-wsl-detection](t-20261213-r29-wsl-detection.md), [core-820](core-820-linux-host-adapters-regressions.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-wsl-detection](t-20261213-r29-wsl-detection.md), [core-820](core-820-linux-host-adapters-regressions.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

A genuine WSL2 client enrolls once and uses Dev Remote with scoped Core identity.

## Scope and ownership

Own WSL2-specific target/profile glue and the remote walkthrough; reuse established Core mTLS and avoid modifying Dev Local runtime callbacks.

## Acceptance

In genuine WSL2 on GitHub Actions, run one short unattended profile import and scoped connection against a prepared test target, with confirmation of session reuse. Cover rotation, offboarding and expired credentials in targeted client/contract tests and the Linux integration suite; no full remote stack provisioned on Windows.

## Required checks

Existing targeted GitHub Actions WSL2 remote route, ten-minute maximum, plus affected Linux/client contract checks.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
