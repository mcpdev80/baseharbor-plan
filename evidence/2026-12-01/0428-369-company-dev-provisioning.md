# 0428-369 — Diagnose `company-dev` setup failure

## Live snapshot and result

Flash verified w487's END and released lane `w487-0428-369-companydev`. PR #1922 remained OPEN at head `9c0c78297c5b264502736997b1f1b1f4fd43bc71`, base `develop` `96f18baafd6cf25705a6c6c13324ca5de06324a9`. The reported workflow-dispatch run 46547655450 / attempt 2 / job 142309321802 was completed/failure; the pull-request run 46545814431 / attempt 2 / job 142313944834 was completed/failure and did not contain the `company-dev` failure.

The `workflow_dispatch` failure is test setup isolation. `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases` at `cmd/baha/app_perses_cli_test.go:504-506` calls `persesProbeAppReport` without configuring a target. `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed` at lines 544-563 calls `resolveApplication` without configuring a target. Both resolve deployment configuration and inherit the runner's ambient default target `company-dev`, which is not present in the test's resolved targets.

The existing helper `configureTestTarget(t)` at `cmd/baha/target_test_helpers_test.go:40-57` sets isolated `XDG_CONFIG_HOME` and `XDG_DATA_HOME` and writes a temporary config with a known `docker-dev` target. Seven target-resolving sibling Perses tests use this helper; these two do not. This makes the failure deterministic and test-local, rather than a CI provisioning or production auth issue.

## Scope and next action

Correct the two test cells by invoking `configureTestTarget(t)` before target resolution. Keep the change in `cmd/baha/app_perses_cli_test.go`; do not change production code, `.github/**`, runner config, auth/consent behavior, or PR #1922's existing branch. PR #1922 currently changes `cmd/baha/app_exec.go` and the English/German CLI docs; it does not touch this test file. The earlier label “docs-only” for #1922 was imprecise.

Both exact test IDs must pass in a Hosted `workflow_dispatch` validation run on the correction candidate. For PR qualification, obtain the exact-head Hosted checks and `PR Selected Checks` from integration 15368. Do not execute tests locally; do not merge while any required gate is red. The separate missing-zsh result remains tracked independently under 0428-327.
