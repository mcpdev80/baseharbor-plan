# demo-24 — BaseHarbor-managed exposure is

**Status:** planned / backlog · **Priority:** normal · **Release:** Unassigned · **Iteration:** Unassigned

## Goal

`baha up` of the demo yields an HTTPS application endpoint automatically, with the certificate issued through BaseHarbor's managed PKI flow. Rule: anything created, started, exposed or mediated by `baha` is secure by default. No release assignment in the source (triage).

## Requirements and scope

**Original title:** Demo: BaseHarbor-managed exposure is HTTPS by default via managed PKI

### Scope

- Flow: BaseHarbor/OpenBao managed PKI → issue the server certificate → materialize cert + key into protected runtime state → mount/inject through a BaseHarbor-owned override → demo serves HTTPS.
- No committed private keys or developer-generated certificates; the repository `compose.yaml` stays unchanged.
- The demo consumes the canonical BaseHarbor TLS bindings (`TLS_CERT_FILE`, `TLS_KEY_FILE`), not a demo-only interface. A dev/local BaseHarbor-managed private CA is acceptable, but issuance goes through the platform PKI flow.
- Standalone non-BaseHarbor mode may stay usable; the BaseHarbor path never silently downgrades to HTTP.

## Dependencies

### Original published links

- **State:** backlog
- **Release:** [triage](../releases/triage.md)
- **Depends on:** none
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor-demo#24](https://github.com/mcpdev80/baseharbor-demo/issues/24)

### Dependencies and file ownership

- **Blocked on Core:** BaseHarbor itself must automatically issue and mount the application certificate for the managed exposure (documented as deferred in 2026-09). Verify this historical gap against current BaseHarbor source and current exact-source Demo receipts first. Keep the original secure-default acceptance; do not postpone an existing defect to v0.4.30 merely because [core-902](../epics/core-902-native-tls-justified-proxies.md) optimizes native TLS. Release assignment remains triage until the actual remaining gap is established; this does not block planning migration.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — BaseHarbor-managed demo exposure is HTTPS by default.
- [ ] AC-002 — The demo app can start TLS from BaseHarbor-provided certificate/key bindings.
- [ ] AC-003 — Certificate issuance comes from the managed BaseHarbor/OpenBao PKI flow.
- [ ] AC-004 — No private key or static certificate is committed to the demo repository.
- [ ] AC-005 — Repository `compose.yaml` is not modified to adopt BaseHarbor TLS.
- [ ] AC-006 — BaseHarbor-owned workload overrides provide the required TLS bindings.
- [ ] AC-007 — Health and metrics remain reachable over the HTTPS application exposure.
- [ ] AC-008 — Demo UI developer links use HTTPS.
- [ ] AC-009 — The BaseHarbor path never silently downgrades to HTTP.
- [ ] AC-010 — Acceptance tests fail if a `baha`-managed demo exposure is plain HTTP.

## Tests and verification

### Required checks

- Demo acceptance against a pinned BaseHarbor candidate that issues and mounts the certificate.

## Implementation and evidence

### Handoff

- 2026-09-22: demo-side support delivered in baseharbor-demo#25 (consumes `TLS_CERT_FILE`/`TLS_KEY_FILE`, serves HTTPS, fails closed when BaseHarbor runtime identity is present but TLS bindings are missing). Keep open until BaseHarbor issues/injects the managed certificate and end-to-end acceptance proves the HTTPS exposure.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "demo-24"
card_number: "demo-24"
project: "baseharbor"
card_short_title: "BaseHarbor-managed exposure is"
type: "task"
areas: ["demo"]
iteration: null
card_kind: "planning"
release: null
version: null
parent: null
owner: null
kanban_status: "planned"
kanban_lane: "backlog"
priority: "normal"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor-demo#24","uri":"https://github.com/mcpdev80/baseharbor-demo/issues/24"}]
early: false
blocker: null
wait_reason: null
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"demo-24","areas":["demo"],"type":"task","release":"triage","version":"","parent":"","owner":"","kanban_lane":"backlog","kanban_summary":"baha up of the demo yields an HTTPS application endpoint automatically, with the certificate issued through BaseHarbor's managed…","kanban_status":"backlog","kanban_title":"Demo: BaseHarbor-managed exposure is HTTPS by default via managed PKI","depends_on":[],"repos":["mcpdev80/baseharbor-demo","mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor-demo#24"],"source_updated":"2026-09-22T23:35:17Z","labels":[],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"2d0fb70c081a91ffa559779705d1a0c23bfc6bb06b40cbcfa68abbb23200afac"}
-->
