---
id: t-20261215-bughunt-0428-inspect-yaml-error-raw
card_number: "0429-034"
card_short_title: "malformed compose YAML yields"
type: bug
areas: [cli, compose]
release: v0.4.29
version: ""
parent: ""
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: planned
kanban_summary: "A malformed Compose YAML makes app setup inspect emit a raw Go parser error (\"Error: normalize workload source compose…"
kanban_title: 0429-034 · malformed compose YAML yields
priority: low
depends_on: [t-20261017-release-0-4-29-updates]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261215-bughunt-0428-inspect-yaml-error-raw · Bug Hunt v0.4.28: malformed compose YAML yields raw parser error with wrong line number #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** low  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** low  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

A malformed Compose YAML makes `app setup inspect` emit a raw Go parser error ("Error: normalize workload source compose docker-compose.yml: decode Compose YAML: yaml: line 1: did not find expected key", exit 2) with no Error/Affected/Resolution envelope and a line number that does not point at the defect (reported line 1, actual defect line 4) — inconsistent with the otherwise exemplary error surfaces (e.g. the include: rejection with flatten instructions).

## Scope

- In scope: error translation of Compose YAML decode failures in `internal/repositoryinspect` into the machine.Error envelope with the true defect position (or an honest "position unavailable") and an actionable Next hint (e.g. validate with `docker compose config`).
- Out of scope: YAML parser changes, compose semantics.
- Handoff: dossier `~/dev/Tests/Baha-Bug-05-inspect-yaml-error-envelope.md` (baha 0.4.28-dev+9b3aa25; synthetic shapeC on VM 192.168.6.166; 4-line file, error claims line 1).

## Acceptance

- Malformed YAML in any repository Compose yields the standard envelope (Error/Affected/Resolution/What to do) naming the file and the real defect position or explicitly stating the position is unavailable.
- The misleading "line 1"-style report for defects on other lines is gone.
- Regression test: malformed fixture compose → envelope error with file path and validated position.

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
- Public status history and evidence must identify exact source SHA, test → CI gate → trigger → actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and scope

- Product prerequisites:
- Scope boundaries:

## Public status history and evidence

- Public status transitions, linked PRs and verification evidence. Keep internal assignments and handoffs in Symphony.
