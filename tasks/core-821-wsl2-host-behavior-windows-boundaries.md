---
id: core-821
card_number: "0429-004"
card_short_title: "WSL2 Dev Local journey"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: "A user can install the Linux CLI in genuine WSL2, run one Dev Local application and remove only its resources."
kanban_status: closed
kanban_title: 0429-004 · WSL2 Dev Local journey
depends_on: [t-20261213-r29-wsl-detection, core-820, t-20261213-r29-linux-capacity, t-20261114-r28-cli-command-semantics]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2214"]
sources: ["mcpdev80/baseharbor#821"]
source_updated: "2026-10-15T16:50:23Z"
labels: [kind/feature, area/runtime, area/compatibility]
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2214"]
merge_heads: ["mcpdev80/baseharbor#2214@2863dcd7d27d54bc4deaa58281dfd4608fe0b736"]
---

- [x] core-821 · WSL2 Dev Local journey #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2214](https://github.com/mcpdev80/baseharbor/pull/2214)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2214)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-wsl-detection](t-20261213-r29-wsl-detection.md), [core-820](core-820-linux-host-adapters-regressions.md), [t-20261213-r29-linux-capacity](t-20261213-r29-linux-capacity.md), [t-20261114-r28-cli-command-semantics](t-20261114-r28-cli-command-semantics.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2214](https://github.com/mcpdev80/baseharbor/pull/2214)  
**Source:** [baseharbor#821](https://github.com/mcpdev80/baseharbor/issues/821)
<!-- /generated:links -->

## Goal

A user can install the Linux CLI in genuine WSL2, run one Dev Local application and remove only its resources.

## Scope and ownership

Own the WSL2 local integration and EN/DE walkthrough. Reuse Linux engines and canonical commands; do not require BaseHarbor login for Dev Local. Keep Dev Remote separate.

## Acceptance

A short GitHub Actions job proves the candidate runs inside genuine WSL2, uses the selected real Docker or Podman engine, starts a tiny pinned container and cleans up. Exercise one minimal BaseHarbor path only if its WSL2 integration changes. Prove mounted-path, missing runtime/systemd, capacity and ownership negatives in focused tests; the broad suite stays on Linux. Document EN/DE commands without requiring a manual walkthrough.

The EN/DE Quickstart explicitly shows opening the project in VS Code with the WSL extension and running Linux `baha` from the WSL2 terminal, not from PowerShell or a standalone VM. Exercise that documented path on a real Windows/WSL2 setup with the Compose engine where supported; record candidate, distro, engine, time to setup/pull, time to first verified app response and the first instruction that required looking something up. Keep these measures separate and label anything not exercised as unverified. Reuse the qualified Dev Local fixture and existing evidence lanes, not a second platform matrix. Coordinate shared Quickstart files with [the first-shell card](t-20261218-r29-quickstart-first-shell.md).

## Required checks

Existing GitHub Actions WSL2 Dev Local route with a ten-minute maximum and a real engine; use a proven compatible hosted image or approved VM-capable runner. Native Windows compilation is not WSL2 proof.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
