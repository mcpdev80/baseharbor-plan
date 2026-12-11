---
id: t-20261114-r28-perses-native-proof
card_number: 0428-087
card_short_title: Prove Perses native monitoring
type: task
areas: [observability]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: "Qualify the exact integrated Perses candidate using real verified metric/log/trace signals, secured access, real Prometheus…"
kanban_title: 0428-087 · Prove Perses native monitoring
priority: normal
depends_on: [t-20261114-r28-perses-alerts, t-20261114-r28-perses-dashboard-databases, t-20261114-r28-perses-dashboard-hosts, t-20261114-r28-perses-dashboard-identity, t-20261114-r28-perses-dashboard-messaging, t-20261114-r28-perses-dashboard-valkey, t-20261114-r28-perses-dashboards, t-20261114-r28-perses-lifecycle, t-20261114-r28-perses-log-trace-dash, t-20261114-r28-perses-loki-source, t-20261114-r28-perses-secure-access, t-20261114-r28-perses-tempo-source]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["@read-only"]
kanban_acceptance: ["At one current develop SHA, inventory existing observability Docker and rootless-Podman workflows, tests, selectors, and release-gate routes for real Prometheus/Loki/Tempo signals, dashboards, access/tenant isolation, Prometheus rule evaluation, absent-route notification behavior, lifecycle, and retention.", "Map each 0428-087 acceptance area to existing executable tests and triggers or an evidence gap; distinguish source/unit coverage from native runtime proof and record shared-file ownership boundaries. A delivery test cannot pass without an implemented route.", "Preserve all other dependencies, including 0428-078 and 0428-085. This inventory phase is read-only: do not edit Core files, run tests or CI, accept, or merge. Native qualification remains required after the inventory."]
---

- [ ] t-20261114-r28-perses-native-proof · Prove Perses native monitoring #task #release/v0-4-28 #status/planned #view/waiting #board/planned #area/observability #kind/task
    <!-- generated:card -->
    **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-alerts](t-20261114-r28-perses-alerts.md), [t-20261114-r28-perses-dashboard-databases](t-20261114-r28-perses-dashboard-databases.md), [t-20261114-r28-perses-dashboard-hosts](t-20261114-r28-perses-dashboard-hosts.md), [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md), [t-20261114-r28-perses-dashboard-messaging](t-20261114-r28-perses-dashboard-messaging.md), [t-20261114-r28-perses-dashboard-valkey](t-20261114-r28-perses-dashboard-valkey.md), [t-20261114-r28-perses-dashboards](t-20261114-r28-perses-dashboards.md), [t-20261114-r28-perses-lifecycle](t-20261114-r28-perses-lifecycle.md), [t-20261114-r28-perses-log-trace-dash](t-20261114-r28-perses-log-trace-dash.md), [t-20261114-r28-perses-loki-source](t-20261114-r28-perses-loki-source.md), [t-20261114-r28-perses-secure-access](t-20261114-r28-perses-secure-access.md), [t-20261114-r28-perses-tempo-source](t-20261114-r28-perses-tempo-source.md)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Qualify the exact integrated Perses candidate using real verified metric/log/trace signals, secured access, real Prometheus alert-rule evaluation, and verified absence of external notifications when no route exists on isolated supported Docker and rootless Podman. Notification routing and delivery are outside the approved v0.4.28 scope.

## Scope and file ownership

Independent integration evidence, no fake data claimed as production, no archived external repos. Inspect the current Core source before implementing; use existing provider/capability, ownership, TLS and lifecycle contracts. Coordinate shared registry, CLI, CI and generated docs with their owners. Preserve unrelated work.

## Verified starting points and bounded implementation

All referenced paths exist at Core `cd77e20e`; fetch actual current `develop` and recheck behavior before editing. Do not treat this static reference as a runtime proof.

- [.github/workflows/observability-acceptance.yml](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/.github/workflows/observability-acceptance.yml)
- [internal/metrics/prometheus_test.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/metrics/prometheus_test.go)
- [internal/logs/loki_integration_test.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/logs/loki_integration_test.go)
- [internal/traces/tempo_integration_test.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/traces/tempo_integration_test.go)

After all remaining predecessors, run exact-SHA isolated native Docker and rootless Podman tests: opt-in/install readiness, auth denial, real Prometheus/Loki/Tempo data for enabled sources, first dashboards, Prometheus rule evaluation with an actually firing rule, absence of external notification when no route is configured, removal and retention. For the negative notification proof, inspect the effective route configuration and observe a bounded test receiver or equivalent outbound capture during the firing rule; a missing or skipped observation is not a pass. Skips are not passes; archived public Connector is not a prerequisite.

## Acceptance

- Use a verified, pinned Perses release and native plugin/format where applicable; do not assume Grafana UI APIs or dashboard JSON are Perses-compatible. Verify real provider signals and mark missing/unsupported coverage explicitly.
- Scope all access by actual Target/tenant permissions, fail closed on unknown ownership or missing authorization, and keep secrets out of logs, manifests and audit. Optional visualization must not force new application capabilities or mandatory services.
- Preserve independent Prometheus, Loki and Tempo backend ownership; remove only owned resources. Qualify the exact integrated candidate with real signals and native Docker and rootless Podman lifecycle evidence.
- Verify that Prometheus evaluates a real alert rule and that its alert state is observable. With no notification route configured, verify that no external notification is emitted. Record the effective configuration and bounded receiver/outbound observation for both runtimes. Do not claim Perses rule-management or notification-routing parity, or notification delivery, without a separately approved and implemented route.

## Required checks

**Test binding (select exactly one):** ☒ new check/catalog — register each new native Docker and rootless Podman case with the existing observability/native gate catalog and prove its selector, trigger and exact-candidate execution. This does not create a parallel pipeline.

- **New native E2E coverage:** Implement and register new Perses-specific opt-in/install, readiness, authorization denial, tenant isolation, real Prometheus/Loki/Tempo signal, dashboard provisioning/readback, real Prometheus rule evaluation, absent-route negative notification, restart, removal, persistence/retention and foreign-owner safeguard tests, where the approved contract supports each feature. Update existing affected tests. No fixture-only substitute for required native checks. Do not register or report a notification delivery test as passed without an implemented route.
- **Native CI and mapping:** Wire all new Docker and rootless Podman tests into the existing observability/native acceptance checks, selectors and release gates. With CI owner review, update `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and affected workflow trigger/path mapping as required. Prove positive selection on affected paths and exact integrated-candidate SHA execution for both runtimes.
- **Blocking acceptance:** Missing test, test-to-gate mapping, trigger, required native execution, or real signal is a BLOCKER, never PASS. A previously green legacy suite or manual-only release run does not replace new registered CI coverage.


Record exact candidate SHA and focused tests by name. Route every changed test through an existing CI check/native gate with trigger and actual execution; no skipped/faked native proof. Require isolated Docker and rootless Podman only when runtime risk requires them; no blanket full matrix. Produce deterministic negative/authorization/ownership tests as appropriate.

## Dependencies and handoff

Prerequisites are encoded in `depends_on`. One worker per card/branch/PR, no concurrent writes to shared files. review worker/Owner-delegated Maintainer reviews and merges only after real checks; no independent-review claim. Archive Console/Node Connector repos are excluded. No implementation or release has occurred.

Supersedes [t-20261113-r28-grafana-native-proof](t-20261113-r28-grafana-native-proof.md) under the [Owner decision](../decisions/2026-11-14-perses-replaces-grafana-v0428.md).

The [notification scope decision](../decisions/2026-12-07-perses-notification-scope-v0428.md) drops 0428-074 from v0.4.28 and removes it as a prerequisite. All other listed product dependencies and the native runtime requirement remain. The current read-only inventory phase does not itself satisfy this card's native acceptance.
