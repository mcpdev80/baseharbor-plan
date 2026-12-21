---
id: t-20261213-r29-darwin-install
card_number: "0429-023"
areas: [platform]
type: feature
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2197"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2197"]
card_short_title: "Install verified Darwin CLI"
depends_on: [t-20261213-r29-darwin-distribution]
kanban_title: 0429-023 · Install verified Darwin CLI
kanban_lane: closed
merge_heads: ["mcpdev80/baseharbor#2197@f06398723da33c39079a1440f37ac7280d0b089a"]
---

- [x] t-20261213-r29-darwin-install · Install verified Darwin CLI #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2197](https://github.com/mcpdev80/baseharbor/pull/2197)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2197)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2197](https://github.com/mcpdev80/baseharbor/pull/2197)  
**Source:** 
<!-- /generated:links -->

## Goal

The installer selects the correct Darwin archive and installs only verified bytes.

## Scope and ownership

Own scripts/install.sh, its tests and the Darwin installation section. Do not edit update.go or package definitions.

## Acceptance

Test arm64/amd64 selection, checksum rejection and one clean install on a compatible GitHub Actions runner. Record quarantine/Gatekeeper behavior without claiming a bypass.

## Required checks

Existing installer checks and one scoped GitHub Actions candidate install on a clean compatible runner under the ten-minute job cap; published artifacts checked only after publication.

Run the clean candidate installation on GitHub Actions with `runs-on: macos-15`. An unsupported runner label requires a workflow correction in the existing implementation PR, not retries of the same job.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
