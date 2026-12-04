---
id: t-20261125-hunt39-volume-recovery-manifest
card_number: 0428-312
card_short_title: assert recovery-manifest
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "One or two sentences: the observable outcome."
kanban_title: 0428-312 · assert recovery-manifest
priority: ""
depends_on: [t-20261201-trusted-candidate-source-coverage]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1860"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1860@4259498e3c7bc0860ea9dc9eec5aa9b0408e4242"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/47299965950", "https://github.com/mcpdev80/baseharbor/actions/runs/47313664609", "https://github.com/mcpdev80/baseharbor/actions/runs/47315154904", "https://github.com/mcpdev80/baseharbor/actions/runs/47333116488", "https://github.com/mcpdev80/baseharbor/commit/da15c117ff39107e42cfaa08777f85fc95e15670"]
---

- [x] t-20261125-hunt39-volume-recovery-manifest · 0428 hunt H-V39: assert recovery-manifest coverage for workload volumes #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1860](https://github.com/mcpdev80/baseharbor/pull/1860)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/47299965950), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47313664609), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47315154904), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47333116488), [proof 5](https://github.com/mcpdev80/baseharbor/commit/da15c117ff39107e42cfaa08777f85fc95e15670)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261201-trusted-candidate-source-coverage](t-20261201-trusted-candidate-source-coverage.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1860](https://github.com/mcpdev80/baseharbor/pull/1860)  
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

Cast from hunt H-V39 (akte origin/main ac6b10bfa, evidence/r28-welle6-2026-11-2[67]/bughunt-hv39* - exact path in commit): F4 - workload-volume recovery-manifest assertion missing; add test asserting every workload volume appears in the recovery manifest (fail-closed on omission).

## Handoff to Codeman (2026-11-29)

PR #1860 is open at 057ce8c55416 and behind develop; Trusted Plan/Selected Checks failed. Recheck the protected w372 worktree before any takeover.


## Luna-Disposition — 2026-12-01

The PR implementation and three tests are present, but Hosted run `45934371723` cannot select them because the trusted-base catalog lacks their mapping. 0428-388 owns the necessary same-PR additive Trusted Plan correction. Requalify #1860 after 0428-388 is accepted and merged; no separate catalog-only baseline PR.

## Preserved dependency record

Requalification of PR #1860 depends on 0428-388: same-PR source coverage must be safely admitted by Trusted Plan before #1860 can pass.

## Hosted qualification history — 2026-12-04

The [historical run 47299965950](https://github.com/mcpdev80/baseharbor/actions/runs/47299965950) passed real Docker and Podman Data Capabilities and failed in the planner fixture when the integration checkout already contained the recovery source and its catalog entry. Fixture-only [#1955](https://github.com/mcpdev80/baseharbor/pull/1955) then merged at `5fbb67f2c518c2b708aacc32416c1c57dd8bf2f1`. PR [#1860](https://github.com/mcpdev80/baseharbor/pull/1860) carried the same three product paths at `e77b797634516f1237ce1e5b6657f011cf4357b3` in [run 47313664609](https://github.com/mcpdev80/baseharbor/actions/runs/47313664609) on that Develop base.

The [next planner result](https://github.com/mcpdev80/baseharbor/actions/runs/47313664609/job/144975225665) showed that the no-row control still read the enclosing candidate checkout's catalog as trusted input. Head `c29f633c830e48a322228466e7bb0eb2576d7cfa` froze the normalized trusted catalog outside the fixture candidate. It preserved the original product tests and all required assertions, including the no-row control.

The [historical run 47315154904](https://github.com/mcpdev80/baseharbor/actions/runs/47315154904) passed the corrected hosted planner fixture, genuine Docker and Podman Data Capabilities and the required PR check on `c29f633c830e48a322228466e7bb0eb2576d7cfa` against the earlier Develop base `5fbb67f2c518c2b708aacc32416c1c57dd8bf2f1`. The planner prerequisite 0428-388 is accepted.

The same effective product and fixture diff passed [run 47333116488](https://github.com/mcpdev80/baseharbor/actions/runs/47333116488) at `4259498e3c7bc0860ea9dc9eec5aa9b0408e4242` on Develop `6d62f9fe25c3a9448cb0f55b2e527b8dadb630b4`. The [planner fixture](https://github.com/mcpdev80/baseharbor/actions/runs/47333116488/job/145041699420), [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/47333116488/job/145042679685), [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/47333116488/job/145042679739) and [required aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/47333116488/job/145055972957) passed. Independent review confirmed the owned workload volumes and the external-volume boundary. #1860 merged to Develop at `da15c117ff39107e42cfaa08777f85fc95e15670` with the exact tested tree.

## Accepted recovery-manifest coverage — 2026-12-04

`TestApplicationBackupCapturesEveryOwnedWorkloadVolume`, `TestWorkloadVolumesAssertedInRecoveryManifest` and `TestRecoveryManifestDiscoveryDoesNotInventWorkloadVolumeStateClass` cover the owned workload volumes, missing entries and the state-class boundary. The affected Go packages and the isolated planner fixture passed on the reviewed head. The [published review validation](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47338028235) and live #1860 merge witness bind the accepted coverage to the exact product integration.
