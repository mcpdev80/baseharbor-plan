---
id: t-20261125-hunt40-migration-marker-last
card_number: "0428-310"
card_short_title: "orgconfig migrateToCanonical"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Migrate a legacy world-writable organization selection into the private canonical location without losing the selection or…
kanban_title: 0428-310 · orgconfig migrateToCanonical
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1881]
merge_heads: [mcpdev80/baseharbor#1881@d533d078d6166d434cf87c961057b51de1f66cbf]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1881", "https://github.com/mcpdev80/baseharbor/actions/runs/47261299689", "https://github.com/mcpdev80/baseharbor/commit/71a5dce22a71cd4007b4f7c7bfef061743484d74", "https://github.com/mcpdev80/baseharbor/pull/1885"]
kanban_followup_needed: ""
---

- [x] t-20261125-hunt40-migration-marker-last · 0428 hunt H-V40: orgconfig migrateToCanonical writes marker LAST (crash-window) #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1881](https://github.com/mcpdev80/baseharbor/pull/1881)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1881), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47261299689), [proof 3](https://github.com/mcpdev80/baseharbor/commit/71a5dce22a71cd4007b4f7c7bfef061743484d74), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1885)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1881](https://github.com/mcpdev80/baseharbor/pull/1881)  
**Source:** 
<!-- /generated:links -->

## Goal

Migrate a legacy world-writable organization selection into the private canonical location without losing the selection or claiming completion before the data and marker are durable.

## Scope

- In scope: `internal/orgconfig/migration.go`, `internal/orgconfig/store.go`, `internal/orgconfig/migration_marker_test.go`, `scripts/pr-gate-coverage.json`, `docs/de/how-to/operator-api.md`, `docs/how-to/operator-api.md`.
- Keep the established data-before-marker ordering; verify marker contents and propagate marker-write or directory-sync errors while preserving a valid migrated selection. Cover interruption, retry and idempotence in focused tests, including failure of the final marker-directory sync.
- Restore the unrelated operator API documentation deletions currently present in PR #1881 so the final candidate contains no documentation changes.
- Include only additive CI mapping needed for these changed paths and tests in this same PR. Coordinate `scripts/pr-gate-coverage.json` with active card 0428-306; do not write that shared file until its current owner releases it. No workflow changes or CI rerun in this disposition.
- Out of scope: unrelated product behavior, API documentation changes, workflow files, separate catalog PRs, and any CI/branch-protection bypass.

## Acceptance

- Canonical data is durable before the completion marker can be accepted; a failed final directory sync is reported and retried before the marker is honoured on load or save.
- A valid migrated selection remains recoverable on an error; a damaged marker and legacy-selection re-adoption do not fabricate completion.
- Focused tests execute through the applicable existing CI route on the final candidate; document the exact head, executed checks and results. Independent review and green required checks precede merge.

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

- Owned files or areas: `internal/orgconfig/migration.go`, `internal/orgconfig/store.go`, `internal/orgconfig/migration_marker_test.go`, `scripts/pr-gate-coverage.json`, `docs/de/how-to/operator-api.md`, `docs/how-to/operator-api.md` (documentation paths only to restore the current out-of-scope PR deletions).
- Shared files: `scripts/pr-gate-coverage.json`; sequence only this mapping edit after 0428-306 releases the file.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Current acceptance — Stage A (2026-12-04)

- Independent code review: APPROVE for `df74c94921c424cc317b156e75e328bb61cf8300` on Core develop `c84345c08f3077f2d9d574aaee8effecb3736e96`. The final PR head `d533d078d6166d434cf87c961057b51de1f66cbf` has byte-identical `internal/orgconfig/{migration.go,migration_marker_test.go,store.go}` blobs to that reviewed candidate. Its net diff against its exact base `1e83cc8b8d9b4cfac500ac2eb806fafb22842fdd` is exactly those three paths; unrelated API documentation changes are absent.
- Exact PR evidence: #1881 head `d533d078d6166d434cf87c961057b51de1f66cbf`, merged as `71a5dce22a71cd4007b4f7c7bfef061743484d74`; exact-host run [47261299689](https://github.com/mcpdev80/baseharbor/actions/runs/47261299689). Required job `144805752992` succeeded. The triggered `PR · Affected Go packages` job `144801209206` passed and its log shows `internal/orgconfig` successful.
- Test binding is normal Go package auto-discovery: changed files `internal/orgconfig/migration.go`, `store.go`, and `migration_marker_test.go` trigger the unfiltered affected-package job independent of `unit_scope`; the job checked out synthetic merge `1d158cbd928149e3e20b201d353e0723eab7b8a2`, which merges the exact PR head with exact base. The package run includes the migration-marker regressions `TestSyncDirFailureRecoversByRetainingCanonicalSelection`, `TestFinalMarkerDirectorySyncFailureIsRetriedBeforeTrust`, `TestMarkerFileSyncFailureIsRetriedBeforeTrust`, `TestSaveRepairsMissingMarkerBeforeReplacingExistingCanonical`, and `TestMissingCanonicalMarkerSyncFailureDoesNotReadoptLegacy`.
- This change is private filesystem-state durability and error/retry behavior; it does not change Docker/Podman provider or runtime behavior, so no native runtime gate is applicable. The normal package route ran rather than relying on a skipped unit shard.
- Stage B records the exact merge witness and closes only 0428-310. Consent/storage catalog work associated with #1885 remains separate under its open #1918 follow-up; this card does not claim or close either.

## Accepted — Stage B (2026-12-04)

- `scripts/witness.py write mcpdev80/baseharbor 1881 --head d533d078d6166d434cf87c961057b51de1f66cbf` read GitHub and verified #1881 merged at exact head `d533d078d6166d434cf87c961057b51de1f66cbf` as `71a5dce22a71cd4007b4f7c7bfef061743484d74` on `develop`, merged `2026-12-04T03:56:10Z`. The exact returned merge witness is registered at `migration/witness/records.json`.
- Required PR check `144805752992` and the `PR · Affected Go packages` job `144801209206` passed in exact-head run `47261299689`; the latter executed `internal/orgconfig` successfully. The source and test route, exact regression names, synthetic merge checkout and trigger are recorded above. The package route was not skipped; no separate native runtime acceptance applies to this filesystem-only change.
- The exact reviewed orgconfig blobs are unchanged in the merged PR tree. Only this 0428-310 card is closed. #1885 consent/storage catalog work remains separate under the open #1918 follow-up; neither sibling is claimed, modified, or closed here.

## Development reset disposition

[#1885](https://github.com/mcpdev80/baseharbor/pull/1885) was closed unmerged at `af6cd4e3d2bd8a5e4a52e2a33bcfc613204b3da0`. It proposed shared runtime catalog rows for both the orgconfig migration and the retired #1884 consent candidate. The accepted orgconfig migration used the existing affected-package route in #1881. Future consent work determines and proves its own focused routes under 0428-292.

## Task

Cast from hunt H-V40 (akte evidence/w173/hunt-v40-upgrade-migration.md, plan 77f681922): internal/orgconfig/store.go migrateToCanonical:305-320 writes the once-only migration marker AFTER canonical file moves - crash in between re-runs or loses canonicalization. Make marker-first or transactional + regression for interrupted migration.

## Earlier candidates (2026-11-30 to 2026-12-02)

The review of `2e81d55fd019c54fecc79875f21b1ba5c6fdfc33` found that a retry could trust a readable marker even after its directory sync failed. Follow-up `01cbcfd550cdcc329006357c0e730d91dd7b7b24` added confirmation on retry. Commit `6d308fe115528bf85728cc410a91367da4b243f6` added marker-file sync before directory sync, with a regression for each failure path. The earlier candidate also carried two unrelated API documentation deletions and proposed data-capabilities coverage rows. The final patch restores both documents and uses the existing affected-package route for the three `internal/orgconfig` files, as recorded above.
