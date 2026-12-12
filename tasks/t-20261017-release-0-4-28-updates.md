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
kanban_lane: planned
kanban_summary: Complete dependency intake before feature development.
kanban_status: planned
kanban_title: "0428-006 · integrate Renovate updates"
priority: high
depends_on: [t-20261017-release-0-4-28-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/issues/889"]
early: true
---

- [ ] t-20261017-release-0-4-28-updates · v0.4.28 · Release start: integrate Renovate updates before feature work #task #release/v0-4-28 #status/planned #view/waiting #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-28-cleanup](t-20261017-release-0-4-28-cleanup.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/issues/889)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-cleanup](t-20261017-release-0-4-28-cleanup.md)  
**Required by:** [console-2](console-2-live-core-adapter-workflow-proofs.md), [nc-3](nc-3-core-enrollment-remote-runtime-acceptance.md), [t-20261017-release-0-4-28-prepare](t-20261017-release-0-4-28-prepare.md), [t-20261018-r27-node-cli](t-20261018-r27-node-cli.md), [t-20261018-r27-video-proof](t-20261018-r27-video-proof.md), [t-20261106-r27-remote-up-cli-path](t-20261106-r27-remote-up-cli-path.md), [t-20261108-smoke-0427-serve-enrollment-authority](t-20261108-smoke-0427-serve-enrollment-authority.md), [t-20261113-r28-console-api-contracts](t-20261113-r28-console-api-contracts.md), [t-20261113-r28-console-docs-closeout](t-20261113-r28-console-docs-closeout.md), [t-20261113-r28-console-live-evidence](t-20261113-r28-console-live-evidence.md), [t-20261113-r28-console-live-inventory](t-20261113-r28-console-live-inventory.md), [t-20261113-r28-console-live-observability](t-20261113-r28-console-live-observability.md), [t-20261113-r28-console-live-recovery](t-20261113-r28-console-live-recovery.md), [t-20261113-r28-console-live-security](t-20261113-r28-console-live-security.md), [t-20261113-r28-console-live-target-wizard](t-20261113-r28-console-live-target-wizard.md), [t-20261113-r28-console-live-wizards](t-20261113-r28-console-live-wizards.md), [t-20261113-r28-console-live-workspace-wizard](t-20261113-r28-console-live-workspace-wizard.md), [t-20261113-r28-console-monitoring-entry](t-20261113-r28-console-monitoring-entry.md), [t-20261113-r28-console-native-journey](t-20261113-r28-console-native-journey.md), [t-20261113-r28-current-contract-inventory](t-20261113-r28-current-contract-inventory.md), [t-20261113-r28-grafana-alerts](t-20261113-r28-grafana-alerts.md), [t-20261113-r28-grafana-contact-routing](t-20261113-r28-grafana-contact-routing.md), [t-20261113-r28-grafana-contract-seam](t-20261113-r28-grafana-contract-seam.md), [t-20261113-r28-grafana-dashboard-databases](t-20261113-r28-grafana-dashboard-databases.md), [t-20261113-r28-grafana-dashboard-hosts](t-20261113-r28-grafana-dashboard-hosts.md), [t-20261113-r28-grafana-dashboard-identity](t-20261113-r28-grafana-dashboard-identity.md), [t-20261113-r28-grafana-dashboard-messaging](t-20261113-r28-grafana-dashboard-messaging.md), [t-20261113-r28-grafana-dashboard-selection](t-20261113-r28-grafana-dashboard-selection.md), [t-20261113-r28-grafana-dashboard-valkey](t-20261113-r28-grafana-dashboard-valkey.md), [t-20261113-r28-grafana-dashboards](t-20261113-r28-grafana-dashboards.md), [t-20261113-r28-grafana-datasources](t-20261113-r28-grafana-datasources.md), [t-20261113-r28-grafana-lifecycle](t-20261113-r28-grafana-lifecycle.md), [t-20261113-r28-grafana-log-trace-dash](t-20261113-r28-grafana-log-trace-dash.md), [t-20261113-r28-grafana-loki-source](t-20261113-r28-grafana-loki-source.md), [t-20261113-r28-grafana-native-proof](t-20261113-r28-grafana-native-proof.md), [t-20261113-r28-grafana-runtime](t-20261113-r28-grafana-runtime.md), [t-20261113-r28-grafana-secure-access](t-20261113-r28-grafana-secure-access.md), [t-20261113-r28-grafana-signal-inventory](t-20261113-r28-grafana-signal-inventory.md), [t-20261113-r28-grafana-tempo-source](t-20261113-r28-grafana-tempo-source.md)  
**Priority:** high  
**PRs:** none  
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
