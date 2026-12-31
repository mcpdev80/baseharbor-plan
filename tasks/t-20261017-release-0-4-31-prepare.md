# 0431-003 — complete ecosystem readiness

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.4.31 · **Iteration:** Unassigned

## Goal

Finish every prerequisite for complete-ecosystem pre-release readiness.

## Requirements and scope

**Original title:** v0.4.31 · Pre-release: complete ecosystem readiness and candidate preparation

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.4.31](../releases/v0.4.31.md) (v0.4.31)
- **Depends on:** [t-20261017-release-0-4-31-updates](t-20261017-release-0-4-31-updates.md)
- **Required by:** [t-20261017-release-0-4-31-qualify](t-20261017-release-0-4-31-qualify.md)
- **Owner:** unassigned
- **Priority:** normal
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- [ ] AC-002 — Accept all assigned implementation/CI/docs/consumer tasks and verify release-note/epic criteria, even when no executable children have been cut. Accepted cards alone do not prove release readiness; inspect deferred or waived test debts explicitly.
- [ ] AC-003 — Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor, Demo, Console and Node Connector compatibility; real supported developer journeys, auth/mTLS and cleanup tests.
- [ ] AC-004 — Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- [ ] AC-005 — Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- [ ] AC-006 — Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Tests and verification

### Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Implementation and evidence

### Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-release-0-4-31-prepare"
card_number: "0431-003"
project: "baseharbor"
card_short_title: "complete ecosystem readiness"
type: "gate"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.31"
version: "v0.4.31"
parent: "v0.4.31"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["t-20261017-release-0-4-31-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-console","display_name":"mcpdev80/baseharbor-console"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-node-connector","display_name":"mcpdev80/baseharbor-node-connector"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: t-20261017-release-0-4-31-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-31-prepare","card_number":"0431-003","card_short_title":"complete ecosystem readiness","type":"acceptance","areas":["release"],"release":"v0.4.31","version":"v0.4.31","release_stage":"prepare","parent":"v0.4.31","owner":"","kanban_lane":"planned","kanban_summary":"Finish every prerequisite for complete-ecosystem pre-release readiness.","kanban_status":"planned","kanban_title":"0431-003 · complete ecosystem readiness","priority":"normal","depends_on":["t-20261017-release-0-4-31-updates"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo","mcpdev80/baseharbor-console","mcpdev80/baseharbor-node-connector"],"prs":[],"sources":[],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"5eaa12a179fc8e5400bb2693175b1cd6b008427b7c3e7e48a706a228ef2ed8df"}
-->
