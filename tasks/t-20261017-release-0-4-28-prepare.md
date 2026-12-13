---
id: t-20261017-release-0-4-28-prepare
card_number: "0428-003"
card_short_title: "complete ecosystem readiness"
type: acceptance
areas: [release]
release: v0.4.28
version: v0.4.28
release_stage: prepare
parent: v0.4.28
owner: ""
kanban_lane: planned
kanban_summary: Finish every prerequisite for complete-ecosystem pre-release readiness.
kanban_status: planned
kanban_title: "0428-003 · complete ecosystem readiness"
priority: normal
depends_on: [t-20261017-release-0-4-28-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
early: true
---

- [ ] t-20261017-release-0-4-28-prepare · v0.4.28 · Pre-release: complete ecosystem readiness and candidate preparation #task #release/v0-4-28 #status/planned #view/waiting #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-28-updates](t-20261017-release-0-4-28-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-updates](t-20261017-release-0-4-28-updates.md)  
**Required by:** [t-20261017-release-0-4-28-qualify](t-20261017-release-0-4-28-qualify.md)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Finish every prerequisite for complete-ecosystem pre-release readiness.

## Scope and acceptance

- Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- Accept all assigned implementation/CI/docs/consumer tasks and verify release-note/epic criteria, even when no executable children have been cut. Accepted cards alone do not prove release readiness; inspect deferred or waived test debts explicitly.
- Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor and Demo compatibility; archived Console and Node Connector are excluded; real supported developer journeys, auth/mTLS and cleanup tests.
- Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Candidate handoff

- Reconcile open scoped cards with their current merged heads and evidence. Close already accepted work without reopening a product PR. A still-open task may leave the release only with a documented disposition, intact evidence and no loss of a required product guarantee. Never report a deferred or failed check as passed.
- Verify that the exact Core candidate declares v0.4.28 in the gate map **and** coverage catalog, agrees with the canonical release requirements, contains the intended Demo pin and has no unresolved shared-file owner conflict. Record the full Core and Demo SHAs. A newer Demo commit is not acceptance without compatibility evidence.
- Check the candidate's actual Qualify and Publish workflow contract before any full run. The proposed path is one promotion PR with one full qualification; publication must consume the exact tree-bound outputs, not repeat the matrix or use older evidence. If the workflow lacks either per-platform BuildKit provenance or the required signed index evidence, repair and prove the candidate build/verification route first using targeted checks. Do not change previously published tags or relax required provenance.
- Handoff: candidate tree and ordered remaining prerequisites with their actual owners. No promotion, tag, public image push or release publication belongs to Prepare.

## Observed pre-freeze blockers

- The current [Core requirements](https://github.com/mcpdev80/baseharbor/blob/4a0b85fbfcc27014275c48a0a9ca171b834c7d60/scripts/release-requirements.json) give v0.4.28 its own gates and inherit affected coverage from v0.4.27. A label-only rollover fails catalog validation. Preserve the inherited affected gates and prove both validation and selection for the version pair; do not erase entries merely to make validation green.
- The [runtime archive build](https://github.com/mcpdev80/baseharbor/blob/4a0b85fbfcc27014275c48a0a9ca171b834c7d60/.github/workflows/pre-release.yml#L658-L674) disables BuildKit provenance; the [index signature](https://github.com/mcpdev80/baseharbor/blob/4a0b85fbfcc27014275c48a0a9ca171b834c7d60/.github/workflows/release.yml#L221-L242) is created in publication. Neither satisfies pre-promotion evidence. Before full qualification, use a small representative OCI rehearsal to verify both platform subject digests, `vcs:revision`, BuildKit's `COMMIT` and the candidate-bound signed index digest. The targeted rehearsal is not a full release qualification.
- Demo [#189](https://github.com/mcpdev80/baseharbor-demo/pull/189) has a merged candidate SHA `7b6e5a0de6e59b0c7a0b693f87e9e83114bcddd3`, ahead of the recorded pin. Verify it with the selected Core candidate and the regular Docker/rootless Podman route before changing the released pin; a Git ancestry comparison alone is not consent acceptance.

## Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.
