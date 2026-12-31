# 0502-001 — define cross-component Compat

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.5.x · **Iteration:** Unassigned

## Goal

Make the public compatibility boundaries explicit so CLI, stored state, capability providers and machine interfaces evolve independently without contaminating portable semantics. Stable contracts, minimal ceremony.

## Requirements and scope

**Original title:** Contracts: define cross-component compatibility

### Scope

- Boundaries to document and verify: CLI/Core ↔ Portable Application Contract; CLI/Core ↔ stored state; Core ↔ Capability Provider Protocol; CLI/JSON/MCP ↔ shared machine result/error contract; Core ↔ Runtime Provider boundary; Deployment/Operator state ↔ Runtime Provider; Runtime Access Reference ↔ Runtime Provider; Platform Resource Ref ↔ Runtime Provider; Runtime Capability Result ↔ shared plan/status/error model; Core ↔ Provider Catalog Descriptor; descriptor ↔ OCI artifact identity; Core ↔ Provider Protocol; Core ↔ Runtime/Capability/Delivery Provider. The public boundary is the documented spec/protocol, not Go package layout.
- Runtime and cloud neutrality (Compose, Kubernetes, OpenShift, future AWS/Azure/GCP): capability provider ≠ runtime provider; cloud vendor ≠ application intent; runtime detail ≠ portable intent; managed cloud services stay replaceable realizations; no portable field added for a future platform.
- Scope: compatibility matrix of supported contract/protocol versions; provider protocol guarantees; machine result/error guarantees; runtime-boundary rules; additive vs breaking evolution; clear unsupported-version diagnostics; tests of supported combinations.
- Target compatibility uses the #408 contract (select runtime and Target, associate deployment identity, access by reference, platform resource references, BaseHarbor-owned vs platform/external) with no runtime-specific portable fields. Runtime access is a secret-safe reference/source resolved by the runtime (kubeconfig/OIDC/cloud auth are implementations, not contract types). Restricted runtimes report supported, unsupported, not authorized, unverifiable, ownership conflict, foreign ownership, degraded; unrelated lifecycle operations stay available.
- Separate checks: capability spec/version compatibility; application-required semantic subset; availability/durability/topology guarantees. Delivery Providers are a third axis and must preserve ownership, policy, verification and result semantics regardless of mechanism.
- Catalog compatibility distinguishes descriptor schema, implementation version, Provider Protocol, service/capability contract, provider family and OCI digest consistency; a catalog match alone never proves usability. Minimal catalog contract is in scope; marketplace breadth is not.
- Runtime-provider axes (#396): Core version, Runtime Provider contract/protocol, implementation version, adopted standards, product/engine version, OCI digest. Product-version equality alone is not compatibility.
- Comments (2026-09-23): also cover CLI/Core ↔ runtime image/API, Core ↔ provider implementation version, Core ↔ persisted artifact/convergence state, application capability ↔ provider semantic support. PostgreSQL is the current default SQL realization, not intent; provider/product/version/digest stay visible facts. Report what matters to the application (contract/API/provider-version changes, deprecations, adaptation needed); image/digest negotiation in verbose/machine diagnostics. Stale or incompatible artifacts are never compatible merely because they run. Include the #390/#391 axes (service contract, provider protocol, implementation, product/engine, artifact digest, standard protocol compatibility such as RESP, S3, OTLP, OIDC); object-storage ≠ S3, cache ≠ RESP; Service Binding 1.1 output and JSON Schema 2020-12 compatibility belong in the matrix.
- Out of scope: implementing Kubernetes/OpenShift/cloud runtimes, HA/topology, catalog expansion, Go ABI stability, enterprise identity/governance. DX: compatibility automatic in the normal path; errors name the incompatible boundary and supported versions; no internal negotiation noise; no unnecessary Go API freeze; no adapters/shims before a demonstrated case.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.5.x](../releases/v0.5.x.md) (v0.5.2)
- **Depends on:** [core-297](core-297-state-versioning-migration-compatibility.md), [t-20261017-release-0-5-2-updates](t-20261017-release-0-5-2-updates.md)
- **Required by:** [core-299](core-299-lifecycle-upgrades-recovery-deprecation.md), [core-300](core-300-acceptance-portability-compatibility.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#298](https://github.com/mcpdev80/baseharbor/issues/298)

### Dependencies and file ownership

- Depends on the v0.5.0 freeze (#175) and core-297. Consumes core-390.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Provider negotiation cannot silently treat partial semantic compatibility as full support.
- [ ] AC-002 — Cross-component compatibility documents capability-version, capability-semantic and availability-guarantee compatibility as separate concerns.
- [ ] AC-003 — Runtime providers can return permission/capability-aware typed outcomes without collapsing unrelated lifecycle operations.
- [ ] AC-004 — Platform-owned resource references are supported without runtime-specific portable fields.
- [ ] AC-005 — Runtime access is modeled as a secret-safe deployment reference/source rather than portable credentials.
- [ ] AC-006 — Deployment/operator-to-runtime compatibility is documented as a public boundary.
- [ ] AC-007 — Supported compatibility boundaries are documented and versioned.
- [ ] AC-008 — Capability providers can target the public protocol without BaseHarbor Core changes.
- [ ] AC-009 — CLI/JSON/MCP share compatible semantic result/error contracts.
- [ ] AC-010 — Runtime provider compatibility does not require portable-contract runtime fields.
- [ ] AC-011 — Architecture review confirms AWS/Azure/GCP can later supply runtimes and/or managed capability providers independently.
- [ ] AC-012 — Unsupported versions fail with actionable diagnostics.
- [ ] AC-013 — Compatibility tests cover supported and intentionally unsupported combinations.
- [ ] AC-014 — Internal implementation packages are not accidentally declared public compatibility surfaces.
- [ ] AC-015 — Validation follows `docs/DEVELOPMENT_GUIDELINES.md` economically.
- [ ] AC-016 — Runtime, Capability and Delivery Provider descriptors use one versioned catalog contract with family-specific semantics.
- [ ] AC-017 — Unsupported descriptor/protocol/contract versions fail with an actionable compatibility error before mutation.
- [ ] AC-018 — Catalog resolution verifies OCI artifact identity/digest where an artifact is selected.
- [ ] AC-019 — Catalog metadata cannot bypass Provider Protocol or capability-semantic compatibility checks.
- [ ] AC-020 — Provider Catalog compatibility and Provider Runtime Registry state compatibility are tested as separate boundaries.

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
id: "core-298"
card_number: "0502-001"
project: "baseharbor"
card_short_title: "define cross-component Compat"
type: "architecture"
areas: ["contracts"]
iteration: null
card_kind: "product"
release: "v0.5.x"
version: "v0.5.2"
parent: "v0.5.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-297","t-20261017-release-0-5-2-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#298","uri":"https://github.com/mcpdev80/baseharbor/issues/298"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-297, t-20261017-release-0-5-2-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-011":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-012":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-013":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-014":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-015":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-016":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-017":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-018":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-019":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-020":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-298","card_number":"0502-001","card_short_title":"define cross-component Compat","areas":["contracts"],"type":"architecture","release":"v0.5.x","version":"v0.5.2","parent":"v0.5.x","owner":"","kanban_lane":"planned","kanban_summary":"Make the public compatibility boundaries explicit so CLI, stored state, capability providers and machine interfaces evolve…","kanban_status":"planned","kanban_title":"0502-001 · define cross-component Compat","depends_on":["core-297","t-20261017-release-0-5-2-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#298"],"source_updated":"2026-10-15T16:54:04Z","labels":["kind/architecture","area/runtime","area/providers","area/compatibility"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"11a711179e8c58020d2de4b3a7228bc86c527f8851ca08aeba11da8ce55132fe"}
-->
