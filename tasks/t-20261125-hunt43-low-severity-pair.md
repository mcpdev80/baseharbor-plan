---
id: t-20261125-hunt43-low-severity-pair
card_number: "0428-318"
card_short_title: "hunt43-low-severity-pair"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: "Luna (handoff; no active worker)"
kanban_status: wait
kanban_lane: wait
kanban_summary: "One or two sentences: the observable outcome."
kanban_title: 0428-318 · hunt43-low-severity-pair
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1862"]
sources: []
blocker: ""
wait_reason: "Catalog baseline and PR #1862 need qualification."
resolution: ""
evidence: []
---

- [ ] t-20261125-hunt43-low-severity-pair · 0428 hunt H-V43: hunt43-low-severity-pair #task #release/v0-4-28 #status/wait #view/wait #kind/task
    <!-- generated:card -->
    **Owner:** Luna (handoff; no active worker)  
    **PR:** [baseharbor#1862](https://github.com/mcpdev80/baseharbor/pull/1862)  
    **Waiting:** Catalog baseline and PR \#1862 need qualification.  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (handoff; no active worker)  
**Priority:** not set  
**PRs:** [baseharbor#1862](https://github.com/mcpdev80/baseharbor/pull/1862)  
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

## Handoff to Codeman (2026-11-29)

PR #1862 is open at 5c20c2e322c5 and behind develop; Trusted Plan/Selected Checks failed. Recheck current head and catalog dependencies.

## Historical finding evidence — 2026-11-30

The original w335 report from Plan #138 is preserved at [the historical evidence](../evidence/2026-11-26/w335-0428-318-lowpair/hunt43-low-severity-pair.md). Its newline-guard claim needs verification against the cited source before reuse. This does not accept product #1862 or alter the existing wait state.

## Superseded Plan PR disposition — 2026-11-30

Plan PR [#138](https://github.com/mcpdev80/baseharbor-plan/pull/138) was closed after its w335 report and distinct legacy task proposals were preserved on main. Its head `d2cbe0a32044ec82942db6216cd320fbd278fb6b` and branch history remain available. Product #1862 remains open and unaccepted.
