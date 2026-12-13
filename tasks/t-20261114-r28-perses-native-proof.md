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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Qualify the exact integrated Perses candidate using real verified metric/log/trace signals, secured access, real Prometheus…"
kanban_title: 0428-087 · Prove Perses native monitoring
priority: normal
depends_on: [t-20261114-r28-perses-alerts, t-20261114-r28-perses-dashboard-databases, t-20261114-r28-perses-dashboard-hosts, t-20261114-r28-perses-dashboard-messaging, t-20261114-r28-perses-dashboard-valkey, t-20261114-r28-perses-dashboards, t-20261114-r28-perses-lifecycle, t-20261114-r28-perses-loki-source, t-20261114-r28-perses-secure-access, t-20261114-r28-perses-tempo-source]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2007"]
merge_heads: ["mcpdev80/baseharbor#2007@a2bac63be01f60eaa20a062b6ae3ab36f258098d"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2007", "https://github.com/mcpdev80/baseharbor/commit/a66de6942e28b6c303a07570510c3c2a46737239", "https://github.com/mcpdev80/baseharbor/actions/runs/49084247890"]
kanban_scope: [internal/metrics/prometheus_render.go, internal/metrics/prometheus_test.go, cmd/baha/app_observability_acceptance_test.go, scripts/pr-gate-coverage.json]
kanban_acceptance: ["Render the explicit Prometheus flag --storage.tsdb.retention.time=15d and assert it in the existing renderer/configuration test.", "On the exact candidate, prove that a real firing rule has no configured notification route and emits no external notification during a bounded receiver or outbound observation. Verify effective 15-day retention and query samples written before a Prometheus restart after it comes back. Run both assertions on isolated Docker and rootless Podman/Quadlet.", "Register coverage in scripts/pr-gate-coverage.json under the existing atomic/docker/observability and atomic/podman/observability selectors. Record exact test, trigger and execution for both jobs in Acceptance · Observability Full Stack with all_runtimes=true. Notification routing and delivery are excluded."]
---

- [x] t-20261114-r28-perses-native-proof · Prove Perses native monitoring #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/observability #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2007](https://github.com/mcpdev80/baseharbor/pull/2007)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2007), [proof 2](https://github.com/mcpdev80/baseharbor/commit/a66de6942e28b6c303a07570510c3c2a46737239), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49084247890)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-alerts](t-20261114-r28-perses-alerts.md), [t-20261114-r28-perses-dashboard-databases](t-20261114-r28-perses-dashboard-databases.md), [t-20261114-r28-perses-dashboard-hosts](t-20261114-r28-perses-dashboard-hosts.md), [t-20261114-r28-perses-dashboard-messaging](t-20261114-r28-perses-dashboard-messaging.md), [t-20261114-r28-perses-dashboard-valkey](t-20261114-r28-perses-dashboard-valkey.md), [t-20261114-r28-perses-dashboards](t-20261114-r28-perses-dashboards.md), [t-20261114-r28-perses-lifecycle](t-20261114-r28-perses-lifecycle.md), [t-20261114-r28-perses-loki-source](t-20261114-r28-perses-loki-source.md), [t-20261114-r28-perses-secure-access](t-20261114-r28-perses-secure-access.md), [t-20261114-r28-perses-tempo-source](t-20261114-r28-perses-tempo-source.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2007](https://github.com/mcpdev80/baseharbor/pull/2007)  
**Source:** 
<!-- /generated:links -->

## Goal

Qualify the exact integrated Perses candidate using real verified metric/log/trace signals, secured access, real Prometheus alert-rule evaluation, and verified absence of external notifications when no route exists on isolated supported Docker and rootless Podman. Notification routing and delivery are outside the approved v0.4.28 scope.

## Scope and file ownership

Independent integration evidence, no fake data claimed as production, no archived external repos. Inspect the current Core source before implementing; use existing provider/capability, ownership, TLS and lifecycle contracts. Coordinate shared registry, CLI, CI and generated docs with their owners. Preserve unrelated work.

The authorized implementation slice is limited to the explicit Prometheus retention flag `--storage.tsdb.retention.time=15d`, its renderer/configuration regression, and the two native assertions below. One product writer owns one product PR and one product CI flow. Notification routing and delivery remain excluded. The wider card acceptance and existing holds still apply.

- In `internal/metrics`, extend `TestProviderFilesUsePinnedPrometheusAndHardenedSharedNetwork` in `prometheus_test.go` to assert the rendered flag. The changed Go files select `PR · Affected Go packages` in `CI · Source & Quality`, using ordinary package discovery. This is source/configuration coverage.
- In `cmd/baha`, extend `TestObservabilityFullStackAcceptanceInCI` in `app_observability_acceptance_test.go` on both isolated native runtimes. Observe a real firing Prometheus rule and inspect the effective route configuration. Record the observation window and zero external deliveries using a bounded test receiver or equivalent outbound capture. Verify the effective 15-day retention setting and query the same pre-restart samples after restarting Prometheus against its persisted TSDB. Both runtime assertions must execute.
- Register coverage for the changed paths and native assertions in `scripts/pr-gate-coverage.json`. The existing planner rule for `cmd/baha/app_observability_acceptance_test.go` selects `atomic/docker/observability` and `atomic/podman/observability`. Verify both selector matches for the product PR. [Core planner at the qualified baseline](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-plan.py#L1493-L1506)
- For native execution, dispatch one run of `Acceptance · Observability Full Stack` (`.github/workflows/observability-acceptance.yml`) with `develop` as the workflow branch. Pass the exact product candidate SHA as the `workflow_dispatch` input `ref` and set `all_runtimes=true`. The `docker` and rootless Quadlet `podman` jobs each check out the candidate SHA, set `BASEHARBOR_OBSERVABILITY_ACCEPTANCE=1`, and invoke `TestObservabilityFullStackAcceptanceInCI`. Record both job results and evidence that each new assertion actually ran at that SHA. [Standalone workflow at the qualified baseline](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/.github/workflows/observability-acceptance.yml)
- In the separate `Release · Pre-Release Validation` route, the `Atomic Acceptance Gate` (`.github/workflows/pre-release-runtime-suite.yml`) invokes the full-stack test only for the observability gate with a follow-up base and a diff to `internal/logs/render.go`. That file is outside this slice. Use the atomic results for their existing gate requirements and the standalone jobs above for this slice's native acceptance. [Atomic follow-up at the qualified baseline](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/.github/workflows/pre-release-runtime-suite.yml#L489-L512)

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

The checks below govern full-card acceptance. The implementation authorized here is limited to the slice in **Scope and file ownership**.

- **New native E2E coverage:** Implement and register new Perses-specific opt-in/install, readiness, authorization denial, tenant isolation, real Prometheus/Loki/Tempo signal, dashboard provisioning/readback, real Prometheus rule evaluation, absent-route negative notification, restart, removal, persistence/retention and foreign-owner safeguard tests, where the approved contract supports each feature. Update existing affected tests. No fixture-only substitute for required native checks. Do not register or report a notification delivery test as passed without an implemented route.
- **Native CI and mapping:** Wire all new Docker and rootless Podman tests into the existing observability/native acceptance checks, selectors and release gates. With CI owner review, update `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and affected workflow trigger/path mapping as required. Prove positive selection on affected paths and exact integrated-candidate SHA execution for both runtimes.
- **Blocking acceptance:** Missing test, test-to-gate mapping, trigger, required native execution, or real signal is a BLOCKER, never PASS. A previously green legacy suite or manual-only release run does not replace new registered CI coverage.


Record exact candidate SHA and focused tests by name. Route every changed test through an existing CI check/native gate with trigger and actual execution; no skipped/faked native proof. Require isolated Docker and rootless Podman only when runtime risk requires them; no blanket full matrix. Produce deterministic negative/authorization/ownership tests as appropriate.

## Dependencies and handoff

Prerequisites are encoded in `depends_on`. One worker per card/branch/PR, no concurrent writes to shared files. review worker/Owner-delegated Maintainer reviews and merges only after real checks; no independent-review claim. Archive Console/Node Connector repos are excluded. No implementation or release has occurred.

Supersedes [t-20261113-r28-grafana-native-proof](t-20261113-r28-grafana-native-proof.md) under the [Owner decision](../decisions/2026-11-14-perses-replaces-grafana-v0428.md).

The [notification scope decision](../decisions/2026-12-07-perses-notification-scope-v0428.md) drops 0428-074 from v0.4.28 and removes it as a prerequisite. The published Plan records accepted integration for [0428-078](t-20261114-r28-perses-dashboard-identity.md) and [0428-085](t-20261114-r28-perses-log-trace-dash.md). The ten other product dependencies and the native runtime requirement remain. The completed read-only inventory identified the gaps for this slice. Native acceptance remains pending.


## Public status update — 2026-12-13

Implementation is underway in [BaseHarbor PR #2007](https://github.com/mcpdev80/baseharbor/pull/2007). Regular PR CI is green; required Docker and rootless Podman acceptance remains pending after a failed run and is being corrected.

## Accepted (2026-12-13)

- **Product PR & merge witness:** [PR #2007](https://github.com/mcpdev80/baseharbor/pull/2007) (`mcpdev80/card-0428-087-prove-perses-native-monitoring` → `develop`) passed independent review (`APPROVE`, no findings) at exact head `a2bac63be01f60eaa20a062b6ae3ab36f258098d` and merged normally on 2026-12-13T08:24:15Z with merge commit [`a66de6942e28b6c303a07570510c3c2a46737239`](https://github.com/mcpdev80/baseharbor/commit/a66de6942e28b6c303a07570510c3c2a46737239) (base `develop` `99fb1b15007d886d98b54c46b47b577106fa50df`).
- **Hosted CI & native acceptance at exact head `a2bac63be01f60eaa20a062b6ae3ab36f258098d`:** [CI run 49081544151](https://github.com/mcpdev80/baseharbor/actions/runs/49081544151) `success` (all required checks `pass`) and [Acceptance · Observability Full Stack run 49084247890](https://github.com/mcpdev80/baseharbor/actions/runs/49084247890) `success` with both jobs green: isolated Docker [job 150985945404](https://github.com/mcpdev80/baseharbor/actions/runs/49084247890/job/150985945404) (273.07s) and rootless Podman/Quadlet [job 150985945664](https://github.com/mcpdev80/baseharbor/actions/runs/49084247890/job/150985945664) (255.73s). No acceptance assertions were skipped.
- **Executed native assertions** (`TestObservabilityFullStackAcceptanceInCI` on both runtimes, each job recording all three proofs):
  - Effective rendered retention `--storage.tsdb.retention.time=15d` for the managed Prometheus member.
  - A real firing rule with no configured notification route emitted no external notification during the bounded outbound observation; missing or skipped observations fail closed.
  - Pre-restart samples remained queryable after the Prometheus restart against the persisted TSDB at the exact recorded instant.
- **Coverage registration:** the changed Prometheus sources are registered under the existing `atomic/docker/observability` and `atomic/podman/observability` selectors in `scripts/pr-gate-coverage.json` with `required_test_names` anchors for `TestObservabilityFullStackAcceptanceInCI`, `TestObservabilityPrometheusProbeObservationRunsAndFailsClosed` and `TestProviderFilesUsePinnedPrometheusAndHardenedSharedNetwork`. No new gate and no parallel pipeline.
