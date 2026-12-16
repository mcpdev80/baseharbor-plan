---
id: t-20261017-release-0-4-28-1-prepare
type: acceptance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: prepare
parent: v0.4.28.1
owner: mcpdev80
kanban_status: active
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2113"]
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49721012232", "https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c"]
---

- [ ] t-20261017-release-0-4-28-1-prepare · v0.4.28.1 · Pre-release: complete ecosystem readiness and candidate preparation #task #release/v0-4-28-1 #status/active #view/active #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232), [proof 2](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Required by:** [t-20261017-release-0-4-28-1-qualify](t-20261017-release-0-4-28-1-qualify.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113)  
**Source:** 
<!-- /generated:links -->

## Goal

Prepare the ecosystem release-readiness dossier while feature work is tracked on CardBoard.

## Scope and acceptance

- At the release-window begin marker, verify the candidate Core's `scripts/pr-gate-map-v1.json` `release` label equals `v0.4.28.1`. A mismatch is a red flag that blocks Prepare; update the map label and catalog regression in the same reviewed candidate before proceeding. Record the exact Core SHA and observed label.
- Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- Track outstanding implementation/CI/docs/consumer scope in the existing feature cards, epics and release view, without copying all task dependencies into this preparation card. Inventory release-note/epic criteria and deferred or waived test debts; qualification remains blocked until all required scope is accepted.
- Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor and Demo compatibility; archived Console and Node Connector are excluded; real supported developer journeys, auth/mTLS and cleanup tests.
- Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; all release scope is verified at qualification, not duplicated here.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. Apply the canonical lifecycle to v0.4.28.1, preserving existing release and security rules.

- 2026-12-16: Drafted the EN/DE release notes, changelog, inherited gate catalog and an exact Demo pin. The [release metadata routing defect](t-20261216-hotfix-release-metadata-ci-routing.md) blocks the protected preparation candidate. Formal qualification is pending authorization after readiness.

- 2026-12-16: The protected Main tip `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` adds only [publication recovery for v0.4.28](https://github.com/mcpdev80/baseharbor/pull/2074). Creating the absent maintenance branch from the immutable tag was denied by the [existing linear-history rule](https://github.com/mcpdev80/baseharbor/rules/28350696). Reconcile the exact Main ancestor into the tested hotfix branch. Future qualification can then target Main with the intended unchanged candidate tree. The [release impact routing correction](t-20261216-hotfix-release-impact-routing.md) is in progress. No promotion PR was opened.

## Frozen candidate and targeted verification

- The protected hotfix [Core commit](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c) is `523730ac47a25d0392366e4bdc418178a5a2de4c` with tree `92003c2c344f7b2cdf1dc7f274d52415f12922de`. The [exact Demo commit](https://github.com/mcpdev80/baseharbor-demo/tree/7322fa6ee21f4c74f549c4243581bd5b5a28a750) is `7322fa6ee21f4c74f549c4243581bd5b5a28a750`. The protected metadata PR verified that pin, the active v0.4.28.1 gate catalog, both strict information sites and the candidate Pages build. [Selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232)
- Main `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` is an ancestor of Core and the dry merge tree equals the frozen tree. The published v0.4.28 tag remains the baseline. The v0.4.28.1 tag has no ref.
- The first targeted reference journeys reached Core readiness and failed during fresh managed enrollment on both engines. The remaining stock groups were blocked. HF-17 and HF-18 track the two verified causes. The separate Team Authority run passed on both engines for the first pair. Readiness requires the corrected exact pin and a new pair of clean journeys. [Rootless Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49721450790) · [Rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49721489376) · [Team Authority](https://github.com/mcpdev80/baseharbor/actions/runs/49721509507)
- The main develop product forward-port passed protected CI and merged. The corrective incremental validation metadata is also integrated on develop. Its catalog maps the managed session verifier to the existing protected lifecycle and both native onboarding routes for the final product forward-port. [Product checks](https://github.com/mcpdev80/baseharbor/actions/runs/49719097989) · [Develop CI policy](https://github.com/mcpdev80/baseharbor/pull/2117) · [Final product forward-port](https://github.com/mcpdev80/baseharbor/pull/2119)
- Local reproduction also exposed wrong issuer selection in four later stock groups and missing re-enrollment after the owned backup/restore reset. HF-19 retains independent atomic X.509 and editor coverage. A check-only dry plan using the revised Demo diff selects 31 existing affected gates, including the recovery, destroy and reconciliation groups on both engines. [Demo continuity correction](https://github.com/mcpdev80/baseharbor-demo/pull/204)
