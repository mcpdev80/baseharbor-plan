# 0802-001 — verify backup and disaster

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.8.x · **Iteration:** Unassigned

## Goal

Bring BaseHarbor backup/restore semantics to Kubernetes with real recovery verification.

A snapshot/object existing is not a successful BaseHarbor backup or restore.

## Requirements and scope

**Original title:** Kubernetes: verify backup and disaster recovery

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Lifecycle

```text
plan backup
 -> preflight
 -> capture required state/data
 -> record ownership/compatibility metadata
 -> verify backup

restore
 -> preflight compatibility/target
 -> restore data/state
 -> rebind
 -> reconcile workload/provider state
 -> restart/recover where required
 -> semantic verification
```

### Scope

Apply the existing BaseHarbor backup/restore model to Kubernetes-owned state and supported capability providers.

Cover where applicable:

- application state required for reconstruction;
- persistent storage/provider data;
- binding metadata;
- provider/version compatibility metadata;
- target/runtime ownership metadata;
- retained platform-owned resources;
- restore into the same or another valid Kubernetes deployment target where supported.

### Provider boundary

Backup implementation belongs to the capability/provider that owns the data semantics.

The Kubernetes Runtime must not pretend that copying Kubernetes manifests is equivalent to database/object-storage backup.

Potential mechanisms such as CSI snapshots are runtime/provider mechanisms only when they satisfy the BaseHarbor backup contract.

### Namespace-only

Backup/restore must work with namespace-only rights where the selected provider/platform mechanism allows it.

If a platform snapshot API or provider requires additional rights, preflight reports only that feature as unavailable.

### Safety

- restore never overwrites foreign-owned resources silently;
- target mismatch fails closed;
- platform-owned namespaces/Gateways/StorageClasses are not captured as BaseHarbor-owned application state;
- secrets remain secret-safe;
- restore success requires post-restore semantic verification.

### Reuse mature recovery mechanisms

BaseHarbor owns backup/restore orchestration, compatibility, ownership and semantic verification, but should not reimplement mature runtime data-movement or snapshot mechanisms merely to keep the implementation BaseHarbor-specific.

A provider/runtime implementation may use mechanisms such as provider-native backup, CSI snapshots, Velero, VolSync or other conforming tools when they satisfy the BaseHarbor backup contract.

Those products remain implementation details. Backup success is still defined by BaseHarbor recovery semantics and real restore verification.

### PKI / issuer parity requirement

Kubernetes backup/restore and runtime parity MUST consume the same provider-neutral issuer/trust lifecycle established before v0.5.

Kubernetes/OpenShift deployments must not depend on PKI material stored on the machine running `baha`.

Target model:

```text
baha CLI
  ↓
Kubernetes/OpenShift runtime adapter
  ↓
issuer provider in/for the cluster
  ├─ OpenBao PKI
  ├─ cert-manager-compatible issuer
  ├─ platform-native issuer
  └─ external enterprise PKI adapter
```

Certificate issuance, renewal, revocation, rotation and trust distribution must be realizable fully inside the cluster/platform boundary. Portable application intent and workload-facing bindings remain identical to the Compose/OpenBao path.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.8.x](../releases/v0.8.x.md) (v0.8.2)
- **Depends on:** [core-313](core-313-kubernetes-complete-app-lifecycle.md), [core-314](core-314-kubernetes-capabilities-provider-placement.md), [t-20261017-release-0-8-2-updates](t-20261017-release-0-8-2-updates.md)
- **Required by:** [core-317](core-317-kubernetes-updates-migration-recovery.md), [core-318](core-318-kubernetes-cli-agent-developer-parity.md), [core-319](core-319-kubernetes-production-hardening-conformance.md), [core-320](core-320-acceptance-complete-kubernetes-support.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#315](https://github.com/mcpdev80/baseharbor/issues/315)

### Dependencies and file ownership

- Depends on core-313, core-314.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Supported Kubernetes workloads/providers have real backup verification.
- [ ] AC-002 — Restore performs rebind/reconcile and semantic verification.
- [ ] AC-003 — Manifests/PVC existence alone are not accepted as backup/restore success.
- [ ] AC-004 — Provider-specific data backup remains provider-owned.
- [ ] AC-005 — Namespace-only operation remains possible where the chosen mechanism allows it.
- [ ] AC-006 — Foreign/platform ownership remains protected.
- [ ] AC-007 — CLI/JSON/MCP expose the same backup/restore state.
- [ ] AC-008 — Documentation follows `docs/DEVELOPMENT_GUIDELINES.md`.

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
id: "core-315"
card_number: "0802-001"
project: "baseharbor"
card_short_title: "verify backup and disaster"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.8.x"
version: "v0.8.2"
parent: "v0.8.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-313","core-314","t-20261017-release-0-8-2-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#315","uri":"https://github.com/mcpdev80/baseharbor/issues/315"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-313, core-314, t-20261017-release-0-8-2-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-315","card_number":"0802-001","card_short_title":"verify backup and disaster","areas":["kubernetes"],"type":"feature","release":"v0.8.x","version":"v0.8.2","parent":"v0.8.x","owner":"","kanban_lane":"planned","kanban_summary":"Bring BaseHarbor backup/restore semantics to Kubernetes with real recovery verification.","kanban_status":"planned","kanban_title":"0802-001 · verify backup and disaster","depends_on":["core-313","core-314","t-20261017-release-0-8-2-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#315"],"source_updated":"2026-10-15T16:52:48Z","labels":["kind/feature","area/recovery","area/kubernetes"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"079b4c6eedeb8ac94e9f17409bc1a07c55448aa692fe8a000a9a18aeac88c454"}
-->
