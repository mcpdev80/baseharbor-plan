---
id: t-20261224-r30-prometheus-native-tls
card_number: "0430-014"
card_short_title: "Prometheus native TLS boundary"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Simplify redundant Prometheus access TLS proxy only with equivalent authentication, query endpoints and topology."
kanban_title: 0430-014 · Prometheus native TLS boundary
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2290"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2290"]
merge_heads: ["mcpdev80/baseharbor#2290@4995388979e0db3d075105aa1f19d67a5c226936"]
---

- [x] t-20261224-r30-prometheus-native-tls · Prometheus native TLS boundary #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2290](https://github.com/mcpdev80/baseharbor/pull/2290)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2290)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261229-r31-prometheus-scrape-peer-isolation](t-20261229-r31-prometheus-scrape-peer-isolation.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2290](https://github.com/mcpdev80/baseharbor/pull/2290)  
**Source:** 
<!-- /generated:links -->

## Goal

Simplify redundant Prometheus access TLS proxy only with equivalent authentication, query endpoints and topology.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/metrics/prometheus_files.go, Prometheus-specific realization/projection/test files; do not edit shared HTTP renderer, Perses datasource/provider generic logic, Loki, Tempo or OTLP.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Native verified TLS and same consumer scrape/query URL, CA/SAN and rotation; unauthenticated or wrong CA rejected; admin interfaces not exposed; retain gateway when access auth/HA/fixed endpoint requires it. Existing shared and HA topology survives.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- Existing internal/metrics Prometheus single/HA runtime and conformance tests; add exact TestPrometheusTLSAccessBoundary, targeted metrics Docker/rootless Podman and existing Perses consumer check.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
