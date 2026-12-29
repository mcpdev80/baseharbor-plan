---
id: t-20261224-r30-otlp-native-tls
card_number: "0430-015"
card_short_title: "OTLP native TLS boundary"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: "mcpdev80"
kanban_status: active
kanban_lane: active
kanban_summary: Use native TLS for eligible OTLP ingress without dropping producer authentication or supported protocol/route behavior.
kanban_title: 0430-015 · OTLP native TLS boundary
priority: high
depends_on: [t-20261229-r30-trusted-native-backend-telemetry-families]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2283"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r30-otlp-native-tls · OTLP native TLS boundary #task #release/v0-4-30 #status/active #view/active #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2283](https://github.com/mcpdev80/baseharbor/pull/2283)  
    **Needs:** [t-20261229-r30-trusted-native-backend-telemetry-families](t-20261229-r30-trusted-native-backend-telemetry-families.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** [t-20261229-r30-trusted-native-backend-telemetry-families](t-20261229-r30-trusted-native-backend-telemetry-families.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2283](https://github.com/mcpdev80/baseharbor/pull/2283)  
**Source:** 
<!-- /generated:links -->

## Goal

Use native TLS for eligible OTLP ingress without dropping producer authentication or supported protocol/route behavior.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/telemetry/otlp.go, realization.go and OTLP-specific test/projection code; internal/application telemetry binding only if exact endpoint parity requires it; no Loki/Tempo/Prometheus rewrite or new protocol.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Preserve supported HTTP/gRPC protocols, authenticated producer, verified CA/SAN and rotation; wrong trust/unauthorized producer rejected, ingestion/query continuity and HA behavior proven; keep proxy if it supplies missing admission/endpoint functionality.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- otlp_test.go, otlp_integration_test.go, otlp_ha_runtime_integration_test.go, pki_reload_test.go; focused existing telemetry Docker/rootless Podman provider checks.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
