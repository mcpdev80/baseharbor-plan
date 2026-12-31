# 0703-001 — implement namespaced

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.7.x · **Iteration:** Unassigned

## Goal

Realize BaseHarbor persistent-storage intent using namespaced PVC lifecycle while treating StorageClass/PV infrastructure as platform-owned.

## Requirements and scope

**Original title:** Kubernetes: implement namespaced persistent storage

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Architecture

```text
portable storage requirement
        ↓
deployment/runtime storage policy
        ↓
PVC in application namespace
        ↓
platform provisioner / StorageClass / PV
```

### Namespace-only model

BaseHarbor may create/manage PVCs in its namespace.

It must not require permission to create/manage:

- StorageClasses;
- PersistentVolumes;
- CSI drivers.

StorageClass names and cloud disk products remain deployment/runtime policy.

If no explicit storage policy is supplied, BaseHarbor may rely on platform defaults where safe.

Do not require `list storageclasses` simply to perform a valid default PVC request.

### Lifecycle

Support:

- plan/preflight;
- PVC create/update where safe;
- binding observation;
- mount realization;
- semantic storage verification;
- drift;
- retention/delete behavior;
- restore re-binding;
- ownership-safe destroy.

PVC existence alone is not verification.

### Admission/quota awareness

ResourceQuota, LimitRange and admission policy may reject or mutate workloads/PVCs.

BaseHarbor must surface those as platform-policy outcomes rather than attempting to override them.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.7.x](../releases/v0.7.x.md) (v0.7.3)
- **Depends on:** [core-102](core-102-kubernetes-namespace-scoped-runtime-foundation.md), [core-304](core-304-kubernetes-security-identity-networking.md), [t-20261017-release-0-7-3-updates](t-20261017-release-0-7-3-updates.md)
- **Required by:** [core-307](core-307-kubernetes-stateful-workloads.md), [core-308](core-308-kubernetes-availability-guarantees.md), [core-309](core-309-tests-kubernetes-restricted-permissions.md), [core-310](core-310-acceptance-compose-to-kubernetes-portability.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#306](https://github.com/mcpdev80/baseharbor/issues/306)

### Dependencies and file ownership

- Depends on core-102, core-304.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Namespaced PVC lifecycle works without StorageClass/PV admin permissions.
- [ ] AC-002 — Cluster storage infrastructure remains platform-owned.
- [ ] AC-003 — Default platform storage can be used without unnecessary cluster-wide discovery.
- [ ] AC-004 — Storage bind/mount is semantically verified.
- [ ] AC-005 — Retention/delete semantics are explicit and ownership-safe.
- [ ] AC-006 — Quota/admission failures are actionable.
- [ ] AC-007 — CLI/JSON/MCP expose the same storage state.
- [ ] AC-008 — Validation follows `docs/DEVELOPMENT_GUIDELINES.md`.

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
id: "core-306"
card_number: "0703-001"
project: "baseharbor"
card_short_title: "implement namespaced"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.7.x"
version: "v0.7.3"
parent: "v0.7.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-102","core-304","t-20261017-release-0-7-3-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#306","uri":"https://github.com/mcpdev80/baseharbor/issues/306"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-102, core-304, t-20261017-release-0-7-3-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-306","card_number":"0703-001","card_short_title":"implement namespaced","areas":["kubernetes"],"type":"feature","release":"v0.7.x","version":"v0.7.3","parent":"v0.7.x","owner":"","kanban_lane":"planned","kanban_summary":"Realize BaseHarbor persistent-storage intent using namespaced PVC lifecycle while treating StorageClass/PV infrastructure as…","kanban_status":"planned","kanban_title":"0703-001 · implement namespaced","depends_on":["core-102","core-304","t-20261017-release-0-7-3-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#306"],"source_updated":"2026-10-15T16:53:32Z","labels":["kind/feature","area/kubernetes","area/storage"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"b6336b9b4ef204496d454fe9a19d961b73b496a035b1842e3465840ccb1241a0"}
-->
