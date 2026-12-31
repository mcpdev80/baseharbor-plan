# 0702-001 — provide HTTP access through

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.7.x · **Iteration:** Unassigned

## Goal

Realize portable BaseHarbor HTTP exposure on Kubernetes while allowing namespace-only BaseHarbor users to consume a platform-owned Gateway.

## Requirements and scope

**Original title:** Kubernetes: provide HTTP access through Gateway API

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Architecture

```text
Platform
  -> GatewayClass
  -> shared Gateway

Application namespace
  -> BaseHarbor-owned HTTPRoute
  -> Service
```

Gateway/GatewayClass are platform-owned by default.

BaseHarbor in namespace-only mode must not need permission to create or mutate them.

### Route realization

Map `exposure.http/v1` to:

- HTTPRoute;
- Service backend;
- portable hostname/path/TLS intent already defined by BaseHarbor.

No vendor/controller annotations in portable application intent.

### Cross-namespace rules

Cross-namespace references are explicit trust relationships.

Where Gateway API requires target-side authorization such as ReferenceGrant:

- BaseHarbor must not create authorization objects in namespaces it does not own;
- platform/provider owner supplies the grant;
- BaseHarbor verifies whether the reference is accepted.

### Verification

Do not treat HTTPRoute creation as success.

Verify relevant status conditions and actual application reachability where feasible.

If platform Gateway policy rejects the route, produce an actionable BaseHarbor error rather than trying to mutate platform-owned Gateway resources.

### Namespace-only requirements

BaseHarbor must operate with only namespaced rights to its own route/service resources.

Cluster-wide GatewayClass listing must not be mandatory if the deployment config identifies the platform Gateway directly.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.7.x](../releases/v0.7.x.md) (v0.7.2)
- **Depends on:** [core-102](core-102-kubernetes-namespace-scoped-runtime-foundation.md), [core-304](core-304-kubernetes-security-identity-networking.md), [t-20261017-release-0-7-2-updates](t-20261017-release-0-7-2-updates.md)
- **Required by:** [core-309](core-309-tests-kubernetes-restricted-permissions.md), [core-310](core-310-acceptance-compose-to-kubernetes-portability.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#305](https://github.com/mcpdev80/baseharbor/issues/305)

### Dependencies and file ownership

- Depends on core-102, core-304.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Namespace-only BaseHarbor can bind to a pre-provisioned shared Gateway.
- [ ] AC-002 — Gateway/GatewayClass remain platform-owned.
- [ ] AC-003 — Cross-namespace authorization is explicit and owner-controlled.
- [ ] AC-004 — HTTPRoute acceptance/resolution is verified.
- [ ] AC-005 — No vendor-specific exposure details leak into portable intent.
- [ ] AC-006 — Missing platform permission blocks only exposure.
- [ ] AC-007 — CLI/JSON/MCP expose the same exposure state.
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
id: "core-305"
card_number: "0702-001"
project: "baseharbor"
card_short_title: "provide HTTP access through"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.7.x"
version: "v0.7.2"
parent: "v0.7.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-102","core-304","t-20261017-release-0-7-2-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#305","uri":"https://github.com/mcpdev80/baseharbor/issues/305"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-102, core-304, t-20261017-release-0-7-2-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-305","card_number":"0702-001","card_short_title":"provide HTTP access through","areas":["kubernetes"],"type":"feature","release":"v0.7.x","version":"v0.7.2","parent":"v0.7.x","owner":"","kanban_lane":"planned","kanban_summary":"Realize portable BaseHarbor HTTP exposure on Kubernetes while allowing namespace-only BaseHarbor users to consume a…","kanban_status":"planned","kanban_title":"0702-001 · provide HTTP access through","depends_on":["core-102","core-304","t-20261017-release-0-7-2-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#305"],"source_updated":"2026-10-15T16:53:38Z","labels":["kind/feature","area/kubernetes","area/networking"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"f05e0863e1fc392d1748c57fbcc14d696d780cd6bf7f1e139df083e46c6312bb"}
-->
