---
id: t-20261211-impact-consent-gate-source-mapping
type: maintenance
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: Close the confirmed env-destroy coverage gap so changes to cmd/baha/applicationproviderauthorization.go and…
kanban_title: 0428-430 · impact-consent env-destroy
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1627", "https://github.com/mcpdev80/baseharbor/actions/runs/44961334018"]
card_number: 0428-430
card_short_title: impact-consent env-destroy
---

- [ ] t-20261211-impact-consent-gate-source-mapping · 0428-226 · CI: impact-consent env-destroy source-to-gate mapping #task #release/v0-4-28 #status/planned #view/ready #area/ci #kind/maintenance
    <!-- generated:card -->
    **Priority:** high  
    **Prerequisites accepted**  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1627), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/44961334018)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Close the confirmed env-destroy coverage gap so changes to `cmd/baha/application_provider_authorization.go` and `internal/application/provider_preferences.go` select the existing Docker and rootless Podman coreless-lifecycle gates, and so the follow-up candidate proves those gates really execute on its exact head SHA. This card is the follow-up disposition of [0428-226](t-20261122-impact-consent-after-preview-contract.md): PR #1627 merged with the consent fix, keeper #2 was resolved in #1627 as a test-expectation fix, and production stays runtime-retired; no production status change.

## Scope

- In scope, and the complete write set:
  - `scripts/pr-gate-coverage.json`: add source components for `cmd/baha/application_provider_authorization.go` and `internal/application/provider_preferences.go`, each with exactly the existing surfaces `source.gate.integration.docker.coreless.lifecycle` and `source.gate.integration.podman.coreless.lifecycle`. Existing entries stay untouched; nothing is removed, replaced, or weakened.
  - Focused regression coverage for the new source rows through the existing CI validation route (`scripts/test_pr_gate_coverage.py`, `scripts/test_pr_gate_plan.py` or their equivalents), no new CI framework.
  - One follow-up product PR supplements the existing routing structure with the same source-to-gate assignments, proves positive and negative planner selection, and executes its exact new PR-head runs on Docker and rootless Podman (see Required checks).
- Out of scope: any change to the consent contract, the destroy authorization behavior, gate semantics or workflow definitions; new gate jobs; `.github/workflows/**`; the closed PR #1627; re-opening any accepted acceptance of 0428-226; production status changes (runtime stays retired).
- `scripts/**` remains a shared owner-scope path: the regular exact-release review and shared-ownership review apply to modification and publication of native source minima (`scripts/pr-native-source-minima.json`) if required, but they do not block this plan card's acceptance or the start of the single product worker after the card is active.

## Acceptance

- The candidate diff contains exactly the catalog/coverage registration and its focused regression coverage and no other paths.
- A change to either gap file resolves both existing coreless-lifecycle gate surfaces through the existing planner; an unrelated change does not newly select them (prove positive selection and negative non-selection).
- The exact PR head SHA is recorded for every claimed run, with the actual run URL and outcome. The follow-up product PR's exact new head runs must really execute the Docker and rootless Podman coreless-lifecycle gates; for these gates `TestEnvironmentDestroyNativeLifecycle` must actually execute (not skip) and pass on that exact head, independently for both runtimes. Missing, skipped, failed, or head-mismatched execution blocks acceptance.
- Existing 0428-226 acceptance artifacts (PR #1627 merge `acc343239681feb235a33cf00c8ea754c537291f`, its evidence, and the keeper #2 test-expectation resolution) remain preserved and untouched.

## Required checks

- **Test binding (normal, auto-discovered):** the existing CI validation route owns the catalog regressions; changed `scripts/pr-*` inputs select the existing `scripts/test_pr_*.py` coverage/planner tests. No new test or check definition.
- Run `scripts/ci-fast-check.sh` before publishing the candidate.
- On the exact reviewed candidate head run the applicable selected checks, including `PR Selected Checks`; record SHA -> check -> run URL -> outcome. The native coreless-lifecycle evidence is part of the product candidate's head run, not claimed from the catalog-only tree.
- Docker and rootless Podman each require independent live evidence at the same exact head; unit fakes do not replace native runtime evidence.

## Dependencies and scope

- Precondition for dispatch: this plan card merged and active; then one product worker opens one new product PR. Ready/plan-merge comes before the product worker starts.
- Trust boundary: the candidate cannot make its own source mapping trusted beyond the regular exact-release review; shared `scripts/**` ownership applies to modification and publication as usual.
- First step: inspect the existing source rows in `scripts/pr-gate-coverage.json` for the env-destroy family (`source.cmd.baha.env.destroy*`) and mirror their shape for the two gap files, then add the regression cases in the existing validation tests.

## Public status history and evidence

- 2026-12-11: Created as the follow-up disposition of 0428-226 after PR #1627 merged and keeper #2 was resolved in #1627 as a test-expectation fix. The remaining confirmed coverage gap is the missing source-to-gate mapping for `cmd/baha/application_provider_authorization.go` and `internal/application/provider_preferences.go` against the existing Docker and rootless Podman coreless-lifecycle gates.
