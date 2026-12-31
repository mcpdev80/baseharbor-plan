# 0430-012 — Management OpenBao single TLS

**Status:** planned / waiting · **Priority:** high · **Release:** v0.4.30 · **Iteration:** Unassigned

## Goal

Remove unjustified single OpenBao proxy if the native TLS endpoint preserves API/bootstrap semantics.

## Requirements and scope

**Original title:** Management OpenBao single TLS

### Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/runtime/assets/compose-single.yaml OpenBao blocks only, existing OpenBao bootstrap and credential/openbao/client.go only for the endpoint binding; use accepted PostgreSQL initialization path 011. No HA proxy, storage format, signing or secret policy rewrite.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.4.30](../releases/v0.4.30.md)
- **Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)
- **Depends on:** [t-20261224-r30-management-postgres-single-tls](t-20261224-r30-management-postgres-single-tls.md)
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

- [ ] AC-001 — Verified TLS server identity, token/AppRole privilege boundaries and readiness; native endpoint stable, invalid CA/authorization rejected, initialization/unseal and restore with retained PostgreSQL data; HA proxy kept for demonstrated routing/continuity.
- [ ] AC-002 — Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Tests and verification

### Required checks

- Existing internal/credential/openbao/client_test.go and core bootstrap/runtime lifecycle checks; targeted OpenBao single Docker/rootless Podman secret/identity tests; no full matrix.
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
id: "t-20261224-r30-management-openbao-single-tls"
card_number: "0430-012"
project: "baseharbor"
card_short_title: "Management OpenBao single TLS"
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
depends_on: ["t-20261224-r30-management-postgres-single-tls"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: t-20261224-r30-management-postgres-single-tls"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261224-r30-management-openbao-single-tls","card_number":"0430-012","card_short_title":"Management OpenBao single TLS","type":"task","areas":["security"],"release":"v0.4.30","version":"","parent":"core-902","owner":"","kanban_status":"planned","kanban_lane":"planned","kanban_summary":"Remove unjustified single OpenBao proxy if the native TLS endpoint preserves API/bootstrap semantics.","kanban_title":"0430-012 · Management OpenBao single TLS","priority":"high","depends_on":["t-20261224-r30-management-postgres-single-tls"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":[],"blocker":"","wait_reason":"","resolution":"","evidence":[]},"legacy.source-sha256":"d8bb08c729d27688b6f1b89e897ed3fd59d3a76830d33bc3a259bba538739394"}
-->
