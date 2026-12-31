# 0504-001 — verify portability and Compat

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.5.x · **Iteration:** Unassigned

## Goal

Close v0.5 by proving the frozen contracts are stable, portable and ready for later availability/topology semantics and new runtimes without changing portable intent. An acceptance/hardening release, not a feature expansion. No new knob without a demonstrated need.

## Requirements and scope

**Original title:** Acceptance: verify portability and compatibility

### Scope

- Portability questions (must all be yes without implementing the future platform): same contract by Compose today and Kubernetes/OpenShift later; capability provider can move to an AWS/Azure/GCP managed service without rewriting intent; runtime, provider, identity, networking, storage and distribution stay independent; no monolithic `aws`/`azure`/`gcp` mode; later availability/topology requirements negotiated without Kubernetes concepts in the contract.
- Kubernetes contract-readiness (paper/design acceptance for a namespace-restricted runtime): portable intent + deployment/operator state (runtime target, environment, access reference, platform resource references) → restricted runtime provider → plan/preflight/apply/observe/verify. Cover a pre-provisioned scope, credentials outside intent, platform-owned shared infrastructure, BaseHarbor-owned app resources, a missing permission affecting one feature, an unavailable platform fact yielding `unverifiable`, foreign ownership/conflict, and no runtime field in the contract.
- Target portability (#408): arbitrary existing scopes referenceable; scope interpretation behind the Runtime Provider; platform/external scope ownership preserved; destroy removes only BaseHarbor-owned resources; no new Target semantics or Kubernetes fields in `baseharbor.yaml`.
- Capability substitution: one negative test — the application needs capability X plus semantic Y; provider A implements both (supported); provider B only X (unsupported before mutation); use an existing family and a realistic requirement.
- Executable matrix (Compose reference): fresh app → init → plan → up → status → doctor; existing supported contract; supported old state migration; provider protocol compatibility; full agent-native Compose lifecycle through MCP/JSON; drift → repair; backup → restore → real verification; update/upgrade → verification/recovery; ownership-safe destroy; shared/application/external placement where supported; secret-safe diagnostics/evidence.
- Portability review: classify important public/state fields as portable intent, environment/operator policy, capability-provider state, runtime state or protected/generated state; flag anything tied to Compose/Docker/Podman, Kubernetes/OpenShift, AWS/Azure/GCP, a managed service or a storage/network/identity product (blocking only when the frozen public contract or portability is affected).
- DX: five-minute onboarding works; sparse configuration; low-friction upgrades; actionable compatibility errors; implementation details out of normal output; CLI/JSON/MCP agree; no speculative framework.
- Delivery portability (contract/fixture): direct delivery stays the Compose reference; a delegated delivery fixture represents desired revision, sync state and reconciliation ownership without GitOps product fields; conflicting reconciliation ownership fails closed.
- Provider Catalog portability (contract/fixture): one catalog contract for all three families with separate responsibilities; discovery metadata ≠ instance/binding state; selection by immutable OCI digest; unsupported protocol/contract versions rejected before mutation; capability substitution only when the semantic subset is satisfied; Delivery and Runtime Provider substitution keep intent unchanged; artifact/version changes observable in status/plan/evidence.
- Third-party runtime proof (#396): a fake/reference conforming runtime implements the frozen boundary without intent changes or product-specific Core branches; unsupported semantics fail before mutation; Docker/Podman are reference implementations, not privileged paths; document adopted standards vs minimal extensions.
- Comments (2026-09-23): include the real developer journey and artifact truth — pristine repo → guided `baha app init` → `baha up`; deterministic CI path separately; repository Compose/source read-only; intent vs provider resolution visibly distinct; default provider observable without leaking into intent; stale runtime image detection; changed vs unchanged `build:` convergence; Docker/Podman parity; CLI/verbose/JSON/MCP agree on desired/realized/verified truth; update reports application-facing, provider/runtime and recovery implications; no false READY. Reuse #372 and #367–#379 work. Prove #390/#391: same service intent with different conforming providers; stable Service Binding names; protocol requirements do not become product selection; catalog metadata stays out of intent; adopted standards used; extensions isolated/versioned; no provider product fields in service schemas; legacy env projections not canonical; RESP without Redis identity; S3 without AWS identity; OTLP for observability; OIDC/OAuth for identity; AsyncAPI/CloudEvents for messaging; vector a small extension.
- Out of scope: HA/topology, Kubernetes/OpenShift/cloud implementations, Operator/CRDs, OIDC/RBAC/JIT, air-gap/private registry, ecosystem expansion.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.5.x](../releases/v0.5.x.md) (v0.5.4)
- **Depends on:** [core-297](core-297-state-versioning-migration-compatibility.md), [core-298](core-298-contracts-cross-component-compatibility.md), [core-299](core-299-lifecycle-upgrades-recovery-deprecation.md), [t-20261017-release-0-5-4-updates](t-20261017-release-0-5-4-updates.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#300](https://github.com/mcpdev80/baseharbor/issues/300)

### Dependencies and file ownership

- Depends on the v0.5.0 freeze (#175), core-297, core-298 and core-299.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — The test does not rely on provider product names in portable application intent.
- [ ] AC-002 — A negative provider-substitution scenario proves semantic incompatibility is rejected before mutation.
- [ ] AC-003 — An arbitrary pre-existing target scope such as `r2-4b-dt-test` can be selected without changing portable application intent.
- [ ] AC-004 — Destroy never deletes a platform/external target scope itself; it removes only BaseHarbor-owned resources within it.
- [ ] AC-005 — `unsupported`, `unverifiable`, authorization denial, conflict and foreign ownership remain distinct machine-readable states.
- [ ] AC-006 — Missing permission/capability can block one feature without unnecessarily blocking unrelated lifecycle operations.
- [ ] AC-007 — Future runtime target, access source and platform-resource references require no portable-contract Kubernetes fields.
- [ ] AC-008 — A namespace-restricted Kubernetes thought experiment fits entirely within the frozen deployment/runtime boundaries.
- [ ] AC-009 — Full Compose reference lifecycle passes on the exact release head.
- [ ] AC-010 — Supported state migrations pass end to end.
- [ ] AC-011 — Public compatibility contracts are versioned/documented.
- [ ] AC-012 — Capability-provider compatibility is demonstrated.
- [ ] AC-013 — CLI/JSON/MCP expose the same underlying semantics.
- [ ] AC-014 — A generic coding agent completes the supported Compose lifecycle end to end without raw shell/Docker/Compose fallback.
- [ ] AC-015 — MCP covers the necessary semantic lifecycle without becoming a 1:1 CLI mirror.
- [ ] AC-016 — Portable application intent contains no runtime/cloud-vendor realization details.
- [ ] AC-017 — Architecture review confirms Kubernetes/OpenShift/AWS/Azure/GCP remain implementable without fundamental contract rewrite.
- [ ] AC-018 — Backup/restore, repair and destroy remain ownership-safe.
- [ ] AC-019 — Documentation matches current behavior and clearly marks future behavior.
- [ ] AC-020 — Validation is truthful and economical; unnecessary GitHub Actions are not used.
- [ ] AC-021 — Remaining blockers for the next phase are explicit and limited to genuine missing platform primitives.
- [ ] AC-022 — Provider Catalog and Provider Runtime Registry boundaries are proven separately.
- [ ] AC-023 — Runtime, Capability and Delivery provider descriptors validate against the frozen catalog schema.
- [ ] AC-024 — OCI artifact reference/digest consistency is verified.
- [ ] AC-025 — Unsupported descriptor/protocol/contract combinations fail before mutation.
- [ ] AC-026 — Provider replacement preserves portable application intent when compatibility requirements are satisfied.

## Tests and verification

### Required checks

- Economical local/repository validation per `docs/DEVELOPMENT_GUIDELINES.md`; no unnecessary GitHub Actions. The [standard pre-release gate](../releases/v0.5.x.md#standard-pre-release-gate) applies to this patch release.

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
id: "core-300"
card_number: "0504-001"
project: "baseharbor"
card_short_title: "verify portability and Compat"
type: "gate"
areas: ["acceptance"]
iteration: null
card_kind: "gate"
release: "v0.5.x"
version: "v0.5.4"
parent: "v0.5.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-297","core-298","core-299","t-20261017-release-0-5-4-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#300","uri":"https://github.com/mcpdev80/baseharbor/issues/300"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-297, core-298, core-299, t-20261017-release-0-5-4-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-011":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-012":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-013":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-014":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-015":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-016":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-017":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-018":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-019":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-020":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-021":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-022":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-023":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-024":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-025":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-026":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-300","card_number":"0504-001","card_short_title":"verify portability and Compat","areas":["acceptance"],"type":"acceptance","release":"v0.5.x","version":"v0.5.4","parent":"v0.5.x","owner":"","kanban_lane":"planned","kanban_summary":"Close v0.5 by proving the frozen contracts are stable, portable and ready for later availability/topology semantics and new…","kanban_status":"planned","kanban_title":"0504-001 · verify portability and Compat","depends_on":["core-297","core-298","core-299","t-20261017-release-0-5-4-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#300"],"source_updated":"2026-10-15T16:53:51Z","labels":["kind/acceptance","area/runtime","area/providers","area/compatibility"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"45099f1cfd94b377315392247b7c3b83ece44df451e793704a404def4156275c"}
-->
