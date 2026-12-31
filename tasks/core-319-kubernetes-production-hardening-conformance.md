# 0806-001 — verify production hardening

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.8.x · **Iteration:** Unassigned

## Goal

Harden the completed Kubernetes feature set across realistic restricted-cluster conditions before declaring Kubernetes first-class production-ready.

## Requirements and scope

**Original title:** Kubernetes: verify production hardening and conformance

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Conformance dimensions

Exercise the complete supported feature set against a deliberately small, evidence-based matrix covering:

##### Authorization

- namespace-only;
- platform-managed dependencies;
- optional broader admin/dev context;
- missing individual permissions.

##### Namespace ownership

- dedicated BaseHarbor-managed namespace where explicitly allowed;
- pre-provisioned platform-owned namespace;
- shared namespace containing unrelated workloads.

##### Admission/policy

- Pod Security restricted-compatible environment;
- mutating admission;
- validating admission/policy rejection;
- ResourceQuota/LimitRange.

##### Runtime/provider

- stateless workload;
- persistent workload;
- stateful path where supported;
- application/shared/external capability placement;
- private image pull reference.

##### Networking/exposure

- NetworkPolicy enforcement where available;
- platform-owned shared Gateway;
- cross-namespace trust where supported;
- external provider egress limitations.

##### Failure/recovery

- SSA field conflict;
- foreign-owned resource;
- finalizer;
- failed rollout/readiness;
- backup/restore failure;
- Target mismatch;
- partial update/recovery.

##### Kubernetes/API compatibility

Maintain the supported Kubernetes/API matrix from v0.7 and exercise the complete v0.8 surface on the declared supported range.

### Security review

Re-run the full BaseHarbor security invariants:

- least privilege;
- no privilege broadening for convenience;
- secret safety;
- workload/operator identity separation;
- ownership-safe destructive actions;
- platform-owned resource protection;
- no false isolation/availability claims.

### CI discipline

Keep validation economical.

Use local/repository/Hugging Face evidence first where practical and GitHub Actions only where necessary.

Do not create a giant version × CNI × CSI × Gateway-controller Cartesian matrix.

### Delivery conformance

Add delivery mode to the production conformance matrix:

```text
direct
delegated/GitOps
```

For delegated delivery cover at least:

- application/shared/external Delivery Provider placement where supported;
- no double reconciliation;
- foreign delivery resource ownership;
- desired revision mismatch;
- delivery provider unavailable;
- GitOps out-of-sync while runtime objects exist;
- GitOps reports synced but BaseHarbor semantic verification fails;
- safe destroy/update behavior through the declared reconciliation owner.

Do not create a Cartesian matrix across every GitOps implementation. One real reference provider plus contract-level conformance is sufficient.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.8.x](../releases/v0.8.x.md) (v0.8.6)
- **Depends on:** [core-313](core-313-kubernetes-complete-app-lifecycle.md), [core-314](core-314-kubernetes-capabilities-provider-placement.md), [core-315](core-315-kubernetes-backup-disaster-recovery.md), [core-316](core-316-kubernetes-observability-diagnostics-evidence.md), [core-317](core-317-kubernetes-updates-migration-recovery.md), [core-318](core-318-kubernetes-cli-agent-developer-parity.md), [t-20261017-release-0-8-6-updates](t-20261017-release-0-8-6-updates.md)
- **Required by:** [core-320](core-320-acceptance-complete-kubernetes-support.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#319](https://github.com/mcpdev80/baseharbor/issues/319)

### Dependencies and file ownership

- Depends on core-313, core-314, core-315, core-316, core-317, core-318.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Complete Kubernetes feature set passes the supported restricted-access matrix.
- [ ] AC-002 — Namespace-only remains a hard release gate.
- [ ] AC-003 — Shared namespace leaves unrelated resources untouched.
- [ ] AC-004 — Admission/Quota/SSA/finalizer failures are handled safely.
- [ ] AC-005 — Supported Kubernetes/API range is validated.
- [ ] AC-006 — Security review passes with no silent privilege broadening.
- [ ] AC-007 — Test evidence corresponds to the exact implementation head.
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
id: "core-319"
card_number: "0806-001"
project: "baseharbor"
card_short_title: "verify production hardening"
type: "gate"
areas: ["kubernetes"]
iteration: null
card_kind: "gate"
release: "v0.8.x"
version: "v0.8.6"
parent: "v0.8.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-313","core-314","core-315","core-316","core-317","core-318","t-20261017-release-0-8-6-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#319","uri":"https://github.com/mcpdev80/baseharbor/issues/319"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-313, core-314, core-315, core-316, core-317, core-318, t-20261017-release-0-8-6-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-319","card_number":"0806-001","card_short_title":"verify production hardening","areas":["kubernetes"],"type":"acceptance","release":"v0.8.x","version":"v0.8.6","parent":"v0.8.x","owner":"","kanban_lane":"planned","kanban_summary":"Harden the completed Kubernetes feature set across realistic restricted-cluster conditions before declaring Kubernetes…","kanban_status":"planned","kanban_title":"0806-001 · verify production hardening","depends_on":["core-313","core-314","core-315","core-316","core-317","core-318","t-20261017-release-0-8-6-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#319"],"source_updated":"2026-10-15T16:52:24Z","labels":["kind/acceptance","area/runtime","area/security","area/kubernetes"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"99e2b476e88003e7e9f3e2ff7171f04fa2ca0ad637ae773bf40ce751e9920fcc"}
-->
