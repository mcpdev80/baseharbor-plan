---
id: t-20261114-r28-perses-contract-seam
card_number: "0428-075"
card_short_title: "Define Perses Prov seam"
type: task
areas: [observability]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Specify optional Perses management/visualization through the existing provider and authorization boundaries; never falsely…
kanban_title: 0428-075 · Define Perses Prov seam
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1575]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/6bb7a3b457796a16b06b112ae3997e00fa83a4b4/evidence/r28-welle1-2026-11-14/perses-contract-seam/round-1.md", "https://github.com/mcpdev80/baseharbor-plan/blob/6bb7a3b457796a16b06b112ae3997e00fa83a4b4/evidence/r28-welle1-2026-11-14/perses-contract-seam/round-2.md", "https://github.com/mcpdev80/baseharbor-plan/blob/6bb7a3b457796a16b06b112ae3997e00fa83a4b4/evidence/r28-welle1-2026-11-14/perses-contract-seam/round-3.md", "https://github.com/mcpdev80/baseharbor/pull/1575", "https://github.com/mcpdev80/baseharbor-plan/blob/a55fcefd18d340fd3e3632412cfc9b88f0bd4af8/evidence/r28-welle3-2026-11-16/perses-seam/merge-1.md"]
---

- [x] t-20261114-r28-perses-contract-seam · Define Perses provider seam #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/observability #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1575](https://github.com/mcpdev80/baseharbor/pull/1575)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/6bb7a3b457796a16b06b112ae3997e00fa83a4b4/evidence/r28-welle1-2026-11-14/perses-contract-seam/round-1.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/6bb7a3b457796a16b06b112ae3997e00fa83a4b4/evidence/r28-welle1-2026-11-14/perses-contract-seam/round-2.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/6bb7a3b457796a16b06b112ae3997e00fa83a4b4/evidence/r28-welle1-2026-11-14/perses-contract-seam/round-3.md), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1575), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/a55fcefd18d340fd3e3632412cfc9b88f0bd4af8/evidence/r28-welle3-2026-11-16/perses-seam/merge-1.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261114-r28-perses-dashboard-selection](t-20261114-r28-perses-dashboard-selection.md), [t-20261114-r28-perses-datasources](t-20261114-r28-perses-datasources.md), [t-20261114-r28-perses-lifecycle](t-20261114-r28-perses-lifecycle.md), [t-20261114-r28-perses-loki-source](t-20261114-r28-perses-loki-source.md), [t-20261114-r28-perses-runtime](t-20261114-r28-perses-runtime.md), [t-20261114-r28-perses-secure-access](t-20261114-r28-perses-secure-access.md), [t-20261114-r28-perses-tempo-source](t-20261114-r28-perses-tempo-source.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1575](https://github.com/mcpdev80/baseharbor/pull/1575)  
**Source:** 
<!-- /generated:links -->

## Goal

Specify optional Perses management/visualization through the existing provider and authorization boundaries; never falsely declare metrics/logs/traces application capabilities. Pin version, container/plugins and supported provisioning/upgrade/security contract.

## Scope and file ownership

Review Core provider registry, management UI, service-access policies and Perses upstream docs; no container lifecycle implementation. Inspect the current Core source before implementing; use existing provider/capability, ownership, TLS and lifecycle contracts. Coordinate shared registry, CLI, CI and generated docs with their owners. Preserve unrelated work.

## Verified starting points and bounded implementation

All referenced paths exist at Core `cd77e20e`; fetch actual current `develop` and recheck behavior before editing. Do not treat this static reference as a runtime proof.

- [internal/capability/integration_contract.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/capability/integration_contract.go)
- [internal/capability/reference.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/capability/reference.go)
- [internal/application/provider_registry.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/application/provider_registry.go)
- [docs/spec/provider-contract-v1.md](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/docs/spec/provider-contract-v1.md)
- [internal/capability/domain.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/capability/domain.go)
- [internal/capability/service.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/capability/service.go)
- [internal/provider/builtin/catalog.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/provider/builtin/catalog.go)
- [internal/provider/authoring/descriptor.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/provider/authoring/descriptor.go)
- [internal/metrics/management_ui.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/metrics/management_ui.go)
- [internal/application/management_ui.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/application/management_ui.go)
- [internal/providerui/application.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/internal/providerui/application.go)
- [cmd/baha/app_dev_routing.go](https://github.com/mcpdev80/baseharbor/blob/cd77e20e107d7f29020c167ae143eaf1e6598b40/cmd/baha/app_dev_routing.go)

Decide a concrete provider-owned optional management-tool representation compatible with existing Provider Contract v1 and catalog/registry distinction. `IntegrationDescriptor.Validate` requires a real capability/specification: do not fake metrics/logs/traces implementation or silently replace Prometheus management UI. Name accepted interfaces, scopes, ownership, lifecycle, auth and versioned data source contracts. Any necessary extension needs a reviewed contract before downstream changes.

## Acceptance

- Use a verified, pinned Perses release and native plugin/format where applicable; do not assume Grafana UI APIs or dashboard JSON are Perses-compatible. Verify real provider signals and mark missing/unsupported coverage explicitly.
- Scope all access by actual Target/tenant permissions, fail closed on unknown ownership or missing authorization, and keep secrets out of logs, manifests and audit. Optional visualization must not force new application capabilities or mandatory services.
- Preserve independent Prometheus, Loki and Tempo backend ownership; remove only owned resources. Specify optional Perses management/visualization through the existing provider and authorization boundaries; never falsely declare metrics/logs/traces application capabilities. Pin version, container/plugins and supported provisioning/upgrade/security contract.
- For alerting, define the real rule evaluator and notification owner in the approved contract. Do not claim native Perses alerting/routing parity without evidence, nor enable external notifications by default.

## Required checks

- **New Perses contract tests required:** Add dedicated provider registration/discovery, descriptor/spec validation, optional/disabled capability, version compatibility, tenant authorization, ownership, error-path and security regression tests; update impacted existing provider tests. Legacy green provider tests alone do not cover the new Perses feature.
- **CI mapping required:** Register each new Perses test in the existing package/test mapping and CI selectors/gates. Evaluate and update `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, `REQUIRED_CLIENT_TESTS` or package equivalent and affected workflow triggers with the CI owner. Include the new contract coverage in applicable release qualification.
- **Blocking proof:** Record candidate PR SHA -> named new and modified tests -> actual mapped CI gate -> triggering event/paths -> successful run. Demonstrate positive path selection and no silent omission for stacked or ready-for-review PRs. Coordinate CI changes with reserved file owners, and use native Docker/rootless Podman checks where runtime risk applies.


Record exact candidate SHA and focused tests by name. Route every changed test through an existing CI check/native gate with trigger and actual execution; no skipped/faked native proof. Require isolated Docker and rootless Podman only when runtime risk requires them; no blanket full matrix. Produce deterministic negative/authorization/ownership tests as appropriate.

## Dependencies and handoff

Prerequisites are encoded in `depends_on`. One worker per card/branch/PR, no concurrent writes to shared files. review worker/Owner-delegated Maintainer reviews and merges only after real checks; no independent-review claim. Archive Console/Node Connector repos are excluded. No implementation or release has occurred.

Supersedes [t-20261113-r28-grafana-contract-seam](t-20261113-r28-grafana-contract-seam.md) under the [Owner decision](../decisions/2026-11-14-perses-replaces-grafana-v0428.md).

Coordinator review-r1: REQUEST_CHANGES (act-luna-1575-r1.md @ b14a483e) — korrekturrunde laeuft

r2 auf Coordinator-recipe: head cb4367f347, exact-head ci dispatcht

r2 head cb4367f347 (ancestry ok), exact-head ci dispatcht

test

r2 head cb4367f347; exact-head ci = nach rate-reset (owner-/coord-dispatch)

exact-head rot: manifest_parse 821>800 zeilen + stale contract test — r3 laeuft

r3 head 293e0e05ac0, exact-head CI SUCCESS (43768376429) — Coordinator r3 laeuft

r4 head 492b8e8f994, exact-head CI SUCCESS 43771897861 — Coordinator r4 laeuft

r4 head 492b8e8f994 SUCCESS-run 43771897861

REVIEW-R4 APPROVE exakt 492b8e8f994 (act-luna-1575-r4.md) — bleibt review bis merge (frost; resolution=accepted erst mit close)

review->active: content-befund 6940077478 (fail-closed + verlustfreie serialisierung offen), korrektur-runde auf lane d4b113c7; kein merge von 87b28725

REVIEW APPROVE at 9fc771859415fa44145720ff5079851943b2c020; exact-head run 44029539129 SUCCESS; owner-authorized head-guarded squash merge verified as 4bab986dc65ae2bdbc6696328026d86fc2c57f9e. Evidence and CI cost note published in merge-1.md.

Accepted and closed after PR #1575 merge 4bab986dc65ae2bdbc6696328026d86fc2c57f9e; exact-head evidence, review verdict, cost note, and post-merge remote witness are in merge-1.md.
