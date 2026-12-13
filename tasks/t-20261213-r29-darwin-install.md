---
id: t-20261213-r29-darwin-install
card_number: "0429-023"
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
card_short_title: "Install verified Darwin CLI"
depends_on: [t-20261213-r29-darwin-distribution]
kanban_title: 0429-023 · Install verified Darwin CLI
---

- [ ] t-20261213-r29-darwin-install · Install verified Darwin CLI #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/platform #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261213-r29-darwin-distribution](t-20261213-r29-darwin-distribution.md)  
**Required by:** [core-823](core-823-tests-platform-conformance-support.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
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

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
