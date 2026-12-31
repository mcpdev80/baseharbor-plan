# 0430-015 — OTLP native TLS boundary

**Status:** review / review · **Priority:** high · **Release:** v0.4.30 · **Iteration:** Unassigned

## Goal

Use native TLS for eligible OTLP ingress without dropping producer authentication or supported protocol/route behavior.

## Requirements and scope

**Original title:** OTLP native TLS boundary

### Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/telemetry/otlp.go, realization.go and OTLP-specific test/projection code; internal/application telemetry binding only if exact endpoint parity requires it; no Loki/Tempo/Prometheus rewrite or new protocol.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Dependencies

### Original published links

- **State:** review
- **Release:** [v0.4.30](../releases/v0.4.30.md)
- **Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)
- **Depends on:** [t-20261229-r30-trusted-native-backend-telemetry-families](t-20261229-r30-trusted-native-backend-telemetry-families.md)
- **Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)
- **Owner:** mcpdev80
- **Priority:** high
- **PRs:** [baseharbor#2283](https://github.com/mcpdev80/baseharbor/pull/2283)
- **Source:**

### Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Preserve supported HTTP/gRPC protocols, authenticated producer, verified CA/SAN and rotation; wrong trust/unauthorized producer rejected, ingestion/query continuity and HA behavior proven; keep proxy if it supplies missing admission/endpoint functionality.
- [ ] AC-002 — Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Tests and verification

### Required checks

- otlp_test.go, otlp_integration_test.go, otlp_ha_runtime_integration_test.go, pki_reload_test.go; focused existing telemetry Docker/rootless Podman provider checks.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Implementation and evidence

### Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261224-r30-otlp-native-tls"
card_number: "0430-015"
project: "baseharbor"
card_short_title: "OTLP native TLS boundary"
type: "task"
areas: ["security"]
iteration: null
card_kind: "product"
release: "v0.4.30"
version: null
parent: "core-902"
owner: "mcpdev80"
kanban_status: "review"
kanban_lane: "review"
priority: "high"
depends_on: ["t-20261229-r30-trusted-native-backend-telemetry-families"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: [{"repository":{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},"id":"2283","kind":"pr","head_revision":null,"merge_revision":null,"uri":"https://github.com/mcpdev80/baseharbor/pull/2283"}]
sources: []
early: false
blocker: null
wait_reason: null
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261224-r30-otlp-native-tls","card_number":"0430-015","card_short_title":"OTLP native TLS boundary","type":"task","areas":["security"],"release":"v0.4.30","version":"","parent":"core-902","owner":"mcpdev80","kanban_status":"review","kanban_lane":"review","kanban_summary":"Use native TLS for eligible OTLP ingress without dropping producer authentication or supported protocol/route behavior.","kanban_title":"0430-015 · OTLP native TLS boundary","priority":"high","depends_on":["t-20261229-r30-trusted-native-backend-telemetry-families"],"repos":["mcpdev80/baseharbor"],"prs":["mcpdev80/baseharbor#2283"],"sources":[],"blocker":"","wait_reason":"","resolution":"","evidence":[]},"legacy.source-sha256":"4f51ed186689779684602129bac1a4cf9d1c8e163c4f46d69c256ab8d3951df7"}
-->
