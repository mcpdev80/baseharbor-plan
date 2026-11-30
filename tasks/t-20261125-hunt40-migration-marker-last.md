---
id: t-20261125-hunt40-migration-marker-last
card_number: "0428-310"
card_short_title: "orgconfig migrateToCanonical"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w399-0428-289-providers
kanban_status: wait
kanban_lane: wait
kanban_summary: "One or two sentences: the observable outcome."
kanban_title: 0428-310 · orgconfig migrateToCanonical
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1881]
sources: []
blocker: ""
wait_reason: "R6 content PASS at 1cd5029f71 (w403 seam-fix + develop merge; pair 46057404217/46058741643 pull_request terminal, class-A duo red; verdict akte evidence/2026-11-27/0428-310/verdict-r6-w267.md; force-with-lease transport incident logged, no content consequence) — content lift-ready, CI qualification post-lift (#136 + fan-in #1861-#1863)"
resolution: ""
evidence: []
---

- [ ] t-20261125-hunt40-migration-marker-last · 0428 hunt H-V40: orgconfig migrateToCanonical writes marker LAST (crash-window) #task #release/v0-4-28 #status/wait #view/wait #kind/task
    <!-- generated:card -->
    **Owner:** w399-0428-289-providers  
    **PR:** [baseharbor#1881](https://github.com/mcpdev80/baseharbor/pull/1881)  
    **Waiting:** R6 content PASS at 1cd5029f71 (w403 seam-fix + develop merge; pair 46057404217/46058741643 pull\_request terminal, class-A duo red; verdict akte evidence/2026-11-27/0428-310/verdict-r6-w267.md; force-with-lease transport incident logged, no…  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w399-0428-289-providers  
**Priority:** not set  
**PRs:** [baseharbor#1881](https://github.com/mcpdev80/baseharbor/pull/1881)  
**Source:** 
<!-- /generated:links -->

## Goal

One or two sentences: the observable outcome.

## Scope

- In scope:
- Out of scope:

## Acceptance

- Each criterion as a plain bullet. Do not use checkboxes here: only the card line above is a checkbox.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas:
- Shared files: coordinate through the owning task.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from hunt H-V40 (akte evidence/w173/hunt-v40-upgrade-migration.md, plan 77f681922): internal/orgconfig/store.go migrateToCanonical:305-320 writes the once-only migration marker AFTER canonical file moves - crash in between re-runs or loses canonicalization. Make marker-first or transactional + regression for interrupted migration.

## Same-PR coverage assessment — 2026-11-30

Independent read-only assessment against develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`: merged #1894 permits additive candidate coverage for changed, previously unowned paths. The #1881 candidate already contains rows for its three changed orgconfig paths, so #1885 is not a blanket technical prerequisite for this candidate. The rows and selected gates still need substantive review for coverage completeness, current-base integration, exact-head checks and independent review. The old post-lift evidence above is historical; this note does not assert that #1881 is qualified or change its owner/status.
