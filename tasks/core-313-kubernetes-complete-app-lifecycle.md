# 0800-001 — implement the complete app

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.8.x · **Iteration:** Unassigned

## Goal

Start the Kubernetes Complete phase by making the full BaseHarbor application lifecycle available on Kubernetes wherever the corresponding BaseHarbor lifecycle operation already exists.

v0.7 proves the Runtime Provider and Kubernetes primitives.

v0.8.0 starts closing the remaining product-level parity gap.

> **Kubernetes is now a first-class BaseHarbor runtime, not a special deployment mode.**

## Requirements and scope

**Original title:** Kubernetes: implement the complete app lifecycle

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Required lifecycle

For Kubernetes, support the same semantic application lifecycle as the BaseHarbor core where applicable:

```text
discover
inspect
init / adopt where supported
plan
preflight
apply / up
status
doctor
observe diagnostics
update
drift
repair
destroy
```

Later v0.8 releases complete backup/restore, capability breadth, observability and upgrade/recovery depth.

### Rules

- CLI/JSON/MCP use the same shared core/domain logic;
- no Kubernetes-only lifecycle vocabulary for the normal path;
- no raw `kubectl`/Helm/shell fallback for normal BaseHarbor operations;
- namespace-only remains the primary authorization profile;
- platform-owned target scopes remain protected;
- unsupported operations fail explicitly and narrowly;
- destructive operations preserve ownership/target-safety rules from v0.7.

### Init / adoption boundary

Where BaseHarbor supports initialization/adoption of an existing application/runtime state:

- do not claim ownership of foreign resources implicitly;
- distinguish discovered, adoptable and BaseHarbor-owned state;
- adoption must be explicit and preflighted;
- platform-owned namespace/Gateway/storage resources remain external/platform-owned.

### Developer experience

The same commands should remain meaningful across Compose and Kubernetes.

The user should not need a second Kubernetes-specific workflow just because the runtime changed.

### Operator-ready shared lifecycle boundary

Kubernetes lifecycle parity must be implemented in the shared BaseHarbor domain/lifecycle core, not in CLI handlers and not in a future Operator-specific implementation.

The architecture must support these control surfaces over the same semantics:

```text
baha CLI / JSON / MCP / HTTP API / future Operator
                    |
                    v
             shared lifecycle core
                    |
                    v
          Runtime + Delivery Providers
```

A future Kubernetes/OpenShift Operator is **not required for v0.8.0**, but this release must avoid architecture that would force lifecycle logic to be rewritten when one is added.

In particular:

- plan/preflight/apply/verify/status/doctor/drift/repair/update/destroy semantics live below presentation/control surfaces;
- lifecycle results and diagnostics remain typed and machine-readable;
- Kubernetes-native status/conditions may later map from the same shared result model;
- a future Operator must be able to reconcile through the same core rather than shelling out to `baha`;
- CRDs, if introduced later, are Kubernetes-facing adapters to BaseHarbor desired state, not a replacement portable application contract or a second domain authority.

### Delivery-mode lifecycle parity

Full lifecycle parity must work through the BaseHarbor lifecycle model regardless of who performs final runtime reconciliation.

After #325, Kubernetes lifecycle coverage includes:

- direct delivery through the Kubernetes Runtime;
- delegated delivery through a conforming Delivery Provider.

The user-facing lifecycle remains BaseHarbor-first in both cases. Delivery-provider-specific commands must not become required normal lifecycle steps.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.8.x](../releases/v0.8.x.md) (v0.8.0)
- **Depends on:** [core-310](core-310-acceptance-compose-to-kubernetes-portability.md), [core-325](core-325-delivery-delegated-deployment-gitops.md), [t-20261017-release-0-8-0-updates](t-20261017-release-0-8-0-updates.md)
- **Required by:** [core-314](core-314-kubernetes-capabilities-provider-placement.md), [core-315](core-315-kubernetes-backup-disaster-recovery.md), [core-316](core-316-kubernetes-observability-diagnostics-evidence.md), [core-317](core-317-kubernetes-updates-migration-recovery.md), [core-318](core-318-kubernetes-cli-agent-developer-parity.md), [core-319](core-319-kubernetes-production-hardening-conformance.md), [core-320](core-320-acceptance-complete-kubernetes-support.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#313](https://github.com/mcpdev80/baseharbor/issues/313)

### Dependencies and file ownership

- Depends on core-310, core-325.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Applicable Kubernetes lifecycle semantics live in reusable shared core services rather than CLI-specific code.
- [ ] AC-002 — Adding a future Kubernetes/OpenShift Operator would not require a second lifecycle implementation.
- [ ] AC-003 — Any future CRD can remain an adapter to the BaseHarbor core rather than becoming a competing application contract.
- [ ] AC-004 — Kubernetes supports the complete applicable application lifecycle listed above.
- [ ] AC-005 — Namespace-only credentials are sufficient for the normal lifecycle.
- [ ] AC-006 — Existing platform-owned target scopes remain protected.
- [ ] AC-007 — Init/adopt never silently steals ownership.
- [ ] AC-008 — Unsupported lifecycle operations are typed and actionable.
- [ ] AC-009 — CLI/JSON/MCP use the same underlying lifecycle behavior.
- [ ] AC-010 — No normal lifecycle requires raw kubectl/Helm/shell fallback.
- [ ] AC-011 — Documentation follows `docs/DEVELOPMENT_GUIDELINES.md`.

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
id: "core-313"
card_number: "0800-001"
project: "baseharbor"
card_short_title: "implement the complete app"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.8.x"
version: "v0.8.0"
parent: "v0.8.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-310","core-325","t-20261017-release-0-8-0-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#313","uri":"https://github.com/mcpdev80/baseharbor/issues/313"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-310, core-325, t-20261017-release-0-8-0-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-011":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-313","card_number":"0800-001","card_short_title":"implement the complete app","areas":["kubernetes"],"type":"feature","release":"v0.8.x","version":"v0.8.0","parent":"v0.8.x","owner":"","kanban_lane":"planned","kanban_summary":"Start the Kubernetes Complete phase by making the full BaseHarbor application lifecycle available on Kubernetes wherever the…","kanban_status":"planned","kanban_title":"0800-001 · implement the complete app","depends_on":["core-310","core-325","t-20261017-release-0-8-0-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#313"],"source_updated":"2026-10-15T16:53:00Z","labels":["kind/feature","area/runtime","area/kubernetes"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"2d92cabeafd80105ea684276eb38279eed83f5caad5097e4762f235668251aa6"}
-->
