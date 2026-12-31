# 0705-001 — implement availability

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.7.x · **Iteration:** Unassigned

## Goal

Realize v0.6 availability guarantees on Kubernetes without requiring cluster-wide privileges that a namespace-only user normally does not have.

## Requirements and scope

**Original title:** Kubernetes: implement availability guarantees

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Principle

```text
requested portable guarantee
        ↓
available deployment/platform facts
        ↓
runtime realization
        ↓
verification confidence
```

BaseHarbor must distinguish:

- satisfied;
- unsupported;
- unverifiable with current permissions/platform facts.

Do not silently convert `unverifiable` to success.

### Realization

Use Kubernetes primitives only as runtime implementation details, for example where required:

- replicas;
- topology spread;
- anti-affinity;
- PDB;
- rollout strategy.

These remain outside portable application intent.

### Namespace-only challenge

A namespace-only user may not be allowed to list Nodes or inspect cluster topology.

Therefore BaseHarbor must not make cluster-wide topology discovery mandatory for normal deployment.

For guarantees requiring cluster facts:

1. use platform-provided deployment facts/policy if available;
2. use namespaced observable evidence where sufficient;
3. otherwise report the specific guarantee as unverifiable/unsupported.

Example:

```text
requested: host failure tolerance
node visibility: unavailable
platform topology assertion: none

result:
  guarantee not verifiable
  deployment blocked if guarantee is required
```

### No fake HA

Multiple replicas do not prove node/failure-domain redundancy.

BaseHarbor must not claim host/failure-domain tolerance without sufficient evidence.

### Runtime vs capability providers

Capability-provider HA remains independent from workload runtime HA.

An external managed PostgreSQL provider may satisfy its own guarantee even when workload topology cannot be fully verified.

### Kubernetes primitive limitations

Kubernetes primitives are evidence/mechanisms, not guarantees by themselves.

In particular:

- a PodDisruptionBudget governs voluntary disruptions; it does not prove workload availability against node or zone failure;
- replica count does not prove failure-domain separation;
- topology constraints only contribute to a guarantee when the required topology information and resulting placement can be verified;
- rollout strategy does not by itself prove service continuity.

BaseHarbor verification must evaluate the requested portable guarantee, not merely the presence of these objects.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.7.x](../releases/v0.7.x.md) (v0.7.5)
- **Depends on:** [core-102](core-102-kubernetes-namespace-scoped-runtime-foundation.md), [core-304](core-304-kubernetes-security-identity-networking.md), [core-306](core-306-kubernetes-namespaced-persistent-storage.md), [core-307](core-307-kubernetes-stateful-workloads.md), [t-20261017-release-0-7-5-updates](t-20261017-release-0-7-5-updates.md)
- **Required by:** [core-309](core-309-tests-kubernetes-restricted-permissions.md), [core-310](core-310-acceptance-compose-to-kubernetes-portability.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#308](https://github.com/mcpdev80/baseharbor/issues/308)

### Dependencies and file ownership

- Depends on core-102, core-304, core-306, core-307. Satisfied (closed in v0.4.21): #103, #301, #302, #303.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — v0.6 guarantees map to Kubernetes without changing portable intent.
- [ ] AC-002 — Namespace-only operation remains supported.
- [ ] AC-003 — Node/cluster-wide read is not required unless needed to verify a requested guarantee.
- [ ] AC-004 — Missing topology visibility becomes explicit unverifiable/unsupported state.
- [ ] AC-005 — Required unverifiable guarantees fail closed before mutation.
- [ ] AC-006 — Multiple replicas alone never prove host/failure-domain tolerance.
- [ ] AC-007 — Runtime and capability-provider guarantees remain independent.
- [ ] AC-008 — CLI/JSON/MCP expose the same guarantee state.
- [ ] AC-009 — Validation follows `docs/DEVELOPMENT_GUIDELINES.md`.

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
id: "core-308"
card_number: "0705-001"
project: "baseharbor"
card_short_title: "implement availability"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.7.x"
version: "v0.7.5"
parent: "v0.7.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-102","core-304","core-306","core-307","t-20261017-release-0-7-5-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#308","uri":"https://github.com/mcpdev80/baseharbor/issues/308"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-102, core-304, core-306, core-307, t-20261017-release-0-7-5-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-308","card_number":"0705-001","card_short_title":"implement availability","areas":["kubernetes"],"type":"feature","release":"v0.7.x","version":"v0.7.5","parent":"v0.7.x","owner":"","kanban_lane":"planned","kanban_summary":"Realize v0.6 availability guarantees on Kubernetes without requiring cluster-wide privileges that a namespace-only user normally…","kanban_status":"planned","kanban_title":"0705-001 · implement availability","depends_on":["core-102","core-304","core-306","core-307","t-20261017-release-0-7-5-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#308"],"source_updated":"2026-10-15T16:53:20Z","labels":["kind/feature","area/kubernetes","area/availability"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"f6cb37b4d3260db9b3a69a931b0e9de73819f1a2247e81f99645e033bad2b719"}
-->
