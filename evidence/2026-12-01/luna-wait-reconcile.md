# Wait-reconcile evidence — 2026-12-01

Live PO review of batch `f08412a0e2f16f918bbc` (event 1208). GitHub account verified as `mcpdev80`.

## 0428-078 — OQ-3 hold retained

The expired reconnect date is no longer a valid trigger. The owner reconnect completed; OQ-3 still has an unresolved decision on Keycloak attribution token form and the `MetricPresent:false` / colliding-project witness. Coordinator `QUEUE.md` OQ-3 recommends keeping the branch/bundle intact and making no attribution-form change until the Owner records the decision. Card stays `wait`.

## 0428-085 — old PR is merged; field-gate disposition still missing

PR #1645 is `MERGED`, merge commit `8629450ef3c5198bb675331c12f56b2c9377aa1c` (merged 2026-11-22); current `develop` is `59205b274d004dc7c71bd6e114660e9c73440267`. The old 12-success/6-failure run and its PR-head findings do not establish current develop behavior. The two reported field-gate findings (0428-198 CLI cells and 0428-202 package/Loki fixture) have no current disposition in this evidence batch. Card stays `wait`; do not launch a duplicate broad matrix.

## Identity dashboard consumer — dependency hold retained

PR #1819 is `CLOSED` without a merge. PR #1820 remains `OPEN` / `BEHIND` on `develop`, exact head `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97`; changed paths are `.github/workflows/pre-release-runtime-suite.yml`, `internal/application/runtime_postgres.go`, `internal/metrics/perses_dashboard_provision.go`, and `internal/metrics/perses_dashboard_provision_test.go`. The existing OQ-1 disposition for #1819 is still unresolved, and #1820 has not landed; card stays `wait`.

## Other batch cards

- CLI coordination umbrella stays `wait`: the final CLI review/merge/acceptance dossier remains outstanding.
- Stale PR hop/baseref coordination stays `wait`: published census and hop plan still require coordinator sequencing; no verified trigger in this batch removes that work.

No card was moved to `planned`: no wait reason in this batch was proven resolved.
