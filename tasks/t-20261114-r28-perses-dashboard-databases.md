---
id: t-20261114-r28-perses-dashboard-databases
card_number: "0428-076"
card_short_title: "Perses database dashboards"
type: task
areas: [observability]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Deliver PostgreSQL/MongoDB panels only when verified compatible metrics and permissions exist.
kanban_title: 0428-076 · Perses database dashboards
priority: normal
depends_on: [t-20261114-r28-perses-dashboard-selection]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1597]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/commit/c928a6273"]
---

- [x] t-20261114-r28-perses-dashboard-databases · Perses database dashboards #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/observability #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1597](https://github.com/mcpdev80/baseharbor/pull/1597)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/c928a6273)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-selection](t-20261114-r28-perses-dashboard-selection.md)  
**Required by:** [t-20261114-r28-perses-native-proof](t-20261114-r28-perses-native-proof.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1597](https://github.com/mcpdev80/baseharbor/pull/1597)  
**Source:** 
<!-- /generated:links -->

## Goal

Deliver PostgreSQL/MongoDB panels only when verified compatible metrics and permissions exist.

## Scope and file ownership

Own database dashboard assets and focused tests. Inspect the current Core source before implementing; use existing provider/capability, ownership, TLS and lifecycle contracts. Coordinate shared registry, CLI, CI and generated docs with their owners. Preserve unrelated work.

## Verified starting points and bounded implementation

All referenced paths exist at Core `cd77e20e`; fetch actual current `develop` and recheck behavior before editing. Do not treat this static reference as a runtime proof.

- [internal/capability/reference.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/capability/reference.go)
- [internal/application/provider_registry.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/application/provider_registry.go)
- [internal/metrics/prometheus_files.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/metrics/prometheus_files.go)

Create first PostgreSQL/MongoDB panels using only verified actual exporters/labels. Each unsupported database must remain explicitly unavailable; no silent exporter install. Validate real data/no-data per supported fixture.

## Acceptance

- Use a verified, pinned Perses release and native plugin/format where applicable; do not assume Grafana UI APIs or dashboard JSON are Perses-compatible. Verify real provider signals and mark missing/unsupported coverage explicitly.
- Scope all access by actual Target/tenant permissions, fail closed on unknown ownership or missing authorization, and keep secrets out of logs, manifests and audit. Optional visualization must not force new application capabilities or mandatory services.
- Preserve independent Prometheus, Loki and Tempo backend ownership; remove only owned resources. Deliver PostgreSQL/MongoDB panels only when verified compatible metrics and permissions exist.
- For alerting, define the real rule evaluator and notification owner in the approved contract. Do not claim native Perses alerting/routing parity without evidence, nor enable external notifications by default.

## Required checks

Record exact candidate SHA and focused tests by name. Route every changed test through an existing CI check/native gate with trigger and actual execution; no skipped/faked native proof. Require isolated Docker and rootless Podman only when runtime risk requires them; no blanket full matrix. Produce deterministic negative/authorization/ownership tests as appropriate.

## Dependencies and handoff

Prerequisites are encoded in `depends_on`. One worker per card/branch/PR, no concurrent writes to shared files. review worker/Owner-delegated Maintainer reviews and merges only after real checks; no independent-review claim. Archive Console/Node Connector repos are excluded. No implementation or release has occurred.

Supersedes [t-20261113-r28-grafana-dashboard-databases](t-20261113-r28-grafana-dashboard-databases.md) under the [Owner decision](../decisions/2026-11-14-perses-replaces-grafana-v0428.md).

Independent read-only review of PR #1597 / 0428-076 (2026-11-19): draft/dirty, stale base, 23 commits/31 files including selection work outside scope; only draft feedback ran and workflow-dispatch validation failed at ORAS setup. Found Tempo service.name mismatch, unresolved Prometheus dashboard variables, Loki query label mismatch and unsorted aggregate JSON map. See [review evidence](../evidence/r28-welle4-2026-11-19/codex-review-wave/1597-0428-076-independent-review.md).

The candidate branch originally carried 23 commits / 419 files against develop, of which only two commits (2e5f87037 feat + 7c4db737f fix, 10 files) belonged to this card; the rest belonged to 0428-075 and 0428-080, whose content had already landed on develop through other PRs/squash merges. The branch was reduced to the card-owned commits and rebased onto the current develop tip; the diff settled to 13 files, all within the card write-set, with no foreign commits.

Review round 1 (exact head 12a6e7a46e85) returned REQUEST CHANGES: the native-format acceptance was not met because the tests round-tripped candidate-defined structs instead of asserting the Perses v0.55.1 native shape in `internal/metrics/perses_dashboards.go`. Review round 2 (exact head 37d3960001dc) returned REQUEST CHANGES: F1 database availability ignored the resolved target (`perses_dashboards.go:348-377,431-445`; `app_perses_cli_test.go:493-527` tested the global map), F2 golden files contained unresolved placeholders (`:173-180,:223-240`). Both were corrected on the native-shape lane.

#1597 MERGED to develop c928a627 (https://github.com/mcpdev80/baseharbor/commit/c928a6273, PR #1597 head 09435191a). Observability/Perses content green (run 45061740551). One blocking review finding (the promqlparser-tagged test runs in no hosted CI) was accepted past the merge; the residual is delivered as a separate follow-up card/PR (`go test -tags promqlparser` in the packages shard `scripts/pr-go-unit-shard.py`, scripts/** dependency-free). No silent loss: finding-to-card routing satisfied.
