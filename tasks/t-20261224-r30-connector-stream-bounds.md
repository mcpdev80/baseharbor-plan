# 0430-023 — Connector stream bounds

**Status:** active / active · **Priority:** high · **Release:** v0.4.30 · **Iteration:** Unassigned

## Goal

Qualify and close gaps in core-side authenticated Connector transport admission/stream limits without adding exposed listener paths.

## Requirements and scope

**Original title:** Connector transport admission and stream bounds

### Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/controlplaneruntime/connector_transport.go and connector_config_test.go/connector_owner_route_test.go, existing connectivityrelay transport where exact Connector path requires it. No change common HTTP server options (022) or companion repo code; companion main source 0e16bd1a is outbound/target-access, not an assumed inbound public server.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Dependencies

### Original published links

- **State:** active
- **Release:** [v0.4.30](../releases/v0.4.30.md)
- **Parent:** [core-903](../epics/core-903-attack-protection-ddos-boundaries.md)
- **Depends on:** none
- **Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)
- **Owner:** mcpdev80
- **Priority:** high
- **PRs:** [baseharbor#2288](https://github.com/mcpdev80/baseharbor/pull/2288)
- **Source:**

### Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Verify actual bind/mTLS identity, wrong connector/tenant/route denied, bounded handshake/concurrent stream/idle and cancellation under small disposable tests; legitimate reconnect/active stream preserved; exact limits and redacted rejection reason. No public admin exposure.
- [ ] AC-002 — Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Tests and verification

### Required checks

- Existing connector ownership/config tests, connectivityrelay tests and new TestConnectorTransportResourceBoundary; current node-connector contract tests and release integration on exact companion main SHA, no companion PR unless a distinct proven task is first planned.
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
id: "t-20261224-r30-connector-stream-bounds"
card_number: "0430-023"
project: "baseharbor"
card_short_title: "Connector stream bounds"
type: "task"
areas: ["security"]
iteration: null
card_kind: "product"
release: "v0.4.30"
version: null
parent: "core-903"
owner: "mcpdev80"
kanban_status: "active"
kanban_lane: "active"
priority: "high"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: [{"repository":{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},"id":"2288","kind":"pr","head_revision":null,"merge_revision":null,"uri":"https://github.com/mcpdev80/baseharbor/pull/2288"}]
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
extensions: {"legacy.baseharbor":{"id":"t-20261224-r30-connector-stream-bounds","card_number":"0430-023","card_short_title":"Connector stream bounds","type":"task","areas":["security"],"release":"v0.4.30","version":"","parent":"core-903","owner":"mcpdev80","kanban_status":"active","kanban_lane":"active","kanban_summary":"Qualify and close gaps in core-side authenticated Connector transport admission/stream limits without adding exposed listener…","kanban_title":"0430-023 · Connector stream bounds","priority":"high","depends_on":[],"repos":["mcpdev80/baseharbor"],"prs":["mcpdev80/baseharbor#2288"],"sources":[],"blocker":"","wait_reason":"","resolution":"","evidence":[]},"legacy.source-sha256":"a1d3f76258e682eb533a697e3c0443257a1f6122ff7794f267405cb668eae43d"}
-->
