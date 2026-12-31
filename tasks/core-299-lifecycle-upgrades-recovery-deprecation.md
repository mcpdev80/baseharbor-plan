# 0503-001 — secure upgrades, recovery and

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.5.x · **Iteration:** Unassigned

## Goal

Make upgrades predictable and recoverable while keeping the normal workflow simple — a safe upgrade should feel boring. Model: resolve version/state → preflight compatibility → recovery point where required → migrate/upgrade → verify → READY or actionable recovery state. Never report success before post-upgrade verification.

## Requirements and scope

**Original title:** Lifecycle: secure upgrades, recovery and deprecation

### Scope

- Scope: upgrade compatibility preflight; deterministic migration ordering; recovery point/backup where durable state is at risk; post-upgrade verification; rollback when technically safe; explicit recovery instructions otherwise; deprecation warnings; supported legacy reading; writers emit the canonical current form; removal tied to explicit contract-version changes.
- Deprecation model: compatible legacy input → keep reading → warn when actionable → write canonical form → remove only through the documented breaking-version policy; no warning noise for users who cannot or need not act.
- DX: patch/minor upgrades need no runbook; preflight catches incompatibility before mutation; errors name the blocker and the safest next action; no distributed/enterprise upgrade machinery before a real runtime needs it; recovery proportional to risk.
- Runtime-target upgrades must not move target/access settings into portable intent, require copying credentials into app config, silently claim platform-managed resources, or collapse unsupported/unverifiable/authorization outcomes into generic failure.
- Provider Catalog upgrades distinguish descriptor version, implementation version, Provider Protocol, service/capability contract, OCI digest and product/engine version (never implicitly coupled); digest changes are explicit artifact changes even with an unchanged tag; additive descriptor evolution preferred; deprecated catalog fields stay readable for the documented window; replacement preserves family semantics and ownership; rollback only to a previously verified identity where safe; diagnostics name the incompatible boundary.
- Comment (2026-09-23): communicate CLI version change, runtime image/API change, capability contract change, provider product/version change, state migration, workload rebuild requirement, persistent-data impact, rollback/recovery classification and whether application action is required. Concise normal output that still shows application-relevant changes; verbose/JSON/MCP expose image references, digests, migration IDs. Example: "Application capability: SQL unchanged · Provider realization: PostgreSQL 18.x → 18.y · Application impact: SQL contract unchanged".
- Out of scope: Kubernetes rolling upgrades, Operator upgrades, multi-node leader upgrades, cloud control-plane upgrades, OpenShift orchestration.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.5.x](../releases/v0.5.x.md) (v0.5.3)
- **Depends on:** [core-297](core-297-state-versioning-migration-compatibility.md), [core-298](core-298-contracts-cross-component-compatibility.md), [t-20261017-release-0-5-3-updates](t-20261017-release-0-5-3-updates.md)
- **Required by:** [core-300](core-300-acceptance-portability-compatibility.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#299](https://github.com/mcpdev80/baseharbor/issues/299)

### Dependencies and file ownership

- Depends on the v0.5.0 freeze (#175), core-297 and core-298.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Deployment/runtime target migrations preserve access secrecy and platform ownership boundaries.
- [ ] AC-002 — Supported upgrade paths have non-mutating preflight.
- [ ] AC-003 — Risky durable-state changes establish an appropriate recovery path first.
- [ ] AC-004 — Post-upgrade verification gates success.
- [ ] AC-005 — Rollback/recovery behavior is documented per migration class.
- [ ] AC-006 — Deprecated compatible input remains usable according to the published policy.
- [ ] AC-007 — New writers emit the canonical current representation.
- [ ] AC-008 — Upgrade/deprecation output is concise and actionable.
- [ ] AC-009 — Failure tests cover incompatible state, migration failure and verification failure.
- [ ] AC-010 — No later-runtime upgrade machinery is introduced speculatively.
- [ ] AC-011 — Validation follows `docs/DEVELOPMENT_GUIDELINES.md`.
- [ ] AC-012 — Provider artifact/digest changes are visible in upgrade preflight.
- [ ] AC-013 — Provider descriptor deprecations follow the published compatibility policy.
- [ ] AC-014 — A compatible provider patch/minor upgrade does not require portable application changes.
- [ ] AC-015 — An incompatible provider/protocol/contract combination fails before mutation with an actionable recovery path.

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
id: "core-299"
card_number: "0503-001"
project: "baseharbor"
card_short_title: "secure upgrades, recovery and"
type: "feature"
areas: ["lifecycle"]
iteration: null
card_kind: "product"
release: "v0.5.x"
version: "v0.5.3"
parent: "v0.5.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-297","core-298","t-20261017-release-0-5-3-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#299","uri":"https://github.com/mcpdev80/baseharbor/issues/299"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-297, core-298, t-20261017-release-0-5-3-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-009":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-010":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-011":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-012":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-013":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-014":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-015":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-299","card_number":"0503-001","card_short_title":"secure upgrades, recovery and","areas":["lifecycle"],"type":"feature","release":"v0.5.x","version":"v0.5.3","parent":"v0.5.x","owner":"","kanban_lane":"planned","kanban_summary":"Make upgrades predictable and recoverable while keeping the normal workflow simple — a safe upgrade should feel boring. Model:…","kanban_status":"planned","kanban_title":"0503-001 · secure upgrades, recovery and","depends_on":["core-297","core-298","t-20261017-release-0-5-3-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#299"],"source_updated":"2026-10-15T16:53:58Z","labels":["kind/feature","area/recovery","area/compatibility"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"f8159ac43647fb6f79ff8d64c0306db32181c96aa7dd00fae0531eeb856480a5"}
-->
