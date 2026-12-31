# 0701-001 — implement security, identity

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.7.x · **Iteration:** Unassigned

## Goal

Realize BaseHarbor security, workload identity and network-isolation semantics on Kubernetes while preserving namespace-only operation.

## Requirements and scope

**Original title:** Kubernetes: implement security, identity and networking

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Identity separation

Three identities remain distinct:

```text
Platform/bootstrap identity
BaseHarbor operator identity
Application workload identity
```

The BaseHarbor operator identity must never be reused as the application ServiceAccount.

### Namespaced RBAC

The normal application lifecycle must work with Role/RoleBinding permissions inside the target namespace.

BaseHarbor must avoid requiring:

- ClusterRoleBinding;
- impersonate;
- escalate;
- bind;
- arbitrary service-account token minting;
- cluster-admin.

Any stronger permission requires an explicit demonstrated feature.

### Workload ServiceAccounts

Application ServiceAccounts are namespaced, app-scoped and least privilege.

Rules:

- workload SA != BaseHarbor operator identity;
- disable token automount where Kubernetes API access is not needed;
- do not expose arbitrary ServiceAccount selection in portable app intent;
- workload API access must be an explicit capability/need.

### Secret handling

Avoid broad secret privileges where possible.

BaseHarbor must not assume wildcard `get/list/watch secrets` is harmless.

Use the narrowest practical ownership/access path and preserve external secret-provider options.

Secret values never appear in:

- labels/annotations;
- events/evidence;
- status;
- logs;
- JSON/MCP output.

### Namespace as trust boundary

BaseHarbor must not claim strong tenant isolation between mutually untrusted workloads sharing one namespace.

Default architecture should prefer application/environment isolation by namespace when the platform permits it.

If a platform forces multiple applications into one namespace, BaseHarbor must describe reduced isolation honestly and avoid false guarantees.

### Network isolation

Normal model:

```text
deny by default
      ↓
allow only explicit capability/provider connectivity
```

Use namespaced NetworkPolicy where available.

Connectivity derives from BaseHarbor bindings, not developer-authored Kubernetes rules.

### Platform limitations

If required network isolation cannot be enforced because the cluster/CNI lacks the capability:

- fail only the affected security guarantee;
- do not silently claim isolation;
- do not require cluster-admin to "fix" it automatically.

### Shared-namespace network safety

A platform/external namespace may contain workloads not owned by the current BaseHarbor application.

Therefore BaseHarbor must never install a namespace-wide default-deny policy in a shared/platform-owned namespace unless it explicitly owns that policy boundary.

Normal shared-namespace realization must scope NetworkPolicies to BaseHarbor-owned application pods using stable selectors/identity.

Destroy/repair must not modify network policy for unrelated workloads.

### External endpoint limitation

Standard Kubernetes NetworkPolicy cannot generically express every hostname/FQDN-based external-provider egress requirement.

Therefore BaseHarbor must not claim that a portable external capability binding can always be enforced through standard NetworkPolicy.

For external/provider endpoints:

- use standard Kubernetes policy when the endpoint can be represented safely;
- use an explicitly declared platform/network capability when available;
- otherwise report the requested egress-isolation guarantee as unsupported or unverifiable;
- never resolve a hostname once and persist dynamic service IPs as if they were a stable security policy.

### RBAC creation boundary

Having namespaced application permissions does not imply BaseHarbor may create or change Role/RoleBinding objects.

Platform-provisioned operator RBAC is the normal model.

BaseHarbor creates application Roles/RoleBindings only when a demonstrated workload API-access requirement exists and the current identity is explicitly authorized to do so.

Failure to create optional workload RBAC must affect only that workload capability.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.7.x](../releases/v0.7.x.md) (v0.7.1)
- **Depends on:** [core-102](core-102-kubernetes-namespace-scoped-runtime-foundation.md), [t-20261017-release-0-7-1-updates](t-20261017-release-0-7-1-updates.md)
- **Required by:** [core-305](core-305-kubernetes-http-access-gateway-api.md), [core-306](core-306-kubernetes-namespaced-persistent-storage.md), [core-308](core-308-kubernetes-availability-guarantees.md), [core-309](core-309-tests-kubernetes-restricted-permissions.md), [core-310](core-310-acceptance-compose-to-kubernetes-portability.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#304](https://github.com/mcpdev80/baseharbor/issues/304)

### Dependencies and file ownership

- Depends on core-102.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Namespace-only Role/RoleBinding is sufficient for normal app lifecycle.
- [ ] AC-002 — BaseHarbor operator identity and workload ServiceAccount are distinct.
- [ ] AC-003 — Workloads without Kubernetes API needs receive no unnecessary token.
- [ ] AC-004 — No normal-path dependency on `bind`, `escalate`, or `impersonate`.
- [ ] AC-005 — Secret handling avoids unnecessary broad namespace-secret access.
- [ ] AC-006 — Namespace isolation limits are documented honestly.
- [ ] AC-007 — Default-deny + explicit binding connectivity works where supported.
- [ ] AC-008 — Unsupported isolation fails clearly without broadening privileges.
- [ ] AC-009 — CLI/JSON/MCP report the same security state.
- [ ] AC-010 — Validation follows `docs/DEVELOPMENT_GUIDELINES.md`.

## Tests and verification

### Required checks

- Economical validation per `docs/DEVELOPMENT_GUIDELINES.md`. The [standard pre-release gate](../releases/v0.5.x.md#standard-pre-release-gate) applies to this patch release.

## Implementation and evidence

### Handoff

- Not started (future release).

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "core-304"
card_number: "0701-001"
project: "baseharbor"
card_short_title: "implement security, identity"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.7.x"
version: "v0.7.1"
parent: "v0.7.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-102","t-20261017-release-0-7-1-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#304","uri":"https://github.com/mcpdev80/baseharbor/issues/304"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-102, t-20261017-release-0-7-1-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-304","card_number":"0701-001","card_short_title":"implement security, identity","areas":["kubernetes"],"type":"feature","release":"v0.7.x","version":"v0.7.1","parent":"v0.7.x","owner":"","kanban_lane":"planned","kanban_summary":"Realize BaseHarbor security, workload identity and network-isolation semantics on Kubernetes while preserving namespace-only…","kanban_status":"planned","kanban_title":"0701-001 · implement security, identity","depends_on":["core-102","t-20261017-release-0-7-1-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#304"],"source_updated":"2026-10-15T16:53:45Z","labels":["kind/feature","area/security","area/identity","area/kubernetes","area/networking"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"9f9b06b7a4cde4513b0117f92490fb0da27a2a862f6c0f2bae639cbb28683277"}
-->
