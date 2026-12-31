# 0430-008 — App-local Valkey native TLS

**Status:** active / active · **Priority:** high · **Release:** v0.4.30 · **Iteration:** Unassigned

## Goal

Use native TLS for the eligible app-local single Valkey realization without changing consumer behavior or native ACL semantics.

## Requirements and scope

**Original title:** App-local Valkey native TLS

### Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/application/backend_tls.go Valkey-only app-local branch/helpers and Valkey projection/runtime files; internal/application/assets/valkey-image/Dockerfile only if proven necessary. Read shared and RabbitMQ paths; do not change them or HA primary routing. Preserve documented proxy if native cannot express a required capability.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Dependencies

### Original published links

- **State:** active
- **Release:** [v0.4.30](../releases/v0.4.30.md)
- **Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)
- **Depends on:** [t-20261229-r30-trusted-native-backend-telemetry-families](t-20261229-r30-trusted-native-backend-telemetry-families.md), [t-20261229-r30-trusted-valkey-native-test-family](t-20261229-r30-trusted-valkey-native-test-family.md)
- **Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261224-r30-rabbitmq-native-tls](t-20261224-r30-rabbitmq-native-tls.md), [t-20261224-r30-valkey-shared-native-tls](t-20261224-r30-valkey-shared-native-tls.md)
- **Owner:** mcpdev80
- **Priority:** high
- **PRs:** [baseharbor#2291](https://github.com/mcpdev80/baseharbor/pull/2291)
- **Source:**

### Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Equivalent encrypted authenticated connection at stable binding endpoints; valid CA/SAN and ACL, wrong CA/plaintext/foreign credential rejected, lifecycle rotation/reload and existing data restore continuity. Single Docker and rootless Podman evidenced. HA/external ownership unchanged.
- [ ] AC-002 — Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Tests and verification

### Required checks

- Extend existing internal/application/valkey_* tests and shared_backend_tls_lifecycle_test.go only its app-local Valkey cases; new exact TestAppLocalValkeyNativeTLSBoundary, prove native selected Docker/Podman backend lifecycle.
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
id: "t-20261224-r30-valkey-app-native-tls"
card_number: "0430-008"
project: "baseharbor"
card_short_title: "App-local Valkey native TLS"
type: "task"
areas: ["security"]
iteration: null
card_kind: "product"
release: "v0.4.30"
version: null
parent: "core-902"
owner: "mcpdev80"
kanban_status: "active"
kanban_lane: "active"
priority: "high"
depends_on: ["t-20261229-r30-trusted-native-backend-telemetry-families","t-20261229-r30-trusted-valkey-native-test-family"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: [{"repository":{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},"id":"2291","kind":"pr","head_revision":null,"merge_revision":null,"uri":"https://github.com/mcpdev80/baseharbor/pull/2291"}]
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
extensions: {"legacy.baseharbor":{"id":"t-20261224-r30-valkey-app-native-tls","card_number":"0430-008","card_short_title":"App-local Valkey native TLS","type":"task","areas":["security"],"release":"v0.4.30","version":"","parent":"core-902","owner":"mcpdev80","kanban_status":"active","kanban_lane":"active","kanban_summary":"Use native TLS for the eligible app-local single Valkey realization without changing consumer behavior or native ACL semantics.","kanban_title":"0430-008 · App-local Valkey native TLS","priority":"high","depends_on":["t-20261229-r30-trusted-native-backend-telemetry-families","t-20261229-r30-trusted-valkey-native-test-family"],"repos":["mcpdev80/baseharbor"],"prs":["mcpdev80/baseharbor#2291"],"sources":[],"blocker":"","wait_reason":"","resolution":"","evidence":[]},"legacy.source-sha256":"2041733bf473bd79865e4950a3e077c7b6c576f080dcde976d2af43bc28bed1b"}
-->
