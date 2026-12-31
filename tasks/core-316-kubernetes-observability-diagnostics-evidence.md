# 0803-001 — add observability, diagnostics

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.8.x · **Iteration:** Unassigned

## Goal

Complete Kubernetes observability and diagnostic behavior so BaseHarbor can explain application/runtime health without requiring raw Kubernetes tooling for normal operation.

## Requirements and scope

**Original title:** Kubernetes: add observability, diagnostics and evidence

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Semantic observability

BaseHarbor must expose the same portable categories:

- status/health;
- readiness/verification;
- logs where supported;
- metrics;
- traces/OTLP;
- provider diagnostics;
- drift/conflict;
- audit/evidence.

Kubernetes resources/events are implementation evidence, not the user-facing semantic model.

### Namespaced diagnostics

Normal diagnostics must work with namespace-only permissions.

Optional access to Events or broader cluster data may enrich diagnostics but must not be mandatory for the basic lifecycle.

When data cannot be read because of permissions:

- report diagnostic visibility as limited;
- do not turn limited diagnostics into application failure;
- do not request broader rights silently.

### Observability provider placement

Metrics/logs/traces must preserve:

```text
application
shared
external
```

where supported.

BaseHarbor must not force a Kubernetes-local Prometheus/Loki/Tempo stack when the deployment uses platform or external observability.

### Evidence

Evidence must distinguish:

- desired;
- applied;
- observed;
- verified;
- unsupported/unverifiable;
- platform/admission mutation;
- provider state.

Keep audit/evidence separate from telemetry.

### Developer/agent experience

`baha status`, `doctor` and machine/MCP diagnostics should answer the useful BaseHarbor question first and include Kubernetes detail only as drill-down evidence.

### Existing observability mechanisms

Prefer consuming/reusing existing platform or provider observability when it satisfies the BaseHarbor contract instead of deploying a duplicate BaseHarbor-owned monitoring stack.

Prometheus, Loki, Tempo, platform monitoring or future ecosystem integrations remain provider realizations, not portable application semantics.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.8.x](../releases/v0.8.x.md) (v0.8.3)
- **Depends on:** [core-313](core-313-kubernetes-complete-app-lifecycle.md), [core-314](core-314-kubernetes-capabilities-provider-placement.md), [t-20261017-release-0-8-3-updates](t-20261017-release-0-8-3-updates.md)
- **Required by:** [core-318](core-318-kubernetes-cli-agent-developer-parity.md), [core-319](core-319-kubernetes-production-hardening-conformance.md), [core-320](core-320-acceptance-complete-kubernetes-support.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#316](https://github.com/mcpdev80/baseharbor/issues/316)

### Dependencies and file ownership

- Depends on core-313, core-314.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Normal Kubernetes diagnostics work with namespace-only permissions.
- [ ] AC-002 — Optional Event/cluster visibility enriches but does not gate the lifecycle.
- [ ] AC-003 — Metrics/logs/traces preserve provider-placement semantics.
- [ ] AC-004 — BaseHarbor does not force its own monitoring stack.
- [ ] AC-005 — Desired/applied/observed/verified states remain distinct.
- [ ] AC-006 — Admission mutations and SSA conflicts are represented accurately.
- [ ] AC-007 — Audit/evidence remains separate from telemetry.
- [ ] AC-008 — CLI/JSON/MCP expose equivalent diagnostic truth.
- [ ] AC-009 — Documentation follows `docs/DEVELOPMENT_GUIDELINES.md`.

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
id: "core-316"
card_number: "0803-001"
project: "baseharbor"
card_short_title: "add observability, diagnostics"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.8.x"
version: "v0.8.3"
parent: "v0.8.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-313","core-314","t-20261017-release-0-8-3-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#316","uri":"https://github.com/mcpdev80/baseharbor/issues/316"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-313, core-314, t-20261017-release-0-8-3-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-316","card_number":"0803-001","card_short_title":"add observability, diagnostics","areas":["kubernetes"],"type":"feature","release":"v0.8.x","version":"v0.8.3","parent":"v0.8.x","owner":"","kanban_lane":"planned","kanban_summary":"Complete Kubernetes observability and diagnostic behavior so BaseHarbor can explain application/runtime health without requiring…","kanban_status":"planned","kanban_title":"0803-001 · add observability, diagnostics","depends_on":["core-313","core-314","t-20261017-release-0-8-3-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#316"],"source_updated":"2026-10-15T16:52:42Z","labels":["kind/feature","area/evidence","area/observability","area/kubernetes"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"211b015810e58865d42bc4a005fb1a9235c3fca6a285ff3230b0d9e165ea3eb1"}
-->
