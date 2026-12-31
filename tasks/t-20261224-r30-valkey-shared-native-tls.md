# 0430-009 — Shared Valkey native TLS

**Status:** planned / waiting · **Priority:** high · **Release:** v0.4.30 · **Iteration:** Unassigned

## Goal

Remove redundant single shared-Valkey TLS proxy only where native TLS and stable shared bindings are sufficient; retain distinct HA routing.

## Requirements and scope

**Original title:** Shared Valkey native TLS

### Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/application/shared_backends_management.go, shared_core_valkey.go, shared Valkey registration/ACL rendering and strictly shared Valkey regions; reuse accepted app TLS evidence/material helper 008, do not redesign shared inventory or touch RabbitMQ.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.4.30](../releases/v0.4.30.md)
- **Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)
- **Depends on:** [t-20261224-r30-valkey-app-native-tls](t-20261224-r30-valkey-app-native-tls.md)
- **Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)
- **Owner:** unassigned
- **Priority:** high
- **PRs:** none
- **Source:**

### Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Two consumers with distinct ACL credentials retain stable TLS endpoints and trust, unauthorized tenant denied; owner registration, retained data and last-consumer retire unaffected; rotation and recovery work; HA primary routing retained if required.
- [ ] AC-002 — Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Tests and verification

### Required checks

- Extend shared_valkey_integration_test.go, shared_core_valkey_acl_test.go, shared_valkey_registration_test.go; targeted shared-Valkey Docker/rootless Podman and unaffected HA regression.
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
id: "t-20261224-r30-valkey-shared-native-tls"
card_number: "0430-009"
project: "baseharbor"
card_short_title: "Shared Valkey native TLS"
type: "task"
areas: ["security"]
iteration: null
card_kind: "product"
release: "v0.4.30"
version: null
parent: "core-902"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "high"
depends_on: ["t-20261224-r30-valkey-app-native-tls"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: t-20261224-r30-valkey-app-native-tls"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261224-r30-valkey-shared-native-tls","card_number":"0430-009","card_short_title":"Shared Valkey native TLS","type":"task","areas":["security"],"release":"v0.4.30","version":"","parent":"core-902","owner":"","kanban_status":"planned","kanban_lane":"planned","kanban_summary":"Remove redundant single shared-Valkey TLS proxy only where native TLS and stable shared bindings are sufficient; retain distinct…","kanban_title":"0430-009 · Shared Valkey native TLS","priority":"high","depends_on":["t-20261224-r30-valkey-app-native-tls"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":[],"blocker":"","wait_reason":"","resolution":"","evidence":[]},"legacy.source-sha256":"36af541bf20e1fda95a767e6b4241ece303eab91ceabf8f5366c647a986c758f"}
-->
