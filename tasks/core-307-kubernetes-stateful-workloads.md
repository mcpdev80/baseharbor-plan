# 0704-001 — support stateful workloads

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.7.x · **Iteration:** Unassigned

## Goal

Add namespaced Kubernetes stateful workload primitives where a real runtime/capability-provider path requires them, without moving database/product semantics into BaseHarbor Core.

## Requirements and scope

**Original title:** Kubernetes: support stateful workloads

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Scope

Support, where genuinely needed:

- StatefulSet;
- stable runtime identity;
- namespaced PVC association;
- readiness/recovery observation;
- safe rollout/update behavior;
- ownership/drift/repair;
- lifecycle-safe destroy.

### Namespace-only

Stateful support must work with namespaced permissions when required platform resources are pre-provisioned.

No cluster-admin dependency may be introduced simply because a workload is stateful.

### Capability-provider boundary

Runtime primitives and capability semantics remain separate.

BaseHarbor Runtime must not implement database replication, leader election or product-specific HA.

Valid future providers may use:

- plain StatefulSet;
- external managed service;
- provider/operator CRD;
- another implementation.

Provider-specific CRDs remain provider/runtime implementation details, not portable app fields.

### Finalizers / deletion

Deletion success requires observed completion/retention according to policy.

BaseHarbor must not remove foreign finalizers just to force destroy success.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.7.x](../releases/v0.7.x.md) (v0.7.4)
- **Depends on:** [core-102](core-102-kubernetes-namespace-scoped-runtime-foundation.md), [core-306](core-306-kubernetes-namespaced-persistent-storage.md), [t-20261017-release-0-7-4-updates](t-20261017-release-0-7-4-updates.md)
- **Required by:** [core-308](core-308-kubernetes-availability-guarantees.md), [core-309](core-309-tests-kubernetes-restricted-permissions.md), [core-310](core-310-acceptance-compose-to-kubernetes-portability.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#307](https://github.com/mcpdev80/baseharbor/issues/307)

### Dependencies and file ownership

- Depends on core-102, core-306.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Stateful runtime support remains namespaced where possible.
- [ ] AC-002 — Capability-provider semantics remain separate from runtime primitives.
- [ ] AC-003 — Stateful identity/storage survive expected reconcile/update flows.
- [ ] AC-004 — Foreign finalizers/ownership are respected.
- [ ] AC-005 — No product-specific HA logic enters BaseHarbor Core.
- [ ] AC-006 — CLI/JSON/MCP expose the same semantic state.
- [ ] AC-007 — Validation follows `docs/DEVELOPMENT_GUIDELINES.md`.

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
id: "core-307"
card_number: "0704-001"
project: "baseharbor"
card_short_title: "support stateful workloads"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.7.x"
version: "v0.7.4"
parent: "v0.7.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-102","core-306","t-20261017-release-0-7-4-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#307","uri":"https://github.com/mcpdev80/baseharbor/issues/307"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-102, core-306, t-20261017-release-0-7-4-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-307","card_number":"0704-001","card_short_title":"support stateful workloads","areas":["kubernetes"],"type":"feature","release":"v0.7.x","version":"v0.7.4","parent":"v0.7.x","owner":"","kanban_lane":"planned","kanban_summary":"Add namespaced Kubernetes stateful workload primitives where a real runtime/capability-provider path requires them, without…","kanban_status":"planned","kanban_title":"0704-001 · support stateful workloads","depends_on":["core-102","core-306","t-20261017-release-0-7-4-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#307"],"source_updated":"2026-10-15T16:53:26Z","labels":["kind/feature","area/runtime","area/kubernetes","area/storage"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"5f7820b42f2da1d066bf90b7eecbd27b7b46e51027770d4de54355f5e8aeb0af"}
-->
