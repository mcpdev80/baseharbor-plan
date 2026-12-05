---
id: t-20261114-r28-perses-log-trace-dash
card_number: "0428-085"
card_short_title: "Perses log and trace views"
type: task
areas: [observability]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Provide native Perses log/trace dashboards using validated Loki/Tempo plugin versions and actual telemetry.
kanban_title: 0428-085 · Perses log and trace views
priority: normal
depends_on: [t-20261114-r28-perses-loki-source, t-20261114-r28-perses-tempo-source]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1935]
merge_heads: ["mcpdev80/baseharbor#1935@4f76216e93f1550b52189ca677e74fa8c6f8e1c3"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1619", "https://github.com/mcpdev80/baseharbor/pull/1616", "https://github.com/mcpdev80/baseharbor/pull/1645", "https://github.com/mcpdev80/baseharbor/actions/runs/46850830228", "https://github.com/mcpdev80/baseharbor/pull/1935", "https://github.com/mcpdev80/baseharbor/actions/runs/47548610881", "https://github.com/mcpdev80/baseharbor/commit/4f76216e93f1550b52189ca677e74fa8c6f8e1c3", "https://github.com/mcpdev80/baseharbor/commit/0f563289bac0e82da5587e964547b09927ca13cb"]
kanban_owner_hold: false
kanban_followup_needed: ""
---

- [x] t-20261114-r28-perses-log-trace-dash · Perses log and trace views #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/observability #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1935](https://github.com/mcpdev80/baseharbor/pull/1935)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1619), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1616), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1645), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46850830228), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1935), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47548610881), [proof 7](https://github.com/mcpdev80/baseharbor/commit/4f76216e93f1550b52189ca677e74fa8c6f8e1c3), [proof 8](https://github.com/mcpdev80/baseharbor/commit/0f563289bac0e82da5587e964547b09927ca13cb)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-loki-source](t-20261114-r28-perses-loki-source.md), [t-20261114-r28-perses-tempo-source](t-20261114-r28-perses-tempo-source.md)  
**Required by:** [t-20261114-r28-perses-native-proof](t-20261114-r28-perses-native-proof.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1935](https://github.com/mcpdev80/baseharbor/pull/1935)  
**Source:** 
<!-- /generated:links -->

## Goal

Provide native Perses log/trace dashboards using validated Loki/Tempo plugin versions and actual telemetry.

## Scope

- In scope: `internal/logs/perses_log_views.go`, `internal/logs/perses_log_views_test.go`, `internal/traces/perses_trace_views.go`, and `internal/traces/perses_trace_views_test.go` only. Rebase implementation on current `develop`; consume the already merged Loki and Tempo adapters and existing authorization/capability contracts. Build native Perses views with real Loki/Tempo query expressions and meaningful empty-data behavior.
- Out of scope: `cmd/baha/**`, `internal/capability/**`, `internal/metrics/**`, shared registries, `.github/**`, provider/runtime behavior, and unrelated dashboard or documentation work. Do not reuse or reopen closed PR #1619; create one current candidate PR from current `develop`.
- Shared CI catalog: `scripts/pr-gate-coverage.json` may need exact rows for the new source files. Keep this shared write out of the first disjoint code/test contribution; coordinate its rows with the current catalog owner, then include them in this same PR before qualification.

## Acceptance

- Use a verified, pinned Perses release and native plugin/format where applicable; do not assume Grafana UI APIs or dashboard JSON are Perses-compatible. Verify real provider signals and mark missing/unsupported coverage explicitly.
- Scope all access by actual Target/tenant permissions, fail closed on unknown ownership or missing authorization, and keep secrets out of logs, manifests and audit. Optional visualization must not force new application capabilities or mandatory services.
- Preserve independent Prometheus, Loki and Tempo backend ownership; remove only owned resources. Provide native Perses log/trace dashboards using validated Loki/Tempo plugin versions and actual telemetry.
- For alerting, define the real rule evaluator and notification owner in the approved contract. Do not claim native Perses alerting/routing parity without evidence, nor enable external notifications by default.

## Required checks

Record exact candidate SHA and focused tests by name. Route every changed test through an existing CI check/native gate with trigger and actual execution; no skipped/faked native proof. Require isolated Docker and rootless Podman only when runtime risk requires them; no blanket full matrix. Produce deterministic negative/authorization/ownership tests as appropriate.

## Dependencies and file ownership

- Owned files or areas: `internal/logs/perses_log_views.go`, `internal/logs/perses_log_views_test.go`, `internal/traces/perses_trace_views.go`, `internal/traces/perses_trace_views_test.go`.
- Shared files: `scripts/pr-gate-coverage.json` only for exact rows required by this PR, after coordinating with its current owner; do not modify another PR's rows.
- Dependencies: `t-20261114-r28-perses-loki-source` and `t-20261114-r28-perses-tempo-source` are both closed/accepted; product PRs #1616 and #1645 are merged.
- Prior candidate #1619 is closed without merge and is historical evidence only. A worker must create one fresh PR from current `develop` and coordinate a single writer for any shared catalog integration.

No release or deployment is authorized. Independent exact-head review and required Hosted CI remain mandatory.

Supersedes [t-20261113-r28-grafana-log-trace-dash](t-20261113-r28-grafana-log-trace-dash.md) under the [Owner decision](../decisions/2026-11-14-perses-replaces-grafana-v0428.md).

BOARD-KORREKTUR: #1619 is closed without merge (head `fbffb965f72585b160d4fee7bcc6050287c10fc2`) and is not a current candidate. Dependencies are now satisfied: #1616 and #1645 are merged. Current product `develop` is `df7b974c0a3c4dc67d7595465f27bc710509acb8`; the new lane must start there and use the exact bounded file list above.

2026-12-02 Flash-Handoff 2973: PR #1935 steht OPEN auf 7bf1eabc51379b4e44161eac40823a78af50e2ed mit exakt vier Kartendateien und einem sauberen Commit. Run 46850830228 ist terminal FAILURE: (1) TestEndToEndInstalledZshAndFishWrappers in cmd/baha konnte wegen engine inventory unavailable / permission denied nicht fertigstellen (OQ-10 Runner-Health, ausserhalb Owned Set); (2) PR Selected Checks/Go unit wurden wegen fehlender trusted catalog rows fuer die vier PR-Quellen und die bereits existierende internal/logs/loki_datasource.go skipped, scripts/pr-gate-coverage.json ist Owner-reserviert (OQ-11). w610 wurde nach END_DONE freigegeben; Worktree/Evidence bleiben erhalten. Kein weiterer Push, keine Katalogaenderung durch diese Karte und kein CI bis Owner-/CI-Owner-Gaps geloest sind.

2026-12-05 acceptance: The owner hold was released by an explicit CEO integration decision on the verified evidence. PR #1935 merged to develop as merge commit `0f563289bac0e82da5587e964547b09927ca13cb` from reviewed head `4f76216e93f1550b52189ca677e74fa8c6f8e1c3`; the merge was verified against the remote develop branch. Required Hosted CI run 47548610881 (attempt 1) succeeded at the exact reviewed head after the authorized rebase onto develop and the four additive `scripts/pr-gate-coverage.json` catalog rows, and an independent exact-head review approved the candidate. The catalog gap in `internal/logs/loki_datasource.go` remains tracked in its existing follow-up path; this acceptance neither declares it resolved nor waives it. The decision does not extend to the native Perses overall proof, other cards, full pre-release validation, tags, product publication, Pages, or deployment.
