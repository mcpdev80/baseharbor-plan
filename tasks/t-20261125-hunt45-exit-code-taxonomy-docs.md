---
id: t-20261125-hunt45-exit-code-taxonomy-docs
card_number: 0428-321
card_short_title: document baha exit-code
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Document the baha process exit-code taxonomy at the user-facing surface: 0 success, 1 runtime failure, 2 usage error, 130…"
kanban_title: 0428-321 · document baha exit-code
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1866"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1866@685c47dcb136f4ad528e661d4781743448c09988"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/45916731635", "https://github.com/mcpdev80/baseharbor/actions/runs/46185490062", "https://github.com/mcpdev80/baseharbor-plan/pull/277", "https://github.com/mcpdev80/baseharbor-plan/commit/c505dc62ae89d4329f8f578331e13342d37db76f", "https://github.com/mcpdev80/baseharbor-demo/pull/193", "https://github.com/mcpdev80/baseharbor-demo/commit/ab4bf491a1af8cd8da84690f8133fc763e70ef17", "https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104781166", "https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104781022", "https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104371984", "https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104372006", "https://github.com/mcpdev80/baseharbor/pull/1866", "https://github.com/mcpdev80/baseharbor/actions/runs/47278842171", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111", "https://github.com/mcpdev80/baseharbor/commit/60657c674e561ae4796b5552383d3861d0873bf3", "https://github.com/mcpdev80/baseharbor/commit/357443fc5247e55429b0573f63aa488b64aafbe0", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194293987", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426861", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426554", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426972", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194427108", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194427067", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194547027", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194547340", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145195492625", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145195492634", "https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145212642757"]
---

- [x] t-20261125-hunt45-exit-code-taxonomy-docs · CLI: document baha exit-code taxonomy and machine coverage check #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1866](https://github.com/mcpdev80/baseharbor/pull/1866)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/45916731635), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062), [proof 3](https://github.com/mcpdev80/baseharbor-plan/pull/277), [proof 4](https://github.com/mcpdev80/baseharbor-plan/commit/c505dc62ae89d4329f8f578331e13342d37db76f), [proof 5](https://github.com/mcpdev80/baseharbor-demo/pull/193), [proof 6](https://github.com/mcpdev80/baseharbor-demo/commit/ab4bf491a1af8cd8da84690f8133fc763e70ef17), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104781166), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104781022), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104371984), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104372006), [proof 11](https://github.com/mcpdev80/baseharbor/pull/1866), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47278842171), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111), [proof 14](https://github.com/mcpdev80/baseharbor/commit/60657c674e561ae4796b5552383d3861d0873bf3), [proof 15](https://github.com/mcpdev80/baseharbor/commit/357443fc5247e55429b0573f63aa488b64aafbe0), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194293987), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426861), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426554), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426972), [proof 20](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194427108), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194427067), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194547027), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194547340), [proof 24](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145195492625), [proof 25](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145195492634), [proof 26](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145212642757)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1866](https://github.com/mcpdev80/baseharbor/pull/1866)  
**Source:** 
<!-- /generated:links -->

## Goal

Document the baha process exit-code taxonomy at the user-facing surface: 0 success, 1 runtime failure, 2 usage error, 130 SIGINT, 143 SIGTERM, plus the `baha app exec` child-status passthrough (1-255), and keep the documentation honest with a machine-coverage check. Hunt H-V45 F1 (see intake mapping).

## Scope

- In scope: docs/reference/cli.md (new exit-code section), docs/reference/errors.md (cross-link from outcome classes to process exit codes), scripts/ documentation-audit or CLI contract test asserting the documented set matches cli.ExitCode behavior.
- Out of scope: changing any exit-code behavior itself (card 0428-322 owns the app exec collision decision).

## Acceptance

- Each criterion as a plain bullet.
- docs/reference/cli.md states each code, where it originates (file:line anchors: internal/cli/cli.go:113-127, cmd/baha/main.go:61-63,83-86) and that `baha app exec` passes the child status through; docs/reference/errors.md links the outcome classes to these codes.
- A check (test or scripts/documentation-audit.sh row) fails if cli.ExitCode produces a code outside the documented set or the docs document a code the implementation cannot produce.
- Hunt akte: https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv45-cli-errors/hunt-1.md (finding F1).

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

- Owned files or areas: as listed in Scope.
- Shared files: docs/reference/cli.md and docs/reference/errors.md are shared with the sibling H-V45 cards (0428-321/322/323) - coordinate to avoid overlapping rewrites.

## Handoff

- Cast from bug hunt H-V45 (Funde->Karte-Pflicht), intake akte evidence/r28-welle6-2026-11-27/bughunt-hv45-cli-errors/intake-1.md, anchor develop 2a141387dbbaf24f52501a0f66f1abf61cf8fcda (verified live at intake). Unassigned; no branch or PR yet.

## Handoff to Codeman (2026-11-29)

PR #1866 is open at 5974c2d80df8396c6434ec511dcb719d18ba73e1, replacing the stale 3702c095 head previously listed. Docker and Podman data-capabilities selected runtime checks fail. Investigate current logs and qualify the corrected head.

## Historical Plan evidence reconciliation — 2026-11-30

Independent Codex is reconciling existing Plan PR [#277](https://github.com/mcpdev80/baseharbor-plan/pull/277), which contains historical evidence for product PR #1866 at `5974c2d80df8396c6434ec511dcb719d18ba73e1` and failed run [46185490062](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062). Its provenance text incorrectly says Plan #273, which is a different PR; the existing #277 branch is being corrected without removing the historical record. This evidence-only work does not claim the product implementation or alter this card’s waiting dependency. #1884 remains open, so any fix claim must remain candidate-only until verified.

## Historical evidence merged — 2026-11-30

Plan [PR #277](https://github.com/mcpdev80/baseharbor-plan/pull/277) was independently reviewed, passed [Plan validation 46381630857](https://github.com/mcpdev80/baseharbor-plan/actions/runs/46381630857), and merged as [`c505dc62ae89d4329f8f578331e13342d37db76f`](https://github.com/mcpdev80/baseharbor-plan/commit/c505dc62ae89d4329f8f578331e13342d37db76f). The evidence file preserves the historical #1866 failure and marks the incorrect Plan PR number, incomplete CI census and unverified cancellation count explicitly. This closes only the planning evidence PR. Product PR #1866 and the card remain waiting for the dependency and correction/requalification; historical failed evidence is not a passing result.

## Historical preserved dependency record — 2026-12-04

PR #1866 has failing runtime checks; correction and requalification remain.


## Historical dependency disposition — 2026-12-04 (superseded by the current exact-candidate status below)

The former `depends_on` edge to 0428-284/#1812 is removed. The verified #1866 change documents CLI exit codes and tests/documentation coverage; it has no direct product dependency on #1812. The earlier serial wait remains historical, as do the older owner `REVIEW — HOLD` comments tied to heads `cdb6e4d…` and `03354deb…`; no hold was found on current PR head `5974c2d80df8396c6434ec511dcb719d18ba73e1`. No acceptance or check waiver follows from removing the planning edge.

Qualification remains open for real, separate reasons. #1866 is still OPEN and currently `DIRTY` on base `6944e8761af6f07b801f55e39bb9a5409226c10b`; the recorded exact run [46185490062](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062) failed both selected Atomic runtime jobs ([Docker 141104781166](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104781166), [rootless Podman 141104781022](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104781022)). Its separate Native Docker [141104371984](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104371984) and Native Podman [141104372006](https://github.com/mcpdev80/baseharbor/actions/runs/46185490062/job/141104372006) jobs passed on that historical head, but do not replace fresh exact-head checks. Reconcile #1866 normally with current `develop`, resolve the live conflicts, then obtain fresh exact-head Hosted qualification with both Atomic and both Native runtime checks and the required selected checks.

The shared Demo runtime fixture source is Demo PR [#193](https://github.com/mcpdev80/baseharbor-demo/pull/193), which passed exact-head run [47274591554](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47274591554) at `ab4bf491a1af8cd8da84690f8133fc763e70ef17` and merged into Demo `develop` as `dae6f80de75dea0daeec98fe53e9488cfce70464` (tree `83640256c18aacc1d82ac11fc9745e3d43f97f91`; parents are prior Demo develop `3bd8fbe6abd4e5f41dc5d59ce214d30ce27284a9` and the exact PR head). The Demo shared fixture qualification is now complete. This does not resolve #1866’s failed selected Atomic runtime checks and does not qualify its Core candidate; keep both Atomic and both Native routes plus required exact-head checks in place. It is not a formal product dependency on Core #1812.


## Historical candidate snapshot — 2026-12-04

Core #1866 advanced beyond exact head `d4609d35f2d654e2c14abef27cf718996b73c28c`; its recorded Hosted run [47278842171](https://github.com/mcpdev80/baseharbor/actions/runs/47278842171) is now completed. There is no active Hosted PR run represented by this card. Keep the existing PR and historical evidence linked above; this snapshot is not a current candidate or acceptance claim. The card remains Planned until fresh exact-current-Develop qualification and required checks are recorded.


## Historical exact candidate snapshot — 2026-12-04

At that snapshot, the official `pull_request` run [47376900111](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111) was still in progress. Its trusted `pr-plan.json` artifact bound `head_sha` to `685c47dcb136f4ad528e661d4781743448c09988`, `integration_sha` to [60657c674e561ae4796b5552383d3861d0873bf3](https://github.com/mcpdev80/baseharbor/commit/60657c674e561ae4796b5552383d3861d0873bf3), and both `merge_base_sha` and `target_base_sha` to `7c0774ab63d329f7080c1bfc51924e3ff3564b4d`. The synthetic merge had the target base and PR head as ordered parents, with tree `2b33a90f2d2518e18d7aa2dc916583bf7f25c660`. This was a candidate snapshot only; it is superseded by the completed run and merge recorded below.

## Stage A — exact merged candidate under review — 2026-12-04

Core #1866 was protected-merged to `develop` as [357443fc5247e55429b0573f63aa488b64aafbe0](https://github.com/mcpdev80/baseharbor/commit/357443fc5247e55429b0573f63aa488b64aafbe0), with exact PR head `685c47dcb136f4ad528e661d4781743448c09988`, ordered parents `7c0774ab63d329f7080c1bfc51924e3ff3564b4d` and `685c47dcb136f4ad528e661d4781743448c09988`, and tree `2b33a90f2d2518e18d7aa2dc916583bf7f25c660`. The exact-head/base official `pull_request` run [47376900111](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111) completed successfully before merge. Its trusted planning job [145194293987](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194293987) and integration snapshot bind that run to the head, target base, and tree above.

The named CLI-1 record `TestFirstSIGTERMUsesCancellationExit130` passed in job [145194426861](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426861). The uncached affected-Go job [145194426554](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426554) ran with `BASE_SHA=7c0774ab63d329f7080c1bfc51924e3ff3564b4d`, `UNIT_SCOPE=cli`, and passed `internal/cli`; this package implements the documented 130/143 helper mapping. This evidence does not claim a real 143 subprocess test. Strict German and English MkDocs jobs [145194426972](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194426972) and [145194427108](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194427108), plus documentation audit [145194427067](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194427067), passed.

All four existing runtime routes passed independently: Native Docker [145194547027](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194547027), Native Podman [145194547340](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145194547340), Atomic Docker [145195492634](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145195492634), and Atomic Podman [145195492625](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145195492625). Required App 15368 job [145212642757](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111/job/145212642757) also passed. This Stage A records the exact merged work for independent review only; it does not accept the card. 0428-322 remains a separate card, and no real 143 subprocess result is asserted.

## Stage B — acceptance — 2026-12-04

The live GitHub witness confirms Core #1866 is closed as merged to `develop`, at exact reviewed head `685c47dcb136f4ad528e661d4781743448c09988`, with merge commit `357443fc5247e55429b0573f63aa488b64aafbe0` and merge time `2026-12-04T17:02:55Z`. The ordered parents and tree match the tested integration snapshot recorded in Stage A. The exact-head Hosted run [47376900111](https://github.com/mcpdev80/baseharbor/actions/runs/47376900111) is successful, including the named SIGTERM-130 subprocess regression, affected `internal/cli` package mapping coverage, strict English/German documentation and audit jobs, all four existing Native/Atomic Docker/Podman runtime routes, and Required App 15368.

The acceptance scope is the existing documentation and machine-coverage requirement for exit codes 0, 1, 2, 130, 143, and `baha app exec` child-status passthrough. Evidence supports a real SIGTERM-130 subprocess pass and 143 helper mapping; it does not claim a 143 subprocess test. The exact merged change and all recorded criteria are satisfied. This accepts only 0428-321; 0428-322 remains separate.
