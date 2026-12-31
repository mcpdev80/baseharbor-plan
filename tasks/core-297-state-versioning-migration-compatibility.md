# 0501-001 — define versioning and

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.5.x · **Iteration:** Unassigned

## Goal

Make BaseHarbor state safely evolvable after the v0.5.0 freeze without migration ceremony for normal users. A supported upgrade normally stays `baha up → detect state version → preflight migration → migrate if safe → verify → continue`.

## Requirements and scope

**Original title:** State: define versioning and migration compatibility

### Scope

- Target semantics are owned by #408; this item versions/migrates those persisted structures as an existing compatibility surface.
- Version/compatibility handling for BaseHarbor-owned state: deployment/operator, runtime, capability-provider, secure bindings and ownership metadata, generated/protected, backup/restore metadata, durable audit/evidence.
- Requirements: explicit state/schema version ownership; deterministic migrations; non-mutating preflight; safe handling of partially failed migrations; unknown incompatible future state fails closed; ownership/isolation invariants preserved; no runtime/provider detail promoted into portable intent.
- Migration rules: migrate only owned state; prefer additive; never silently discard unknown or security-relevant state; verify invariants after migration; failure leaves an actionable recovery path; rollback only where safe and meaningful (recovery may use the last verified state/backup).
- DX: normal supported upgrades automatic; warnings explain what needs migration and why; no manual migration file editing; no global migration framework unless state requires it; small explicit testable migrations.
- Deployment/runtime state: define version ownership where persisted for deployment target identity, selected runtime/provider identity, access-source reference metadata (no credentials), platform-resource reference metadata, ownership classification of external/platform resources, capability/permission observations affecting planning, typed unsupported/unverifiable/authorization/conflict state. Never migrate credentials into portable state; never convert platform-owned resources into BaseHarbor-owned implicitly; keep runtime realization behind the runtime boundary.
- Provider Catalog selection: version ownership for selected provider family, stable provider ID, resolved implementation version, Provider Protocol metadata, resolved OCI reference and digest, selected service/capability contract version, selected Delivery Provider and reconciliation ownership. Catalog metadata never enters portable intent; catalog entries are not runtime instances; `provider-registry.json` instance/binding/ownership semantics stay runtime state; old identifiers migrate deterministically; digest is used when available; missing/incompatible identity fails preflight.
- Comment (2026-09-23): where artifact/convergence metadata is persisted, cover desired/resolved/realized artifact identity, immutable digest metadata, repository build fingerprints, selected provider/runtime identity and interpretation metadata; no secret values in fingerprints or migration state; supported old state migrates deterministically or fails before mutation; output concise for humans, inspectable via verbose/JSON/MCP; no manual edits of migration files or runtime metadata.
- Out of scope: Kubernetes/OpenShift/cloud state, HA/topology, distributed control-plane migrations, rolling multi-node upgrades.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.5.x](../releases/v0.5.x.md) (v0.5.1)
- **Depends on:** [t-20261017-release-0-5-1-updates](t-20261017-release-0-5-1-updates.md)
- **Required by:** [core-298](core-298-contracts-cross-component-compatibility.md), [core-299](core-299-lifecycle-upgrades-recovery-deprecation.md), [core-300](core-300-acceptance-portability-compatibility.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#297](https://github.com/mcpdev80/baseharbor/issues/297)

### Dependencies and file ownership

- Depends on the v0.5.0 freeze (#175, in [v0.5.x](../releases/v0.5.x.md)); no task-level dependency.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Migrations preserve external/platform ownership and never import credential material into portable application state.
- [ ] AC-002 — Deployment target/access/platform-reference state has explicit ownership/versioning where persisted.
- [ ] AC-003 — Supported v0.4/v0.5 state has explicit version ownership.
- [ ] AC-004 — Supported old state can be migrated deterministically.
- [ ] AC-005 — Migration preflight is non-mutating.
- [ ] AC-006 — Failed/incompatible migration does not continue into unsafe apply.
- [ ] AC-007 — Ownership, isolation and secret-safety invariants survive migration.
- [ ] AC-008 — Post-migration verification checks the authoritative behavior/state.
- [ ] AC-009 — Normal supported migration is low-friction for developers.
- [ ] AC-010 — Tests cover success, invalid state, interrupted/failed migration and unsupported future state.
- [ ] AC-011 — Documentation follows `docs/DEVELOPMENT_GUIDELINES.md`.
- [ ] AC-012 — No unnecessary GitHub Actions are introduced or triggered.
- [ ] AC-013 — Persisted provider resolution has explicit state ownership and versioning where needed.
- [ ] AC-014 — Provider Catalog identity and Provider Runtime Registry instance identity remain distinct after migration.
- [ ] AC-015 — OCI artifact digest identity survives supported migrations without silent substitution.
- [ ] AC-016 — Runtime, Capability and Delivery Provider selections can evolve independently without entering portable application intent.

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
id: "core-297"
card_number: "0501-001"
project: "baseharbor"
card_short_title: "define versioning and"
type: "architecture"
areas: ["contracts"]
iteration: null
card_kind: "product"
release: "v0.5.x"
version: "v0.5.1"
parent: "v0.5.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["t-20261017-release-0-5-1-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#297","uri":"https://github.com/mcpdev80/baseharbor/issues/297"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: t-20261017-release-0-5-1-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-011":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-012":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-013":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-014":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-015":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-016":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-297","card_number":"0501-001","card_short_title":"define versioning and","areas":["contracts"],"type":"architecture","release":"v0.5.x","version":"v0.5.1","parent":"v0.5.x","owner":"","kanban_lane":"planned","kanban_summary":"Make BaseHarbor state safely evolvable after the v0.5.0 freeze without migration ceremony for normal users. A supported upgrade…","kanban_status":"planned","kanban_title":"0501-001 · define versioning and","depends_on":["t-20261017-release-0-5-1-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#297"],"source_updated":"2026-10-15T16:54:11Z","labels":["kind/architecture","area/compatibility"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"1af2f793a7268032b522f70647e5295f58c772d0c4aca37e06b5431e5ba9dda3"}
-->
