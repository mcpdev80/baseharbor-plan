---
id: t-20261229-r31-prometheus-scrape-peer-isolation
card_number: "0431-010"
card_short_title: "Prometheus scrape-peer access"
type: task
areas: [security]
release: v0.4.31
version: ""
parent: v0.4.31
owner: ""
kanban_status: planned
priority: high
depends_on: [t-20261017-release-0-4-31-updates, t-20261224-r30-prometheus-native-tls]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: "0431-010 · Prometheus scrape-peer access"
---

- [ ] t-20261229-r31-prometheus-scrape-peer-isolation · Prometheus scrape-peer isolation #task #release/v0-4-31 #status/planned #view/waiting #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-31-updates](t-20261017-release-0-4-31-updates.md), [t-20261224-r30-prometheus-native-tls](t-20261224-r30-prometheus-native-tls.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.31](../releases/v0.4.31.md)  
**Depends on:** [t-20261017-release-0-4-31-updates](t-20261017-release-0-4-31-updates.md), [t-20261224-r30-prometheus-native-tls](t-20261224-r30-prometheus-native-tls.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Prevent an ordinary application or provider scrape peer from bypassing the published Prometheus mTLS consumer and administration boundary through a direct HTTPS connection to a provider member. This is a separate, pre-freeze security defect, not a change to the scope or readiness of 0430-014.

## Observed boundary

The existing Prometheus-specific Compose renderer places each member on the private access network and on registered application/provider scrape networks. A designated scrape-source workload therefore shares network connectivity with a member. The member TLS policy currently authenticates the server but does not require client authentication; the published mTLS gateway controls a different network path. Source inspection at the v0.4.30 reconciliation identified a credible direct member query and read-only status/configuration/flags access path. Confirm it with a disposable native fixture before claiming any exploitability or correction. The published endpoint and lifecycle administration protection belong to 0430-014; do not reinterpret that evidence as global member isolation.

## Scope

Use existing Prometheus-specific provider/member realization, service-access, PKI and network contracts. Reproduce the actual path and choose the smallest enforceable correction retaining the intended scrape direction. No new infrastructure, generic renderer redesign, portable fields, public API, provider change, or unrelated product work.

## Acceptance

- A normal registered application/provider scrape peer without authorized consumer or administration identity cannot bypass the published boundary through member HTTPS to read queries, status configuration or flags, or execute lifecycle administration. Verify unauthorized and authorized paths using the actual rendered native topology.
- Authorized gateway query and legitimate internal reconciliation remain functional. Preserve CA/SAN verification and rotation, per-application scraping and segregation, shared/single/HA topology, safe application unregister and ownership-scoped cleanup. Document remaining trust boundaries accurately.
- Run named positive and negative regression tests on both native Docker and rootless Podman/Quadlet at the exact candidate SHA; no skipped required execution, no production probing. Record test IDs, real execution results and preserved ownership, including exact hosted check/run links.

## Test binding

Existing selected native observability gates for Docker and rootless Podman. Register any necessary acceptance test mapping/trigger in the same scoped product PR using the trusted gate catalog, without a new pipeline or blanket matrix. Require actual named RUN/PASS and genuine cleanup evidence before acceptance.
