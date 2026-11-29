---
id: t-20261125-hunt33-jq-gh-guards
card_number: "0428-300"
card_short_title: "hunt33-jq-gh-guards"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: "Make scripts/ci-workflow-policy.sh fail early with a clear prerequisite message when jq is unavailable, rather than exposing an…"
kanban_title: 0428-300 · hunt33-jq-gh-guards
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261125-hunt33-jq-gh-guards · 0428 hunt H-V33: hunt33-jq-gh-guards #task #release/v0-4-28 #status/planned #view/ready #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **Ready to assign** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Make `scripts/ci-workflow-policy.sh` fail early with a clear prerequisite message when `jq` is unavailable, rather than exposing an opaque command-not-found failure.

## Scope

- In scope: `scripts/ci-workflow-policy.sh` and its regression coverage in `scripts/test_pr_gate_plan.py`.
- Out of scope: all `.github/**` inline `gh api`/`jq` call sites and unrelated scripts; those remain Owner-scope findings unless separately authorized.
- Do not add a generic prerequisite framework or alter policy decisions, catalog validation, or gate selection.

## Acceptance

- The policy helper checks for `jq` before the first use and exits nonzero with a concise message naming the missing prerequisite and a corrective action.
- Add a regression that executes the helper with `jq` absent and verifies the failure is explicit; existing positive and negative policy-validation cases continue to pass.
- Use the existing `pr-planner-tests` Hosted validation and `PR Selected Checks` for the exact candidate; no new CI workflow or `.github/**` change.

**Test binding:** normal existing Python validation. Record the exact test name, `pr-planner-tests` trigger and exact-head Hosted run in the handoff.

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

Hunt H-V33-07 identifies inline CI uses of `gh api` and `jq` that rely on runner-image contents. The only bounded product-owned shell-helper slice selected here is the `jq` dependency in `scripts/ci-workflow-policy.sh`; workflow-inline uses remain outside this card. Source census: `evidence/r28-welle6-2026-11-26/bughunt-hv33-runner-census/akte.md`, verified against develop `5d7386ffed4531afe264a4195271cd19f9c5cb73`.
