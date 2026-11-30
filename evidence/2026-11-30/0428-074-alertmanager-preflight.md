# Preserved Phase 1 diagnosis — 0428-074

Source: worker CLAIM_READY v2, durable V2 handoff event 1207.

CLAIM_READY v2 card 0428-074 lane w473-0428-074-alertoptin
Session: worker-v2-vIiBrGEQ
Scope: Phase 1 read-only ONLY. No edit / commit / PR yet. Phase 2 pending Luna write-set publication + GO.
Isolated worktree: /home/marcel/dev/baseharbor-ecosystem/workers/worktrees/w473-0428-074-alertoptin
Branch: lane-0428-074-alertoptin-w473
HEAD: 59205b274d004dc7c71bd6e114660e9c73440267 (origin/develop)
Plan main (raw): b396d12e9d68b03e109501ad7c9c94b0c1a87ca3 — task t-20261114-r28-perses-contact-routing owner w473-0428-074-alertoptin status active

Write-set proposal (Create/Modify + reason) — final set is Luna's after CLAIM_READY review:
1. internal/metrics/perses_alert_routing.go — Create — new opt-in alert-notification routing path, no Alertmanager assumption, fail-closed + secret-safe
2. internal/metrics/perses_alert_routing_test.go — Create — opt-in routing contract + negative tests (no route => no notification)
3. internal/metrics/prometheus_alert_rules.go — Modify — wire opt-in route into existing alert-rule provisioner only when configured; keep "no route => no notification" invariant
4. .github/** trigger — REPORT to Flash (Owner-scope file), do NOT edit here

Phase-1 evidence (file:line):
- Alertmanager: NONE. git grep -i alertmanager -> 0 matches (all files)
- Managed Prometheus render: prometheus_render.go:134-143 (command --config.file prometheus.yml)
- Prometheus config: prometheus_render.go:219-293 -> only global/rule_files/scrape_configs; git grep rule_files -> prometheus_render.go:227 only; no alertmanager_config/route/receivers block
- Alert rule provisioner: internal/metrics/prometheus_alert_rules.go:31 syncPrometheusAlertRules; doc: "no notification route is configured here"; query baseHarborAlertQuery prometheus_alert_rules.go:13
- Eval/health contract: internal/metrics/perses_prometheus_alerts.go:61 BuildPersesAlertEvaluator; :68 persesAlertEvaluatorFromRelease; :90 VerifyPersesAlertEvaluatorHealth; :117 verifyPrometheusAlertRuleAPI
- CLI wiring: cmd/baha/perses_lifecycle.go (reportPersesSurfaceStatus, persesAlertEvaluatorObservation :279); cmd/baha/app_status_collect.go:507
- Existing tests: internal/metrics/perses_prometheus_alerts_test.go:24,45,59,81

Verdict: NO compatible Alertmanager exists. Only managed Prometheus (scrape + rule eval) with explicit "no notification route" contract + Prometheus-rule health verifier. Phase 2 must NOT assume Alertmanager.

Prechecks (read-only): gofmt -l internal/metrics/ empty; go vet ./internal/metrics/... ok; go build ./... ok.

Evidence: evidence/handoff-2026-11-30/w473-074-alertoptin-phase1.md
Poll window: origin/main:tasks/t-20261114-r28-perses-contact-routing.md (^owner ^kanban_status)
