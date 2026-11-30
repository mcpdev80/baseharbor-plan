---
id: t-20261128-hunt48-refresh-public-api-ownership-map
card_number: "0428-345"
card_short_title: "refresh public API surface map"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-345 · refresh public API surface map
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: ["https://github.com/mcpdev80/baseharbor/blob/939dc6a9c3e49a0530309facbd9360aff9e22ea1/internal/metrics/perses_prometheus_datasource_runtime.go#L29", "https://github.com/mcpdev80/baseharbor/blob/939dc6a9c3e49a0530309facbd9360aff9e22ea1/internal/metrics/perses_prometheus_datasource_runtime.go#L145"]
---

- [x] t-20261128-hunt48-refresh-public-api-ownership-map · 0428 hunt H-V48: internal/api/api-old precedent gone, surface-ownership map stale #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/939dc6a9c3e49a0530309facbd9360aff9e22ea1/internal/metrics/perses_prometheus_datasource_runtime.go#L29), [proof 2](https://github.com/mcpdev80/baseharbor/blob/939dc6a9c3e49a0530309facbd9360aff9e22ea1/internal/metrics/perses_prometheus_datasource_runtime.go#L145)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

PO-Disposition 2026-11-30, Nachmessung auf develop 939dc6a9: H-V48-6 ist als BaseHarbor-API-Befund nicht tragfähig. Beide Treffer sind erklärende Verweise auf interne Pakete der gepinnten Perses-Version; Zeile 29 benennt sogar ausdrücklich den Upstream-Pfadwechsel internal/api/provisioning -> internal/cli/file. Sie belegen keinen veralteten BaseHarbor-Public-API-Eigentümer. Keine Produktänderung.
