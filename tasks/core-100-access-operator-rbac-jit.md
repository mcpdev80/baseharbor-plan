# core-100 — operator RBAC and just-in-time

**Status:** planned / backlog · **Priority:** normal · **Release:** Unassigned · **Iteration:** Unassigned

## Goal

Add a managed identity and authorization layer for non-local environments, especially production, without turning BaseHarbor into its own password-based identity provider.

BaseHarbor authenticates users through OIDC-compatible identity providers, maps identities to roles/policies and supports just-in-time elevation for sensitive production actions.

## Requirements and scope

**Original title:** Access: operator RBAC and just-in-time access

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

> **Roadmap placement (updated for v0.4.17)**
>
> This is a **post-v0.5 advanced operator-governance track**. The minimal operator-authentication foundation moved into #363 / v0.4.17 so test/prod are not anonymously operable before the v0.5 contract freeze.
>
> v0.4.17 owns standards-compliant OIDC login, Authorization Code + PKCE/native-client flow, short-lived reusable local sessions, target/environment-aware enforcement, dev trusted-local mode and operator attribution in Audit/Evidence.
>
> This issue starts **after authentication** and owns advanced authorization/governance: role/delegation models, JIT elevation, approvals, break-glass, separation of duties, access recertification and privileged-access governance.

This issue builds on the local developer action model from v0.3 and the portable application/environment separation from v0.4. It must not block the earlier Compose-focused releases.

### Product principle

Authentication answers: Who are you?

Authorization answers: What are you allowed to do?

Environment policy answers: Under which conditions may this action happen here and now?

These concerns remain separate.

### Authentication foundation

The basic authentication flow is delivered by #363 / v0.4.17:

```text
baha login
  -> browser + Authorization Code + PKCE (or another standards-compliant native-client flow)
  -> OIDC provider
  -> short-lived reusable local operator session
```

This issue consumes the authenticated operator principal and adds advanced authorization/governance. It must not introduce a second login/session implementation.

### Authorization / roles

Support mappings such as developer, operator, admin and auditor. Role meaning is evaluated together with environment and action policy rather than hard-coded globally.

### JIT / breakglass production access

Sensitive production actions may require authenticated identity, permitted role, reason/purpose, bounded duration, MFA where configured, optional approval and complete audit trail.

The user-facing action names established earlier should remain stable. Example:

```text
baha app psql
  -> local dev: direct
  -> managed prod: policy + elevation + temporary access
```

Where technically possible, BaseHarbor and the selected secrets/database provider should issue temporary credentials rather than reveal persistent credentials.

### Non-goals

- do not require login for trusted local development
- do not make Keycloak or any specific IdP part of the Application Contract
- do not introduce Kubernetes/OpenShift solely to implement identity; runtime-provider work is separate

## Dependencies

### Original published links

- **State:** backlog
- **Release:** [backlog](../releases/backlog.md)
- **Parent:** [core-209](../epics/core-209-future-capabilities-integrations.md)
- **Depends on:** none
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#100](https://github.com/mcpdev80/baseharbor/issues/100)

### Dependencies and file ownership

- Unscheduled (`status/backlog`). Referenced source issues: none.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — consume the standards-compliant authenticated operator principal/session delivered by #363
- [ ] AC-002 — define identity -> role/group mapping model
- [ ] AC-003 — integrate identity with the shared BaseHarbor action-policy model
- [ ] AC-004 — support JIT/elevated access requests with bounded lifetime
- [ ] AC-005 — support reason/purpose capture and audit IDs
- [ ] AC-006 — leave extension points for MFA and approval workflows
- [ ] AC-007 — use dynamic/temporary credentials where providers support them
- [ ] AC-008 — make persistent secret reveal a separate more-privileged action
- [ ] AC-009 — document advanced authorization/governance layered on top of the #363 local-trust/managed-authentication modes
- [ ] AC-010 — add security tests for revoked authorization, denied actions, elevation expiry and governance controls

## Tests and verification

### Required checks

- To be defined when scheduled.

## Implementation and evidence

### Handoff

- Not scheduled.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "core-100"
card_number: "core-100"
project: "baseharbor"
card_short_title: "operator RBAC and just-in-time"
type: "feature"
areas: ["security"]
iteration: null
card_kind: "product"
release: null
version: null
parent: "core-209"
owner: null
kanban_status: "planned"
kanban_lane: "backlog"
priority: "normal"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#100","uri":"https://github.com/mcpdev80/baseharbor/issues/100"}]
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
extensions: {"legacy.baseharbor":{"id":"core-100","areas":["security"],"type":"feature","release":"backlog","version":"","parent":"core-209","owner":"","kanban_lane":"backlog","kanban_summary":"Add a managed identity and authorization layer for non-local environments, especially production, without turning BaseHarbor…","kanban_status":"backlog","kanban_title":"Access: operator RBAC and just-in-time access","depends_on":[],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#100"],"source_updated":"2026-10-15T16:54:56Z","labels":["kind/feature","area/security","area/identity","status/backlog"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"d5062c3098c7bd27c8f5ea2372cfc3e34c3d64a972bf3ed13ea5c5aa323ac3a2"}
-->
