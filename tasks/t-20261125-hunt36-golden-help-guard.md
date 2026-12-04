---
id: t-20261125-hunt36-golden-help-guard
card_number: 0428-306
card_short_title: add golden --help snapshot CI
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Keep the public CLI help surface versioned and reviewable: the golden snapshot inventories every executable command and matches…"
kanban_title: 0428-306 · add golden --help snapshot CI
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1874"]
sources: []
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor-plan/pull/220
  - https://github.com/mcpdev80/baseharbor-plan/pull/224
  - https://github.com/mcpdev80/baseharbor-plan/pull/228
  - https://github.com/mcpdev80/baseharbor/actions/runs/45993109149
  - https://github.com/mcpdev80/baseharbor/actions/runs/45994654068
  - https://github.com/mcpdev80/baseharbor/actions/runs/46859457777
  - https://github.com/mcpdev80/baseharbor/actions/runs/47300577509
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139
  - https://github.com/mcpdev80/baseharbor/commit/e1632ea882c7de97bfc30dbb1d29d500b558a1fc
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145269904850
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078765
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078838
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078864
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078917
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078857
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078947
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079013
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079037
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079080
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079115
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079157
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079158
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079211
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145271086457
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145271086540
  - https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145284637240
blocker: ""
merge_heads: ["mcpdev80/baseharbor#1874@058964307c3d0f58b0c19c74a7075c4178a33e10"]
---

- [x] t-20261125-hunt36-golden-help-guard · 0428 hunt H-V36: add golden --help snapshot CI guard for config/flag surface #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1874](https://github.com/mcpdev80/baseharbor/pull/1874)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/pull/220), [proof 2](https://github.com/mcpdev80/baseharbor-plan/pull/224), [proof 3](https://github.com/mcpdev80/baseharbor-plan/pull/228), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/45993109149), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/45994654068), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46859457777), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47300577509), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139), [proof 9](https://github.com/mcpdev80/baseharbor/commit/e1632ea882c7de97bfc30dbb1d29d500b558a1fc), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145269904850), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078765), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078838), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078864), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078917), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078857), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078947), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079013), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079037), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079080), [proof 20](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079115), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079157), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079158), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079211), [proof 24](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145271086457), [proof 25](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145271086540), [proof 26](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145284637240)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1874](https://github.com/mcpdev80/baseharbor/pull/1874)  
**Source:** 
<!-- /generated:links -->

## Goal

Keep the public CLI help surface versioned and reviewable: the golden snapshot inventories every executable command and matches actual help invocations, while the English and German help-surface references remain aligned and buildable.

## Scope

- In scope: requalify the existing PR #1874 after a normal merge of current `develop`; preserve its current implementation and run the checks selected for the final exact head. Existing PR paths: `cmd/baha/help_golden_guard_test.go`, `cmd/baha/help_golden_invocation_test.go`, `cmd/baha/testdata/cli-help-golden.txt`, `docs/de/reference/help-surface.md`, `docs/reference/help-surface.md`, `internal/cli/cli.go`, `internal/cli/help_surface_test.go`, and `scripts/pr-gate-coverage.json`.
- Out of scope: workflow files, additional catalog rows, unrelated CLI changes, another PR, or editing other workers' worktrees. If the normal merge conflicts in the shared catalog file, stop and report the conflict.

## Acceptance

- `TestCLIHelpGoldenFileInventoryPinsEveryCommand` verifies that the versioned golden inventory pins every executable command.
- `TestCLIHelpGoldenMatchesEveryExecutableHelpInvocation` verifies the golden output against actual executable help invocations.
- `TestCLIHelpGoldenSurface`, `TestCLIHelpSurfaceCoversEveryDocumentedCommandPath`, `TestCLIHelpSurfaceWalksTheRealCommandTree`, and `TestCLIHelpSurfaceIsStableUnderRepeatedWalks` cover the golden surface, documented command paths, and repeated traversal stability.
- The English and German help-surface references pass the existing documentation audit and strict MkDocs checks.
- On exact PR head `058964307c3d0f58b0c19c74a7075c4178a33e10`, the existing CLI shards, affected `internal/cli` package check, documentation checks, Atomic Docker and Podman data-capabilities gates, and Required PR Selected Checks complete successfully; evidence is recorded below.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☒ contract → the existing `required_test_names` entries in `scripts/pr-gate-coverage.json` bind the exact golden-help and help-surface tests to the established source/gate routes · ☐ new check.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/help_golden_guard_test.go`, `cmd/baha/help_golden_invocation_test.go`, `cmd/baha/testdata/cli-help-golden.txt`, `docs/de/reference/help-surface.md`, `docs/reference/help-surface.md`, `internal/cli/cli.go`, `internal/cli/help_surface_test.go`, `scripts/pr-gate-coverage.json` (existing rows only; no new catalog edits).
- Shared files: coordinate through the owning task.

## Handoff

- 2026-11-27T11:55Z (w396): Product PR https://github.com/mcpdev80/baseharbor/pull/1874 OPEN at exact head `b143395545bd2c5c4bd637ad476a5c4cc78630a4` (branch `lane-0428-306-golden-help-guard`, base develop `ea5218d72e`). Two executed Hosted CI runs on THIS head, both observed to terminal state by this lane: **45993109149** (push event) and **45994654068** (close/reopen pairing event; rerun justified — a base-catalog landing cannot be produced by this lane, `.github`/catalog route is Owner/CI-owner scope). Both abort identically at `PR · Trusted Plan` (jobs 140485661455 / 140490905899): develop's `scripts/pr-gate-coverage.json` lacks rows for the four brand-new guard files and the trusted planner fail-louds on uncataloged candidate sources (`validate-pr-gate-coverage.py::unresolved_source_error` via `pr-gate-plan.py`). Superseded history: 45983604940 (VOID, cancelled), 45983691443/45987934493 (old head 60d4d4906c). Card STATE: BLOCKED-BASE-CATALOG. Evidence: evidence/2026-11-27/0428-306/akte.md.
- 2026-11-27 (earlier w396 line, superseded by the head-corrected citation above): PR #1874 at former head 60d4d4906c, same `PR · Trusted Plan` base-catalog abort; kept as history.

- Current state, branch, PR and evidence links. Newest first.

## Claim reconciliation (2026-11-27)

The live session `w396-0428-306-goldenhelp` (Codeman session `7c12281f-8210-4a2f-b612-11227fc271a3`) is busy and working in `/home/marcel/dev/baseharbor-ecosystem/workers/.models/flash`. Its product worktree is on branch `lane-0428-306-golden-help-guard`, one commit ahead of `lane-origin/develop` at `07999fa201`; the modified paths are `cmd/baha/help_golden_guard_test.go`, `cmd/baha/help_golden_invocation_test.go`, `internal/cli/cli.go`, and `internal/cli/help_surface_test.go`, matching this card's golden help surface and invocation scope. The task/branch match is confirmed.

Historical note from 2026-11-27: Plan PR #220 published the same card claim and was then considered redundant with the active owner assignment. PR #220 later merged on 2026-11-27. Its follow-up evidence and the catalog-wait board update were recorded in Plan PRs #224 and #228; both also later merged. These are historical Plan records, not current product qualification.

Hosted qualification update for active lane w396-0428-306-goldenhelp: product PR #1874 is open at exact head 60d4d4906c686aa867f1c8d5f3d910ddba769999. Exact-head run 45987934493 completed FAILURE (pull_request). PR Trusted Plan failed because cmd/baha/help_golden_guard_test.go, cmd/baha/help_golden_invocation_test.go, cmd/baha/testdata/cli-help-golden.txt, and internal/cli/help_surface_test.go are uncatalogued sources; PR Selected Checks reports REJECT: Go test selection missing or invalid (UNIT_SCOPE blank, UNIT_RESULT skipped). Existing Plan PR #220 stays recorded as redundant; this update does not close it.

2026-12-02 PO-Requalifikation nach Flash 2937: PR #1874 steht offen auf b143395545bd2c5c4bd637ad476a5c4cc78630a4; die Trusted-Plan-Fails vom 2026-11-27 liegen vor dem develop-Landing von candidate-coverage. Der Ghost-Claim w396 wurde entfernt; es gibt keine Live-w396-Session. Flash darf nach Konflikt-/Write-Set-Pruefung genau diesen PR in einem frischen isolierten Worktree durch normalen Merge des aktuellen develop df7b974c0a3c4dc67d7595465f27bc710509acb8 requalifizieren. Keine Aenderung oder Neuerstellung von Katalogzeilen; bei Konflikt an scripts/pr-gate-coverage.json stoppen. Alle vom Kandidaten tatsaechlich selektierten Pflichtchecks auf dem finalen Head bis terminal beobachten.

2026-12-02 Flash hat nach Scope-Publikation eine frische Lane reserviert. Live-API sieht w615-0428-306-306requal1874 als working; Claim ist an diese Karte gebunden. 0428-307 bleibt wegen gemeinsamem scripts/pr-gate-coverage.json sequenziell bereit und darf nicht parallel gestartet werden.

2026-12-02: candidate #1874 at 9b50e3470ae2808a113764bdfe8069fe13987b12; Run 46859457777 terminal FAILURE. PR · Trusted Plan SUCCESS; PR · Candidate-added checks FAILURE (job 143384736054, Execute additive checks on the integration candidate). Lane w615 released; no acceptance. Shared catalog write-set is no longer actively owned by this card.

2026-12-04 local route replay (superseded by Hosted evidence below): candidate 4a9485596c537d08b4b6e7e62eb4cd5b508f1b71 was locally projected against develop aba7d39c42822d1f66ab0711cbe6f446cbb742da as selecting both Atomic data-capabilities gates. This was a local result only and did not correctly predict the exact Hosted split; it is not evidence that Stage2 is resolved. No merge or acceptance is recorded.

Exact [Hosted run 47294965489](https://github.com/mcpdev80/baseharbor/actions/runs/47294965489) is still in progress at the latest observation. The ordinary trusted runtime matrix selected Docker only; Candidate-added checks job [144912264682](https://github.com/mcpdev80/baseharbor/actions/runs/47294965489/job/144912264682) has terminally failed with `selected candidate gates missing executable declarations: atomic/podman/data-capabilities`. This contradicts the local both-runtime replay. The trusted base classifies the existing CLI source as shared. The exact executable Podman route remains pending. No merge or acceptance is recorded.

## Historical qualification — 2026-12-04

The original branch advanced normally to `aef4f417ec36b03d1e4e672477ef9717a2ad7843` with the six existing #1874 catalog rows. In [run 47305609843](https://github.com/mcpdev80/baseharbor/actions/runs/47305609843), the actual tested integration `4e862399e26bf3e45e4881f42aa9d1c0b6954f95` joins Develop `e81f3da0f837efb440092f58750ca08a386765b6` and the exact PR head. Docker and rootless Podman Data Capabilities and [the required aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/47305609843/job/144964490378) passed. This is historical qualification because Develop has advanced.

The earlier `83cee60489770f5e7b6833592a25a45fa8ac0226` qualification on `aba7d39c42822d1f66ab0711cbe6f446cbb742da` also passed in [run 47300577509](https://github.com/mcpdev80/baseharbor/actions/runs/47300577509). It remains historical and does not qualify the current candidate.

## Historical in-progress milestone — 2026-12-04

At that prior observation, PR #1874 was open at exact head `058964307c3d0f58b0c19c74a7075c4178a33e10`, its merge commit had live Develop `357443fc5247e55429b0573f63aa488b64aafbe0` as its first parent, and official pull-request run [47398383139](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139) was still in progress. That interim snapshot was superseded by the completed merge and run recorded below.

## Stage-A review — 2026-12-04

Core PR [#1874](https://github.com/mcpdev80/baseharbor/pull/1874) merged as [`e1632ea882c7de97bfc30dbb1d29d500b558a1fc`](https://github.com/mcpdev80/baseharbor/commit/e1632ea882c7de97bfc30dbb1d29d500b558a1fc). The exact reviewed PR head is `058964307c3d0f58b0c19c74a7075c4178a33e10`; the merge commit parents are live Develop `357443fc5247e55429b0573f63aa488b64aafbe0` followed by that exact PR head, and its tree is `a3159ca053ea7a61f7fa071736290e18a2b2ad67`. Comparing the PR head against its exact Develop parent yields the eight scoped paths already named above, with no additional effective path.

Exact pull-request run [47398383139](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139) completed successfully on the reviewed head. Its focused Go evidence is:

- CLI-0 job 145270078864 succeeded.
- CLI-1 job [145270078917](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078917) passed `TestCLIHelpGoldenFileInventoryPinsEveryCommand`.
- CLI-2 job [145270078857](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078857) passed `TestCLIHelpGoldenMatchesEveryExecutableHelpInvocation`.
- CLI-3 job [145270078947](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078947) passed `TestCLIHelpGoldenSurface` and `TestCLIHelpSurfaceCoversEveryDocumentedCommandPath`.
- Affected Go packages job [145270078838](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270078838) passed for `internal/cli`.

The existing catalog bindings in the exact PR head identify these tests by source: `source.cmd_baha_help_golden_guard_test_go` requires the Inventory, GoldenSurface, and EveryDocumented tests; `source.cmd_baha_help_golden_invocation_test_go` requires the Invocation test; `source.internal_cli_help_surface_test_go` requires `TestCLIHelpSurfaceWalksTheRealCommandTree` and `TestCLIHelpSurfaceIsStableUnderRepeatedWalks` and is marked `runtime_specific`. The run executed all four CLI shards, the affected `internal/cli` package job, and both selected Atomic gates below; no Native runtime gate was selected.

Documentation checks passed: audit job [145270079211](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079211), strict English MkDocs [145270079115](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079115), and strict German MkDocs [145270079037](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079037). CLI build, vet, and gofmt jobs [145270079080](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079080), [145270079013](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079013), and [145270079157](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145270079157) also succeeded.

Both selected Atomic runtime gates actually executed and passed: Docker [145271086540](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145271086540) and Podman [145271086457](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145271086457). The Native runtime matrix was skipped, with no Native gate selected for this PR. Required aggregate [PR Selected Checks job 145284637240](https://github.com/mcpdev80/baseharbor/actions/runs/47398383139/job/145284637240) succeeded.

Plan PRs #220, #224, and #228 are preserved as historical planning/evidence records. Plan PR [#230](https://github.com/mcpdev80/baseharbor-plan/pull/230) is unrelated: its merged description concerns independent review of Demo PR #183, so it is not used as 0428-306 qualification evidence.

Stage A set 0428-306 to Review and bound `merge_heads` to exactly `mcpdev80/baseharbor#1874@058964307c3d0f58b0c19c74a7075c4178a33e10`. The original Help and Documentation scope stays in place. The Goal and Acceptance sections replace the earlier placeholders with criteria drawn from the existing PR tests and verified runs. Stage A recorded verified facts only; it did not close or accept the card. The local Stage-B candidate below is prepared for publication only after Stage A is public and independently reviewed.

## Stage-B disposition — 2026-12-04

`python3 scripts/witness.py write mcpdev80/baseharbor 1874 --head 058964307c3d0f58b0c19c74a7075c4178a33e10` queried the live GitHub API and confirmed PR #1874 as merged at exact reviewed head `058964307c3d0f58b0c19c74a7075c4178a33e10`. The merge witness records merge commit `e1632ea882c7de97bfc30dbb1d29d500b558a1fc`, base ref `develop`, and merge time `2026-12-04T18:54:51Z` in `migration/witness/records.json`.

0428-306 is accepted and closed for the existing golden-help and Help/Documentation scope. The four named help tests, existing `required_test_names` bindings, affected `internal/cli` package, documentation audit and EN/DE builds, both selected Atomic data-capabilities gates, and Required PR Selected Checks are the exact-head evidence recorded in Stage A. No Native runtime gate was selected. No product, CI, or card scope is added by Stage B.
