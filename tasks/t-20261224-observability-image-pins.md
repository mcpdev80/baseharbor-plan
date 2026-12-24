---
id: t-20261224-observability-image-pins
card_number: "0429-047"
card_short_title: "Update observability pins"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Update observability OCI image pins. The scoped change is compatible with the current release and passes the relevant trusted…
kanban_title: 0429-047 · Update observability pins
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2226"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2226"]
merge_heads: ["mcpdev80/baseharbor#2226@c86291c6aea8eef1f79a151ca934696fa0972a26"]
---

- [x] t-20261224-observability-image-pins · Update observability OCI image pins #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2226](https://github.com/mcpdev80/baseharbor/pull/2226)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2226)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2226](https://github.com/mcpdev80/baseharbor/pull/2226)  
**Source:** 
<!-- /generated:links -->

## Goal

Update observability OCI image pins. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Bump loki 3.7.8->3.7.11, alloy v1.19.2->v1.22.1, prometheus v3.14.0->v3.16.0, otel-collector-contrib 0.161.0->0.167.0, tempo 3.1.0->3.1.2 (+ tempo_test.go), redpanda v26.2.3->v26.3.2; exclude Perses v0.55.2.
- Allowed implementation paths: `internal/logs/driver.go`, `internal/metrics/prometheus.go`, `internal/telemetry/otlp.go`, `internal/traces/tempo.go`, `internal/traces/tempo_test.go`, `internal/traces/tempo_ha.go`.
- Out of scope: No Perses v0.55.2, OpenBao, other runtime/image changes, unverified major migrations or separate CI helper PR.

## Acceptance

- Trusted Plan resolves via trusted package fallback; affected Go package tests (logs, metrics, telemetry, traces) pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Verify actual pinned OCI images are available, compatible and pass affected logs, metrics, telemetry and traces Go package tests. Require Trusted Plan package routing and applicable selected native gates. No Perses or unapproved shared mappings.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
