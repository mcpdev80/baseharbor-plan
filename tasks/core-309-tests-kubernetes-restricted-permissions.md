# 0706-001 — verify Kubernetes with

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.7.x · **Iteration:** Unassigned

## Goal

Define Kubernetes Runtime conformance around real BaseHarbor lifecycle semantics and multiple realistic authorization profiles.

Namespace-only is a mandatory conformance profile.

## Requirements and scope

**Original title:** Tests: verify Kubernetes with restricted permissions

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Conformance profiles

At minimum test:

##### A. Namespace-only

- pre-provisioned namespace;
- Role/RoleBinding only;
- no namespace creation;
- no ClusterRoleBinding;
- no Node read;
- no StorageClass write;
- no GatewayClass write;
- no CRD installation.

This profile must pass the normal supported app lifecycle.

##### B. Admin-capable local/dev context

Proves optional bootstrap/discovery behavior without becoming the assumed runtime model.

##### C. Platform-managed dependencies

Pre-provisioned:

- namespace;
- shared Gateway;
- storage policy;
- CRDs where required;
- admission/security controls.

BaseHarbor consumes them without ownership.

##### D. Insufficient permissions

Verify precise preflight failure for one missing required permission while unrelated operations remain possible.

##### E. Admission-mutated cluster

Verify reconciliation against server-observed semantic state instead of naive YAML equality.

##### F. Workload identity isolation

Application ServiceAccount has zero/minimal Kubernetes API privileges and is distinct from the BaseHarbor operator identity.

### Conformance surface

Validate:

- auth/access preflight;
- plan/apply;
- observe/verify;
- idempotency;
- SSA ownership/conflict handling;
- admission-aware reconciliation;
- security;
- networking;
- exposure;
- storage;
- stateful lifecycle;
- availability;
- finalizer-safe destroy.

### Additional negative conformance cases

Conformance must also cover:

- same namespace name on a different runtime target/context must not permit an unsafe destructive operation;
- platform-owned namespace metadata remains untouched;
- shared namespace with unrelated workloads is not affected by BaseHarbor default-deny networking;
- private-image pull reference works without exposing credential contents;
- missing optional Event/list/watch permissions do not break the normal lifecycle;
- FQDN-only external egress is not falsely reported as enforced by standard NetworkPolicy;
- PDB/replicas alone are not accepted as proof of host/failure-domain availability.

### Kubernetes version and API compatibility

Runtime conformance must define the supported Kubernetes version/API range for the release.

Rules:

- use stable Kubernetes APIs where available;
- do not depend on deprecated/removed API versions when a supported stable API exists;
- capability/API discovery must fail with actionable diagnostics when a required API is unavailable;
- the support matrix must stay intentionally small and evidence-based rather than testing every Kubernetes version;
- Gateway API or provider CRDs are capability dependencies and must be detected separately from the core Kubernetes version.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.7.x](../releases/v0.7.x.md) (v0.7.6)
- **Depends on:** [core-102](core-102-kubernetes-namespace-scoped-runtime-foundation.md), [core-304](core-304-kubernetes-security-identity-networking.md), [core-305](core-305-kubernetes-http-access-gateway-api.md), [core-306](core-306-kubernetes-namespaced-persistent-storage.md), [core-307](core-307-kubernetes-stateful-workloads.md), [core-308](core-308-kubernetes-availability-guarantees.md), [t-20261017-release-0-7-6-updates](t-20261017-release-0-7-6-updates.md)
- **Required by:** [core-310](core-310-acceptance-compose-to-kubernetes-portability.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#309](https://github.com/mcpdev80/baseharbor/issues/309)

### Dependencies and file ownership

- Depends on core-102, core-304, core-305, core-306, core-307, core-308.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Supported Kubernetes/API range is documented and exercised by conformance.
- [ ] AC-002 — Required APIs are discovered explicitly and unavailable/deprecated APIs fail with actionable diagnostics.
- [ ] AC-003 — Namespace-only profile passes as a required conformance gate.
- [ ] AC-004 — Normal app lifecycle does not require cluster-admin.
- [ ] AC-005 — Normal app lifecycle does not require mandatory cluster-wide read.
- [ ] AC-006 — Missing optional cluster permissions affect only dependent features.
- [ ] AC-007 — Admission mutation does not create false drift where semantics remain valid.
- [ ] AC-008 — Foreign field ownership is never force-overwritten by default.
- [ ] AC-009 — Finalizers are respected.
- [ ] AC-010 — Workload identities remain isolated.
- [ ] AC-011 — Results are human- and machine-readable from one model.
- [ ] AC-012 — Validation is economical and follows `docs/DEVELOPMENT_GUIDELINES.md`.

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
id: "core-309"
card_number: "0706-001"
project: "baseharbor"
card_short_title: "verify Kubernetes with"
type: "gate"
areas: ["testing"]
iteration: null
card_kind: "gate"
release: "v0.7.x"
version: "v0.7.6"
parent: "v0.7.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-102","core-304","core-305","core-306","core-307","core-308","t-20261017-release-0-7-6-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#309","uri":"https://github.com/mcpdev80/baseharbor/issues/309"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-102, core-304, core-305, core-306, core-307, core-308, t-20261017-release-0-7-6-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-011":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-012":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-309","card_number":"0706-001","card_short_title":"verify Kubernetes with","areas":["testing"],"type":"acceptance","release":"v0.7.x","version":"v0.7.6","parent":"v0.7.x","owner":"","kanban_lane":"planned","kanban_summary":"Define Kubernetes Runtime conformance around real BaseHarbor lifecycle semantics and multiple realistic authorization profiles.","kanban_status":"planned","kanban_title":"0706-001 · verify Kubernetes with","depends_on":["core-102","core-304","core-305","core-306","core-307","core-308","t-20261017-release-0-7-6-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#309"],"source_updated":"2026-10-15T16:53:14Z","labels":["kind/acceptance","area/runtime","area/security","area/kubernetes"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"69eeeef3a98894ad6fa0793ec4a38c50143c447e976c832b31273bbe8a006f9d"}
-->
