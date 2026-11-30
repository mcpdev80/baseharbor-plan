# 0428-363 — PR #1912 gegen aktuellen develop (read-only)

## Live-Bindung

- GitHub PR #1912: OPEN, nicht Draft; Head `c1433ca2d8639480bbbd8792d0e112df6c2016f2`, Base-Ref `develop`; Metadaten zuletzt beobachtet: `mergeable=true`, `mergeable_state=behind`, gespeicherter Base-SHA `00093abcedbbf7bb5992256bccfe9732d9ecf83f`.
- Aktueller Remote `develop`: `59205b274d004dc7c71bd6e114660e9c73440267`.
- GitHub Compare API `develop...PR-head`: merge base `939dc6a9c3e49a0530309facbd9360aff9e22ea1`, 6 Commits ahead / 34 behind, Status `diverged`. Das ist die maßgebliche nicht-shallow Gegenmessung; sie ersetzt die Lane-Schätzung mit altem Merge-Base `6944e8761af6f07b801f55e39bb9a5409226c10b` und deren sechs Konflikten.

## Pfade und Überschneidung seit Merge-Base

PR-exklusive Pfade (6): `cmd/baha/main.go`, `cmd/baha/main_test.go`, `cmd/baha/ux.go`, `internal/cli/cli.go`, `internal/cli/cli_test.go`, `scripts/pr-gate-coverage.json`.

develop-exklusive Pfade (16): `.github/workflows/ci.yml`, `docs/de/how-to/operator-api.md`, `docs/how-to/operator-api.md`, `evidence/0428-341-wsbootdoc.md`, `scripts/ci-core-rootless-runtime.sh`, `scripts/ci-pr-remote-consent-runtime.sh`, `scripts/pr-candidate-gate-checks.json`, `scripts/pr-gate-plan.py`, `scripts/pr-native-gate-plan.py`, `scripts/test_pr_candidate_advisory.py`, `scripts/test_pr_ci_fallback.py`, `scripts/test_pr_gate_coverage.py`, `scripts/test_pr_gate_plan.py`, `scripts/test_pr_native_gate_plan.py`, `scripts/test_pr_required_final.py`, `scripts/validate-pr-gate-coverage.py`.

Pfadüberschneidung: **0**. Die ältere Konfliktprognose verwendete einen veralteten Merge-Base und ist durch diese GitHub-API-Messung überholt. Kein Merge-Tree wurde für den Live-Head behauptet.

## Bestehende Hosted Evidence

Run [46432854870](https://github.com/mcpdev80/baseharbor/actions/runs/46432854870) ist `completed/success`, Event `pull_request`, exakter Head `c1433ca2d8639480bbbd8792d0e112df6c2016f2`; API-Payload bindet ihn an Base-SHA `00093abcedbbf7bb5992256bccfe9732d9ecf83f`. Da aktueller develop `59205b274d004dc7c71bd6e114660e9c73440267` ist, gilt der Lauf nicht als Evidence für den aktuellen Base-Stand. Er belegt nur den damaligen PR-Lauf auf exakt diesem Head/Base-Paar.

## PO-Disposition

Die Delta-Diagnose ist angenommen. Der PR kann vor Qualifikation auf aktuellen `origin/develop` aktualisiert werden: GitHub Compare zeigt keine seit Merge-Base gemeinsam geänderten Pfade. Nächster sicherer Schritt für 0428-325 ist ein normaler `git merge origin/develop` mit frischer Prüfung von Head/Base und Write-Set, danach normaler Push und alle vorgeschriebenen Hosted Checks am neuen exakten Head. Keine CI-Reruns aus dieser Diagnose; Sync und CI gehören in die ausführende Karte/Lane. PR-Abnahme und Merge bleiben getrennte Gates.

Quelle der ergänzenden Read-only-Lane-Diagnose: `coordinator/evidence/handoff-2026-11-30/w458-363-1912delta.md`; aktuelle Gegenmessungen direkt über GitHub API am 2026-11-30.
