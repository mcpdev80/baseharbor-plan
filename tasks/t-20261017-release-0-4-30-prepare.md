# 0430-002 — complete ecosystem readiness

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.4.30 · **Iteration:** Unassigned

## Goal

Finish every prerequisite for complete-ecosystem pre-release readiness.

## Requirements and scope

**Original title:** v0.4.30 · Pre-release: complete ecosystem readiness and candidate preparation

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.4.30](../releases/v0.4.30.md) (v0.4.30)
- **Depends on:** [t-20261017-release-0-4-30-updates](t-20261017-release-0-4-30-updates.md), [t-20261224-r30-connector-stream-bounds](t-20261224-r30-connector-stream-bounds.md), [t-20261224-r30-control-plane-api-resource-bounds](t-20261224-r30-control-plane-api-resource-bounds.md), [t-20261224-r30-keycloak-login-abuse](t-20261224-r30-keycloak-login-abuse.md), [t-20261224-r30-keycloak-native-tls](t-20261224-r30-keycloak-native-tls.md), [t-20261224-r30-loki-access-protection](t-20261224-r30-loki-access-protection.md), [t-20261224-r30-management-openbao-single-tls](t-20261224-r30-management-openbao-single-tls.md), [t-20261224-r30-management-postgres-single-tls](t-20261224-r30-management-postgres-single-tls.md), [t-20261224-r30-native-tls-rule](t-20261224-r30-native-tls-rule.md), [t-20261224-r30-otlp-native-tls](t-20261224-r30-otlp-native-tls.md), [t-20261224-r30-prometheus-native-tls](t-20261224-r30-prometheus-native-tls.md), [t-20261224-r30-rabbitmq-native-tls](t-20261224-r30-rabbitmq-native-tls.md), [t-20261224-r30-service-http-bounds](t-20261224-r30-service-http-bounds.md), [t-20261224-r30-surface-threat-owner-matrix](t-20261224-r30-surface-threat-owner-matrix.md), [t-20261224-r30-target-gateway-abuse-trust](t-20261224-r30-target-gateway-abuse-trust.md), [t-20261224-r30-target-gateway-boundary](t-20261224-r30-target-gateway-boundary.md), [t-20261224-r30-tempo-access-protection](t-20261224-r30-tempo-access-protection.md), [t-20261224-r30-valkey-app-native-tls](t-20261224-r30-valkey-app-native-tls.md), [t-20261224-r30-valkey-shared-native-tls](t-20261224-r30-valkey-shared-native-tls.md), [t-20261227-r30-openbao-upgrade-recovery](t-20261227-r30-openbao-upgrade-recovery.md), [t-20261229-r30-selected-go-test-evidence](t-20261229-r30-selected-go-test-evidence.md), [t-20261229-r30-trusted-native-backend-telemetry-families](t-20261229-r30-trusted-native-backend-telemetry-families.md), [t-20261229-r30-trusted-valkey-native-test-family](t-20261229-r30-trusted-valkey-native-test-family.md)
- **Required by:** [t-20261017-release-0-4-30-qualify](t-20261017-release-0-4-30-qualify.md)
- **Owner:** unassigned
- **Priority:** normal
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- [ ] AC-002 — Require accepted 0430-007 through 0430-024 (and any later mandatory scope cards) before admission. Reconcile actual selected proxy exceptions, attack-boundary evidence and exact affected runtime/consumer tests; verify release-note/epic criteria. Accepted cards alone do not prove release readiness; inspect deferred or waived test debts explicitly.
- [ ] AC-003 — Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor, Demo, Console and Node Connector compatibility; real supported developer journeys, auth/mTLS and cleanup tests.
- [ ] AC-004 — Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- [ ] AC-005 — Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- [ ] AC-006 — Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Tests and verification

### Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Implementation and evidence

### Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-release-0-4-30-prepare"
card_number: "0430-002"
project: "baseharbor"
card_short_title: "complete ecosystem readiness"
type: "gate"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.30"
version: "v0.4.30"
parent: "v0.4.30"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["t-20261017-release-0-4-30-updates","t-20261224-r30-connector-stream-bounds","t-20261224-r30-control-plane-api-resource-bounds","t-20261224-r30-keycloak-login-abuse","t-20261224-r30-keycloak-native-tls","t-20261224-r30-loki-access-protection","t-20261224-r30-management-openbao-single-tls","t-20261224-r30-management-postgres-single-tls","t-20261224-r30-native-tls-rule","t-20261224-r30-otlp-native-tls","t-20261224-r30-prometheus-native-tls","t-20261224-r30-rabbitmq-native-tls","t-20261224-r30-service-http-bounds","t-20261224-r30-surface-threat-owner-matrix","t-20261224-r30-target-gateway-abuse-trust","t-20261224-r30-target-gateway-boundary","t-20261224-r30-tempo-access-protection","t-20261224-r30-valkey-app-native-tls","t-20261224-r30-valkey-shared-native-tls","t-20261227-r30-openbao-upgrade-recovery","t-20261229-r30-selected-go-test-evidence","t-20261229-r30-trusted-native-backend-telemetry-families","t-20261229-r30-trusted-valkey-native-test-family"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-console","display_name":"mcpdev80/baseharbor-console"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-node-connector","display_name":"mcpdev80/baseharbor-node-connector"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: t-20261224-r30-connector-stream-bounds, t-20261224-r30-keycloak-login-abuse, t-20261224-r30-management-openbao-single-tls, t-20261224-r30-management-postgres-single-tls, t-20261224-r30-otlp-native-tls, t-20261224-r30-rabbitmq-native-tls, t-20261224-r30-target-gateway-abuse-trust, t-20261224-r30-valkey-app-native-tls, t-20261224-r30-valkey-shared-native-tls, t-20261227-r30-openbao-upgrade-recovery"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-30-prepare","card_number":"0430-002","card_short_title":"complete ecosystem readiness","type":"acceptance","areas":["release"],"release":"v0.4.30","version":"v0.4.30","release_stage":"prepare","parent":"v0.4.30","owner":"","kanban_lane":"planned","kanban_summary":"Finish every prerequisite for complete-ecosystem pre-release readiness.","kanban_status":"planned","kanban_title":"0430-002 · complete ecosystem readiness","priority":"normal","depends_on":["t-20261017-release-0-4-30-updates","t-20261224-r30-connector-stream-bounds","t-20261224-r30-control-plane-api-resource-bounds","t-20261224-r30-keycloak-login-abuse","t-20261224-r30-keycloak-native-tls","t-20261224-r30-loki-access-protection","t-20261224-r30-management-openbao-single-tls","t-20261224-r30-management-postgres-single-tls","t-20261224-r30-native-tls-rule","t-20261224-r30-otlp-native-tls","t-20261224-r30-prometheus-native-tls","t-20261224-r30-rabbitmq-native-tls","t-20261224-r30-service-http-bounds","t-20261224-r30-surface-threat-owner-matrix","t-20261224-r30-target-gateway-abuse-trust","t-20261224-r30-target-gateway-boundary","t-20261224-r30-tempo-access-protection","t-20261224-r30-valkey-app-native-tls","t-20261224-r30-valkey-shared-native-tls","t-20261227-r30-openbao-upgrade-recovery","t-20261229-r30-selected-go-test-evidence","t-20261229-r30-trusted-native-backend-telemetry-families","t-20261229-r30-trusted-valkey-native-test-family"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo","mcpdev80/baseharbor-console","mcpdev80/baseharbor-node-connector"],"prs":[],"sources":[],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"9de63e9aa33fbc7d1c99fd5c7ca061977e0c72608b944c97c97d01b3cc90b0cc"}
-->
