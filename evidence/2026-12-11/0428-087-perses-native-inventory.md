# 0428-087 · Perses native monitoring — read-only source inventory

Date: 2026-12-11 (dispatch task_401af9e3a3fc). Read-only phase; no Core edits,
no tests, no CI, no PR. Base: baseharbor `develop` 5348f2b8 (== origin/develop
at start), plan `main` 161a336d. Worktree `card-0428-087-perses-native-inventory`
verified clean (`git status --porcelain` empty, HEAD == origin/develop).

## Prerequisite status (plan 161a336d)

11 of 12 `depends_on` closed. **0428-078 (Perses identity dashboard,
PR #1855) is still `active`** → integrated native qualification remains
blocked; this inventory does not satisfy card acceptance.

## Existing Docker / rootless-Podman paths

- Perses seam: `internal/capability/perses.go` (pin `PersesDefaultRelease`
  v0.55.1, image `persesdev/perses:v0.55.1`, Prometheus plugin v0.6.0,
  `AuthenticationClass: unsupported` default), `perses_security.go`
  (version floor v0.55.0, SSRF deny-by-default), `perses_selection.go`
  (`AcceptedPersesVersion = v0.55.1`, dashboard catalog incl.
  `keycloak-identity`), `internal/serviceaccess/perses_gateway.go` +
  `perses_compose_realization.go` + `perses_config_render.go` (loopback-only
  Perses, gateway `perses-ui-access`, datasource-proxy refusal, secrets by
  path reference), `internal/application/perses_runtime.go` /
  `perses_lifecycle.go` / `perses_management_ui.go` (enable/disable/remove,
  fail-closed operator access, ownership-safe removal preserving
  Prometheus/Loki/Tempo).
- Dashboards/datasources: `internal/metrics/perses_dashboards*.go`,
  `perses_infra_dashboards.go`, `perses_prometheus_datasource*.go`,
  `perses_tempo_*.go`, `internal/logs/perses_log_views.go`,
  `loki_datasource.go`; golden fixtures under
  `internal/metrics/testdata/perses-native/v0.55.1/` and sibling dirs.
- Signals/verify: `internal/observability/registry.go`,
  `internal/metrics/prometheus*.go` (`VerifyPrometheusAlertRule*`,
  `perses_prometheus_alerts.go`, `prometheus_alert_rules.go` with rule
  `BaseHarborTargetUnavailable`), `internal/logs/query.go`,
  `internal/traces/tempo.go` (`VerifyTraceAt`),
  `internal/metrics/perses_backend_status.go` / `perses_backend_witness.go`
  (three-state, fail-closed, per-target probe).

## Gate routes (workflows, selectors, tests)

- `atomic/{docker,podman}/observability` (PR scope;
  `pre-release-runtime-suite.yml`, demo `tests/observability/run.sh`;
  conditional full-stack `TestObservabilityFullStackAcceptanceInCI` when
  `internal/logs/render.go` changed, lines 489-511).
- `ha/{docker,podman}/observability` (`scripts/v0.4.21-ha-acceptance.sh`:
  otel/prometheus/loki/tempo failover acceptance).
- `native/docker/perses-runtime-smoke` (`scripts/ci-native-pr-gate.sh` →
  `TestPersesRuntimeSmokeDockerIsolated` +
  `TestPersesDashboardImportDockerIsolated`; **Docker-only**;
  `pre-release.yml` `perses_runtime` job gated by `perses_required`).
- `docker-runtime-acceptance.yml` / `podman-acceptance.yml`: real Loki/Tempo
  ingestion on develop pushes (`BASEHARBOR_LOGS_INTEGRATION` /
  `BASEHARBOR_TRACES_INTEGRATION`).
- Selector routing: `scripts/pr-gate-plan.py` (exact Perses path rules),
  `scripts/pr-gate-coverage.json` (components/surfaces),
  `scripts/pre-release-runtime-impact.json`,
  `scripts/test_ci_check_routes.py` (pins the perses smoke script shape).
- `scripts/release-requirements.json`: v0.4.28 inherits v0.4.27;
  observability and heavy gates are **not** in `required_for` v0.4.28.

## Acceptance-area mapping and gaps

| Area | Existing coverage | Gap for native proof |
| --- | --- | --- |
| Real metric/log/trace signals | full-stack acceptance (metrics/logs/traces, both runtimes), Loki/Tempo ingestion tests, HA failover | full-stack excludes the Perses surface; Perses signal proof is unit/golden + Docker smoke only |
| Dashboards | `TestPersesDashboardImportDockerIsolated` (Docker), golden files, catalog validators | no Podman dashboard-import run; identity dashboard blocked by 0428-078 |
| Access / tenant isolation | gateway tests, `perses_management_ui.go` fail-closed tests, scope tests | native auth-denial on both runtimes not registered as a gate |
| Prometheus rule evaluation | `prometheus_alert_rules.go` + unit tests, `verifyPrometheusAlertRuleAPI` | no native test proving a firing rule on a real Target |
| Absent-route notification | decision 2026-12-07 drops delivery; rule exists without route | **no bounded-receiver negative-notification test** (card requires one per runtime) |
| Lifecycle / removal / retention | `perses_lifecycle.go` ownership-safe removal, retirement/retention unit tests | no native restart/persistence/retention Perses test |
| Opt-in / install readiness | manifest `services.perses` validation, `PersesNotConfiguredError` | partially covered by smoke; podman opt-in path unregistered |

Additional registered-gap: `TestPersesPrometheusDatasourceContainerLoadsProvisionedDatasource`
(`BASEHARBOR_PERSES_DATASOURCE_CONTAINER_ACCEPTANCE=1`) is referenced by no
workflow or gate script.

## Ownership boundaries

Shared files needing owner coordination for any future implementation:
`scripts/pr-gate-plan.py`, `scripts/pr-gate-coverage.json`,
`scripts/release-requirements.json`, `scripts/ci-native-pr-gate.sh`,
`.github/workflows/*`, `internal/capability/reference.go` catalog (Perses is
deliberately absent), generated docs. One product PR + one CI flow per
AGENTS.md; no helper/replacement PR.

## Conclusion

Source inventory complete; no integrated qualification claimed. Native proof
requires the outstanding prerequisites (0428-078 active) and the gap closure
above in one existing product PR with registered native checks for both
Docker and rootless Podman.
