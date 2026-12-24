---
id: core-823
card_number: "0429-006"
card_short_title: "Qualify exact platform matrix"
areas: [testing]
type: acceptance
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Publish one supported-platform matrix from real evidence on a single frozen candidate.
kanban_status: closed
kanban_title: 0429-006 · Qualify exact platform matrix
depends_on: [core-821, t-20261213-r29-wsl-dev-remote, core-822, core-883, t-20261213-r29-darwin-install, t-20261213-r29-darwin-update, t-20261213-r29-platform-conformance, core-820, t-20261213-r29-linux-capacity, t-20261213-r29-linux-host-trust, t-20261213-r29-wsl-remote-rotation, t-20261213-r29-wsl-remote-offboard]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2221"]
sources: ["mcpdev80/baseharbor#823"]
source_updated: "2026-10-15T16:50:10Z"
labels: [kind/acceptance, area/runtime, area/evidence, area/compatibility]
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/51467149853/job/159047003429", "https://github.com/mcpdev80/baseharbor/pull/2221"]
merge_heads: ["mcpdev80/baseharbor#2221@bd59217ad0e38f698cc72e8cb30b89896a275f13"]
---

- [x] core-823 · Qualify exact platform matrix #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/testing #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2221](https://github.com/mcpdev80/baseharbor/pull/2221)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/51467149853/job/159047003429), [proof 2](https://github.com/mcpdev80/baseharbor/pull/2221)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-821](core-821-wsl2-host-behavior-windows-boundaries.md), [t-20261213-r29-wsl-dev-remote](t-20261213-r29-wsl-dev-remote.md), [core-822](core-822-macos-darwin-adapters.md), [core-883](core-883-macos-quadlet-inside-podman-machine.md), [t-20261213-r29-darwin-install](t-20261213-r29-darwin-install.md), [t-20261213-r29-darwin-update](t-20261213-r29-darwin-update.md), [t-20261213-r29-platform-conformance](t-20261213-r29-platform-conformance.md), [core-820](core-820-linux-host-adapters-regressions.md), [t-20261213-r29-linux-capacity](t-20261213-r29-linux-capacity.md), [t-20261213-r29-linux-host-trust](t-20261213-r29-linux-host-trust.md), [t-20261213-r29-wsl-remote-rotation](t-20261213-r29-wsl-remote-rotation.md), [t-20261213-r29-wsl-remote-offboard](t-20261213-r29-wsl-remote-offboard.md)  
**Required by:** [core-817](core-817-audit-host-portability-architecture.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2221](https://github.com/mcpdev80/baseharbor/pull/2221)  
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


### Exact-head review handoff — 2026-12-24

Existing product PR [#2221](https://github.com/mcpdev80/baseharbor/pull/2221), head `685128ee1c456cbd7da63ea99537e76ffc5ab04c`, is open and blocked by its mandatory native gate. The exact same-run trusted plan artifact (run 51467149853; digest verified by the native job) binds base `0e8e1d7896017f2761071ae6151d2cfa7e88d2d1`, PR head `685128ee1c456cbd7da63ea99537e76ffc5ab04c` and integration `a78da4bd34291a6f2be405b183e69f0347b232e6`. Its `coverage_status` is `unresolved`, `broad_required` is `true`, and `unresolved_coverage` reports `legacy runtime impact has no declared gate coverage: docs/de/reference/platform-support.md, docs/reference/platform-support.md`. The selected gate is `atomic/podman/lifecycle`. This is a real trusted-base routing omission, not stale download or a failed runtime test. Candidate allowlist edits cannot fix the base-owned decision; retain all required coverage and do not retry an identical head or bypass the gate. The existing card/PR must be reconciled by its owner and reviewer; no new helper PR is implied.

- Correct both language versions: genuine WSL2 Dev Remote evidence exercised a prepared TLS/mTLS target without an engine claim. Do not label it Docker/Podman Dev Local or claim native WSL2 engine-backed app support without the actual guest/engine receipt.
- Docker and Podman Linux receipts on `0e8e1d789` are real; prior lane receipts prove only their actual scope. The dependency-intake/Prepare sequence is unfinished and this PR contains a shipped Doctor change. Retain the receipts, distinguish prior lane evidence from final post-update candidate qualification, and retest affected inputs under the existing required qualification flow.
- Distinguish Darwin artifact build and portability proof from v0.4.29 publication verification. Final release artifacts are not yet published by this PR.

The card stays Active; no acceptance or additional permission is claimed. In Orca the original worker has finished, its exact-head worktree is retained, and the next action is a concrete reviewed correction on the same PR, not duplicate work.
