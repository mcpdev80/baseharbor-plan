---
id: t-20261215-bughunt-0428-env-show-always-json
card_number: "0429-035"
card_short_title: "env show ignores output"
type: bug
areas: [cli]
release: v0.4.29
version: ""
parent: ""
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: planned
kanban_summary: "baha env show NAME always emits raw JSON regardless of output format: identical output with no flag, --plain, and -o json, while…"
kanban_title: 0429-035 · env show ignores output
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

- [ ] t-20261215-bughunt-0428-env-show-always-json · Bug Hunt v0.4.28: env show ignores output format, always emits raw JSON #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/cli #kind/bug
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

`baha env show NAME` always emits raw JSON regardless of output format: identical output with no flag, `--plain`, and `-o json`, while every other inspected command (target list/show, system version) separates human output from `-o json` per the global OutputOptions convention and the release-note promise "Use those same paths with -o json for structured output".

## Scope

- In scope: env show (and audit of sibling env commands new/edit/destroy output paths) formatting through `cli.WithOutputOptions`/global format handling instead of unconditional JSON writes.
- Out of scope: the environment identity contract itself (contract_version JSON stays the -o json payload).
- Handoff: dossier `~/dev/Tests/Baha-Bug-06-env-show-always-json.md` (baha 0.4.28-dev+9b3aa25; VM 192.168.6.166, Target local; three identical outputs demonstrated).

## Acceptance

- `env show NAME` without format flags prints human-readable output; with `-o json` it prints the contract JSON.
- `--plain`/`--quiet` behave like on other commands.
- Regression test: format matrix (default/plain/json) for env show asserts distinct human vs JSON outputs.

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
