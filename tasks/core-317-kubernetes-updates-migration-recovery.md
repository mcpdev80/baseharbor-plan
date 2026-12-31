# 0804-001 — secure updates, migration and

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.8.x · **Iteration:** Unassigned

## Goal

Make application/provider updates and BaseHarbor state migrations safe and predictable on Kubernetes using the compatibility rules frozen in v0.5.

## Requirements and scope

**Original title:** Kubernetes: secure updates, migration and recovery

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Update model

```text
current observed state
 -> compatibility preflight
 -> recovery point where required
 -> plan
 -> apply/update
 -> reconcile
 -> verify
 -> READY or actionable recovery state
```

### Scope

Where supported by BaseHarbor today, cover:

- application image/config updates;
- runtime object changes;
- capability-provider updates;
- BaseHarbor deployment/runtime state migrations;
- binding migrations;
- safe replacement/recreation;
- recovery after partial failure;
- deprecation/canonical-writer behavior.

### Kubernetes-specific realization

Kubernetes rollout mechanisms may be used, but BaseHarbor success is based on the application/capability semantic result.

Do not equate:

```text
Deployment rollout complete
=
BaseHarbor update verified
```

### Immutable/recreate-sensitive fields

Preflight must recognize changes that require replacement or have data/identity consequences.

Do not delete/recreate persistent or provider-owned resources blindly.

### Recovery

- preserve last verified state/recovery information where needed;
- rollback only when technically safe;
- otherwise provide explicit recovery flow;
- foreign/platform-owned resources are never rolled back/mutated as if BaseHarbor owned them.

### Namespace-only

Updates/migrations must not introduce cluster-admin requirements unless the specific selected provider/platform operation genuinely requires them.

### Delivery-aware update semantics

Update/recovery must distinguish who owns reconciliation:

- direct delivery: BaseHarbor performs the runtime update;
- delegated delivery: BaseHarbor produces/requests the desired revision, the Delivery Provider/external reconciler performs runtime reconciliation, and BaseHarbor observes plus semantically verifies the result.

BaseHarbor must not bypass a delegated reconciler by directly mutating the same owned resource set during normal update/recovery.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.8.x](../releases/v0.8.x.md) (v0.8.4)
- **Depends on:** [core-313](core-313-kubernetes-complete-app-lifecycle.md), [core-314](core-314-kubernetes-capabilities-provider-placement.md), [core-315](core-315-kubernetes-backup-disaster-recovery.md), [t-20261017-release-0-8-4-updates](t-20261017-release-0-8-4-updates.md)
- **Required by:** [core-318](core-318-kubernetes-cli-agent-developer-parity.md), [core-319](core-319-kubernetes-production-hardening-conformance.md), [core-320](core-320-acceptance-complete-kubernetes-support.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#317](https://github.com/mcpdev80/baseharbor/issues/317)

### Dependencies and file ownership

- Depends on core-313, core-314, core-315.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Application updates use preflight -> apply -> verify semantics.
- [ ] AC-002 — Kubernetes rollout status alone is not treated as semantic success.
- [ ] AC-003 — Provider/runtime state migrations follow v0.5 compatibility rules.
- [ ] AC-004 — Replacement-sensitive resources are detected before destructive change.
- [ ] AC-005 — Recovery/rollback preserves ownership and durable data safety.
- [ ] AC-006 — Namespace-only remains the normal access profile.
- [ ] AC-007 — CLI/JSON/MCP expose the same update/recovery state.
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
id: "core-317"
card_number: "0804-001"
project: "baseharbor"
card_short_title: "secure updates, migration and"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.8.x"
version: "v0.8.4"
parent: "v0.8.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-313","core-314","core-315","t-20261017-release-0-8-4-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#317","uri":"https://github.com/mcpdev80/baseharbor/issues/317"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-313, core-314, core-315, t-20261017-release-0-8-4-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-317","card_number":"0804-001","card_short_title":"secure updates, migration and","areas":["kubernetes"],"type":"feature","release":"v0.8.x","version":"v0.8.4","parent":"v0.8.x","owner":"","kanban_lane":"planned","kanban_summary":"Make application/provider updates and BaseHarbor state migrations safe and predictable on Kubernetes using the compatibility…","kanban_status":"planned","kanban_title":"0804-001 · secure updates, migration and","depends_on":["core-313","core-314","core-315","t-20261017-release-0-8-4-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#317"],"source_updated":"2026-10-15T16:52:35Z","labels":["kind/feature","area/recovery","area/kubernetes","area/compatibility"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"0ddcd96eca7b178772ac88302081007f5a4614593bc4c980ba86ab157792e2bb"}
-->
