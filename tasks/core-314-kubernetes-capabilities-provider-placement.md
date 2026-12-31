# 0801-001 — add capabilities and Prov

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.8.x · **Iteration:** Unassigned

## Goal

Make every existing BaseHarbor capability that is applicable to Kubernetes work through the same portable capability/provider model.

This release is about **semantic capability parity**, not installing every possible product into Kubernetes.

## Requirements and scope

**Original title:** Kubernetes: add capabilities and provider placement

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Required provider placement

For each applicable capability, preserve the generic placement model:

```text
application
shared
external
```

with optional sharing boundary for shared providers.

Runtime topology must not leak into portable application intent.

### Capability coverage

Review the complete current BaseHarbor capability catalog and classify every capability as:

- supported on Kubernetes;
- supported through external/shared provider only;
- not applicable to Kubernetes;
- intentionally deferred with a documented reason.

Applicable existing capability families include, where currently part of BaseHarbor:

- SQL;
- cache;
- object storage;
- secrets;
- metrics;
- logs;
- traces/OTLP;
- HTTP exposure;
- other already-shipped core capabilities.

Do not pull optional post-v0.5 ecosystem capabilities into this release merely to expand scope.

### Binding parity

For each supported capability validate:

```text
request
 -> provider resolution
 -> placement
 -> provision/reference
 -> secure binding
 -> observe
 -> verify
 -> drift/repair
 -> destroy
```

### Namespace-only / platform ownership

Shared or external providers may live outside the application namespace.

BaseHarbor must:

- consume them through explicit provider/binding contracts;
- respect cross-namespace/platform authorization boundaries;
- never require ownership of provider namespaces;
- never assume cluster-admin;
- preserve logical application-owned resources even when backing infrastructure is shared.

### No provider leakage

Portable intent remains product-neutral.

Examples such as CloudNativePG, managed SQL, MinIO-compatible S3, OpenBao, Prometheus or vendor services remain provider realizations, not application contract terms.

### Delivery-provider placement consistency

The canonical placement semantics:

```text
application
shared
external
```

also apply to Delivery Providers.

This does not merge provider responsibilities: Capability Providers and Delivery Providers remain distinct provider families, but they use consistent placement/ownership semantics.

An Argo CD, Flux or other GitOps implementation must not create a new product-specific placement model.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.8.x](../releases/v0.8.x.md) (v0.8.1)
- **Depends on:** [core-313](core-313-kubernetes-complete-app-lifecycle.md), [t-20261017-release-0-8-1-updates](t-20261017-release-0-8-1-updates.md)
- **Required by:** [core-315](core-315-kubernetes-backup-disaster-recovery.md), [core-316](core-316-kubernetes-observability-diagnostics-evidence.md), [core-317](core-317-kubernetes-updates-migration-recovery.md), [core-319](core-319-kubernetes-production-hardening-conformance.md), [core-320](core-320-acceptance-complete-kubernetes-support.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#314](https://github.com/mcpdev80/baseharbor/issues/314)

### Dependencies and file ownership

- Depends on core-313.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Every existing applicable core capability has an explicit Kubernetes support classification.
- [ ] AC-002 — Supported capabilities preserve application/shared/external placement semantics.
- [ ] AC-003 — Secure binding behavior is equivalent at the BaseHarbor semantic level.
- [ ] AC-004 — Shared/external providers do not require cluster-admin or foreign namespace ownership.
- [ ] AC-005 — Provider-specific implementation details stay outside portable intent.
- [ ] AC-006 — Unsupported/deferred capability paths are explicit rather than silently degraded.
- [ ] AC-007 — CLI/JSON/MCP report the same provider/binding state.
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
id: "core-314"
card_number: "0801-001"
project: "baseharbor"
card_short_title: "add capabilities and Prov"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.8.x"
version: "v0.8.1"
parent: "v0.8.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-313","t-20261017-release-0-8-1-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#314","uri":"https://github.com/mcpdev80/baseharbor/issues/314"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-313, t-20261017-release-0-8-1-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-314","card_number":"0801-001","card_short_title":"add capabilities and Prov","areas":["kubernetes"],"type":"feature","release":"v0.8.x","version":"v0.8.1","parent":"v0.8.x","owner":"","kanban_lane":"planned","kanban_summary":"Make every existing BaseHarbor capability that is applicable to Kubernetes work through the same portable capability/provider…","kanban_status":"planned","kanban_title":"0801-001 · add capabilities and Prov","depends_on":["core-313","t-20261017-release-0-8-1-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#314"],"source_updated":"2026-10-15T16:52:54Z","labels":["kind/feature","area/providers","area/kubernetes"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"f383f5a3cd318367e624e4d21b0fb6b8f699cc25062b271be001f81b84da7746"}
-->
