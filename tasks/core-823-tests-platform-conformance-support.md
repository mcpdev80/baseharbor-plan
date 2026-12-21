---
id: core-823
card_number: "0429-006"
card_short_title: "Qualify exact platform matrix"
areas: [testing]
type: acceptance
release: v0.4.29
version: ""
parent: core-818
owner: ""
kanban_lane: planned
kanban_summary: Publish one supported-platform matrix from real evidence on a single frozen candidate.
kanban_status: planned
kanban_title: 0429-006 · Qualify exact platform matrix
depends_on: [core-821, t-20261213-r29-wsl-dev-remote, core-822, core-883, t-20261213-r29-darwin-install, t-20261213-r29-darwin-update, t-20261213-r29-platform-conformance, core-820, t-20261213-r29-linux-capacity, t-20261213-r29-linux-host-trust, t-20261213-r29-wsl-remote-rotation, t-20261213-r29-wsl-remote-offboard]
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#823"]
source_updated: "2026-10-15T16:50:10Z"
labels: [kind/acceptance, area/runtime, area/evidence, area/compatibility]
blocker: ""
resolution: ""
evidence: []
---

- [ ] core-823 · Qualify exact platform matrix #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/testing #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [core-821](core-821-wsl2-host-behavior-windows-boundaries.md), [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md), [core-822](core-822-macos-darwin-adapters.md), [core-883](core-883-macos-quadlet-inside-podman-machine.md), [t-20261213-r29-darwin-install](t-20261213-r29-darwin-install.md), [t-20261213-r29-darwin-update](t-20261213-r29-darwin-update.md), [t-20261213-r29-platform-conformance](t-20261213-r29-platform-conformance.md), [core-820](core-820-linux-host-adapters-regressions.md), [t-20261213-r29-linux-capacity](t-20261213-r29-linux-capacity.md), [t-20261213-r29-linux-host-trust](t-20261213-r29-linux-host-trust.md), [t-20261213-r29-wsl-remote-rotation](t-20261213-r29-wsl-remote-rotation.md), [t-20261213-r29-wsl-remote-offboard](t-20261213-r29-wsl-remote-offboard.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-821](core-821-wsl2-host-behavior-windows-boundaries.md), [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md), [core-822](core-822-macos-darwin-adapters.md), [core-883](core-883-macos-quadlet-inside-podman-machine.md), [t-20261213-r29-darwin-install](t-20261213-r29-darwin-install.md), [t-20261213-r29-darwin-update](t-20261213-r29-darwin-update.md), [t-20261213-r29-platform-conformance](t-20261213-r29-platform-conformance.md), [core-820](core-820-linux-host-adapters-regressions.md), [t-20261213-r29-linux-capacity](t-20261213-r29-linux-capacity.md), [t-20261213-r29-linux-host-trust](t-20261213-r29-linux-host-trust.md), [t-20261213-r29-wsl-remote-rotation](t-20261213-r29-wsl-remote-rotation.md), [t-20261213-r29-wsl-remote-offboard](t-20261213-r29-wsl-remote-offboard.md)  
**Required by:** [core-817](core-817-audit-host-portability-architecture.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** [baseharbor#823](https://github.com/mcpdev80/baseharbor/issues/823)
<!-- /generated:links -->

## Goal

Publish one supported-platform matrix from real evidence on a single frozen candidate.

## Scope and ownership

Own the matrix, Doctor support claims and EN/DE qualification notes. Aggregate each existing lane rather than opening helper CI PRs or replaying the full matrix per card.

## Acceptance

Record the exact candidate, OS, architecture, engine where available, runner, job URL and elapsed time. Require broad Linux coverage, genuine WSL2 scope, hosted Darwin cross-build/native affected checks, and verified Darwin artifacts. Mark macOS Docker Desktop and Podman Machine runtime evidence NOT RUN / deferred under core-884; neither a mock nor a build earns TESTED or SUPPORTED.

## Required checks

One existing GitHub Actions qualification flow on the frozen candidate. Broad Linux suite; Mac/Windows targeted jobs only, ten-minute cap each. No dedicated Mac runner job required for v0.4.29.

Record `macos-15` as the GitHub-hosted arm64 runner for native macOS evidence. Keep cross-build and native evidence separate.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).
