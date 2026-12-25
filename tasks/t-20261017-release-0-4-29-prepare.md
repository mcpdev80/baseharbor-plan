---
id: t-20261017-release-0-4-29-prepare
card_number: "0429-011"
card_short_title: "complete ecosystem readiness"
type: acceptance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: prepare
parent: v0.4.29
owner: ""
kanban_lane: planned
kanban_summary: Finish every prerequisite for complete-ecosystem pre-release readiness.
kanban_status: planned
kanban_title: "0429-011 · complete ecosystem readiness"
priority: normal
depends_on: [t-20261017-release-0-4-29-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-29-prepare · v0.4.29 · Pre-release: complete ecosystem readiness and candidate preparation #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Required by:** [t-20261017-release-0-4-29-qualify](t-20261017-release-0-4-29-qualify.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Finish every prerequisite for complete-ecosystem pre-release readiness.

## Scope and acceptance

- Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- Accept all assigned implementation/CI/docs/consumer tasks and verify release-note/epic criteria, even when no executable children have been cut. Accepted cards alone do not prove release readiness; inspect deferred or waived test debts explicitly.
- Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor and Demo compatibility; Console and Node Connector remain archived; real supported developer journeys, auth/mTLS and cleanup tests.
- Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- For v0.4.29 specifically, freeze the **final integrated** Core commit/tree, matching Demo commit and Core pin, exact toolchain/build/container/CLI identities, workflow blobs and test inventory only after all known findings are accepted, including 0429-045 and every required existing corrective card 0429-050 through 0429-070 (and only subsequently verified genuine release blockers under the frozen scope). Updates (0429-014) owns this prerequisite chain; inspect the canonical current release scope, not a hard-coded historic list as a substitute. Include the bounded final native developer-journey acceptance and the existing required per-engine/consumer qualification inventory in the dossier for 0429-013. Prior exploratory and partial reruns are useful diagnosis only, not final candidate evidence. Do not start another exploratory Bug Hunt or duplicate the hosted qualification.
- Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Use the published increment matrix, not a second feature board. Identify one immutable candidate and the still-required checks; do not turn evidence collection into another product PR. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.
