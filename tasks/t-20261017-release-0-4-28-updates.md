---
id: t-20261017-release-0-4-28-updates
card_number: "0428-006"
card_short_title: "integrate Renovate updates"
type: maintenance
areas: [release]
release: v0.4.28
version: v0.4.28
release_stage: updates
parent: v0.4.28
owner: ""
kanban_lane: closed
kanban_summary: Complete dependency intake before feature development.
kanban_status: closed
kanban_title: "0428-006 · integrate Renovate updates"
priority: high
depends_on: [t-20261017-release-0-4-28-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: [mcpdev80/baseharbor#2012, mcpdev80/baseharbor#2017]
sources: []
blocker: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2012@46c09816a884ce355120a5109ecc3022ba0fff4e", "mcpdev80/baseharbor#2017@d08a35885041f3fc0c570b12b403a501d54df4f6"]
evidence: ["https://github.com/mcpdev80/baseharbor/issues/889", "https://github.com/mcpdev80/baseharbor/actions/runs/49187917539", "https://github.com/mcpdev80/baseharbor/actions/runs/49188688197", "https://github.com/mcpdev80/baseharbor/actions/runs/49189053304", "https://github.com/mcpdev80/baseharbor/actions/runs/49192471075/attempts/2", "https://github.com/mcpdev80/baseharbor/commit/7442787753fd82a58a8f89968e1cc47c68eec6bb"]
early: true
---

- [x] t-20261017-release-0-4-28-updates · v0.4.28 · Release start: integrate Renovate updates before feature work #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2012](https://github.com/mcpdev80/baseharbor/pull/2012), [baseharbor#2017](https://github.com/mcpdev80/baseharbor/pull/2017)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/issues/889), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49187917539), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49188688197), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49189053304), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49192471075/attempts/2), [proof 6](https://github.com/mcpdev80/baseharbor/commit/7442787753fd82a58a8f89968e1cc47c68eec6bb)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-cleanup](t-20261017-release-0-4-28-cleanup.md)  
**Required by:** [console-2](console-2-live-core-adapter-workflow-proofs.md), [nc-3](nc-3-core-enrollment-remote-runtime-acceptance.md), [t-20261017-release-0-4-28-prepare](t-20261017-release-0-4-28-prepare.md), [t-20261018-r27-node-cli](t-20261018-r27-node-cli.md), [t-20261018-r27-video-proof](t-20261018-r27-video-proof.md), [t-20261106-r27-remote-up-cli-path](t-20261106-r27-remote-up-cli-path.md), [t-20261108-smoke-0427-serve-enrollment-authority](t-20261108-smoke-0427-serve-enrollment-authority.md), [t-20261113-r28-console-api-contracts](t-20261113-r28-console-api-contracts.md), [t-20261113-r28-console-docs-closeout](t-20261113-r28-console-docs-closeout.md), [t-20261113-r28-console-live-evidence](t-20261113-r28-console-live-evidence.md), [t-20261113-r28-console-live-inventory](t-20261113-r28-console-live-inventory.md), [t-20261113-r28-console-live-observability](t-20261113-r28-console-live-observability.md), [t-20261113-r28-console-live-recovery](t-20261113-r28-console-live-recovery.md), [t-20261113-r28-console-live-security](t-20261113-r28-console-live-security.md), [t-20261113-r28-console-live-target-wizard](t-20261113-r28-console-live-target-wizard.md), [t-20261113-r28-console-live-wizards](t-20261113-r28-console-live-wizards.md), [t-20261113-r28-console-live-workspace-wizard](t-20261113-r28-console-live-workspace-wizard.md), [t-20261113-r28-console-monitoring-entry](t-20261113-r28-console-monitoring-entry.md), [t-20261113-r28-console-native-journey](t-20261113-r28-console-native-journey.md), [t-20261113-r28-current-contract-inventory](t-20261113-r28-current-contract-inventory.md), [t-20261113-r28-grafana-alerts](t-20261113-r28-grafana-alerts.md), [t-20261113-r28-grafana-contact-routing](t-20261113-r28-grafana-contact-routing.md), [t-20261113-r28-grafana-contract-seam](t-20261113-r28-grafana-contract-seam.md), [t-20261113-r28-grafana-dashboard-databases](t-20261113-r28-grafana-dashboard-databases.md), [t-20261113-r28-grafana-dashboard-hosts](t-20261113-r28-grafana-dashboard-hosts.md), [t-20261113-r28-grafana-dashboard-identity](t-20261113-r28-grafana-dashboard-identity.md), [t-20261113-r28-grafana-dashboard-messaging](t-20261113-r28-grafana-dashboard-messaging.md), [t-20261113-r28-grafana-dashboard-selection](t-20261113-r28-grafana-dashboard-selection.md), [t-20261113-r28-grafana-dashboard-valkey](t-20261113-r28-grafana-dashboard-valkey.md), [t-20261113-r28-grafana-dashboards](t-20261113-r28-grafana-dashboards.md), [t-20261113-r28-grafana-datasources](t-20261113-r28-grafana-datasources.md), [t-20261113-r28-grafana-lifecycle](t-20261113-r28-grafana-lifecycle.md), [t-20261113-r28-grafana-log-trace-dash](t-20261113-r28-grafana-log-trace-dash.md), [t-20261113-r28-grafana-loki-source](t-20261113-r28-grafana-loki-source.md), [t-20261113-r28-grafana-native-proof](t-20261113-r28-grafana-native-proof.md), [t-20261113-r28-grafana-runtime](t-20261113-r28-grafana-runtime.md), [t-20261113-r28-grafana-secure-access](t-20261113-r28-grafana-secure-access.md), [t-20261113-r28-grafana-signal-inventory](t-20261113-r28-grafana-signal-inventory.md), [t-20261113-r28-grafana-tempo-source](t-20261113-r28-grafana-tempo-source.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2012](https://github.com/mcpdev80/baseharbor/pull/2012), [baseharbor#2017](https://github.com/mcpdev80/baseharbor/pull/2017)  
**Source:** 
<!-- /generated:links -->

## Goal

Complete dependency intake before feature development.

## Scope and acceptance

- Read-only intake triage can proceed while [0428-002 cleanup](t-20261017-release-0-4-28-cleanup.md) is pending. Inventory open Renovate PRs, dependency dashboards, grouped updates and affected lockfile/container/action/toolchain pins across BaseHarbor and Demo, plus Plan when applicable. Give the release Maintainer a dated inventory and the exact dashboard, workflow log and affected paths for each failure or proposed exclusion.
- Accepted cleanup is required before integrating the dependency batch and freezing the baseline for [0428-003 Prepare](t-20261017-release-0-4-28-prepare.md). Independent feature work follows its own technical prerequisites.
- Process and integrate all applicable pending updates first through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- Never merge unverified or incompatible updates blindly. An update that cannot safely land is an explicit blocker until fixed or the Maintainer explicitly decides its documented exclusion; remaining unresolved updates do not silently count as done.
- Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

## Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

- 2026-11-25 disposition review: keep this release-stage card planned. No open Renovate pull requests were found in BaseHarbor, BaseHarbor Demo, or this planning repository, so there is no dependency batch to merge now. BaseHarbor Renovate Dashboard issue #889 remains open with a grouped-update branch failure and failed fixture lookups; resolve that intake before Prepare/release qualification. This stage gates release readiness only and does not prevent independent feature work. Cleanup remains its prerequisite.

- 2026-12-12 read-only handoff to the release Maintainer. BaseHarbor, Demo and Plan had no open Renovate PRs or remote `renovate/*` heads. The scheduled [Renovate job](https://github.com/mcpdev80/baseharbor/actions/runs/48925140333/job/150473685775) ran from Core `main` at `cddc81b34fe13d8befdde4c487b365a0309ba428` and exited successfully. Its log shows failed replacements for Go image constants, including Caddy in `internal/serviceaccess/http_gateway.go` and `internal/exposure/caddy.go`, followed by `Error updating branch: update failure` for `develop` → `renovate/all-dependencies`. The [Core Dependency Dashboard](https://github.com/mcpdev80/baseharbor/issues/889) also lists failed lookups for the `example/api` and `example/worker` adoption-parity fixture images. Resolve the grouped update failure and disposition the fixture warnings before accepting intake. Record applicable PRs, merge SHAs and targeted check results, or the Maintainer's explicit exclusions, before freezing the baseline.

## Intake progress — 2026-12-14

- The trusted CI route from [Core #2015](https://github.com/mcpdev80/baseharbor/pull/2015) enabled the grouped-update fix. [Core #2012](https://github.com/mcpdev80/baseharbor/pull/2012) passed its required checks at `46c09816a884ce355120a5109ecc3022ba0fff4e` and merged as [`438dabc9233cb88d73e9439318853203aa6ea173`](https://github.com/mcpdev80/baseharbor/commit/438dabc9233cb88d73e9439318853203aa6ea173). It repairs digest replacement for Go image references and excludes the named synthetic images in their adoption fixtures.
- [Renovate run 49188688197](https://github.com/mcpdev80/baseharbor/actions/runs/49188688197) created [the dependency batch](https://github.com/mcpdev80/baseharbor/pull/2017). Its first head `a293c685585f3f068cf07cc0c8d809d9430ef261` failed the [required source check](https://github.com/mcpdev80/baseharbor/actions/runs/49189053304) because six changed product paths lacked trusted coverage. Local verification also found that the proposed OpenBao pin failed the current runtime's secure storage and topology assertions.
- The scoped intake retains Go module updates that are compatible with the existing Go 1.25 language baseline and Go 1.26.9 toolchain. The broader runtime image and workflow updates await focused compatibility checks. The documentation theme update passed both strict local builds and awaits a trusted route for `requirements-docs.txt`. Preserve the external conformance fixture's local module replacement and sentinel version. Intake remains in progress until the narrowed batch passes the required checks and merges.

## Accepted dependency baseline — 2026-12-14

- [Core #2017](https://github.com/mcpdev80/baseharbor/pull/2017) merged into Develop as [`7442787753fd82a58a8f89968e1cc47c68eec6bb`](https://github.com/mcpdev80/baseharbor/commit/7442787753fd82a58a8f89968e1cc47c68eec6bb). Its exact reviewed head was `d08a35885041f3fc0c570b12b403a501d54df4f6` against `a4ad06ee4b479df3ed9739a288a290b6e5edcb6c`. The scope is `go.mod` and `go.sum`. The checked graph keeps the documented Go 1.25 language baseline and the existing Go 1.26.9 toolchain and includes `github.com/klauspost/compress` 1.20.5. Local verification covered `go mod tidy`, `go mod verify`, the affected Go and CLI tests, PostgreSQL 18 integration and external provider conformance.
- The first affected-Go job reached the `cmd/baha` package timeout. The named test passed on the base and candidate locally. The [targeted retry](https://github.com/mcpdev80/baseharbor/actions/runs/49192471075/attempts/2) passed all affected Go packages, including the complete `cmd/baha` package, and the [required aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/49192471075/job/151342134719) passed on the same head and base.
- The Maintainer excluded the rest of the original proposal from this intake. Modules requiring a Go language raise remain at their existing compatible versions. Runtime images retain their qualified pins pending targeted compatibility checks, including validation of the OpenBao storage and topology contract and the Caddy version agreement. Workflow and runner upgrades need their native runner contract checks. The documentation theme passed strict English and German builds and needs its own trusted dependency-file route. The external conformance fixture keeps its local replacement and sentinel. These exclusions preserve the existing pins and do not claim qualification for the proposed updates.
- BaseHarbor, Demo and Plan had no other open Renovate or Dependabot PRs or `renovate/` heads when the baseline was recorded. This merge fixes the dependency baseline for Prepare. Release candidate readiness and qualification have their own acceptance criteria.
