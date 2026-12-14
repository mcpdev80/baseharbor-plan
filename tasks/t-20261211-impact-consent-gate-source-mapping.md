---
id: t-20261211-impact-consent-gate-source-mapping
type: maintenance
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Close the confirmed env-destroy coverage gap so changes to cmd/baha/applicationproviderauthorization.go and…
kanban_title: 0428-430 · impact-consent env-destroy
priority: high
depends_on: [t-20261214-native-minima-candidate-replay]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2003]
merge_heads: ["mcpdev80/baseharbor#2003@ea620f3b2d3213a9cf52883a8c41c9c313e82408"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1627", "https://github.com/mcpdev80/baseharbor/actions/runs/44961334018"]
card_number: 0428-430
card_short_title: impact-consent env-destroy
---

- [x] t-20261211-impact-consent-gate-source-mapping · 0428-430 · CI: impact-consent env-destroy source-to-gate mapping #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2003](https://github.com/mcpdev80/baseharbor/pull/2003)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1627), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/44961334018)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-native-minima-candidate-replay](t-20261214-native-minima-candidate-replay.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2003](https://github.com/mcpdev80/baseharbor/pull/2003)  
**Source:** 
<!-- /generated:links -->

## Goal

Close the confirmed env-destroy coverage gap so changes to `cmd/baha/application_provider_authorization.go` and `internal/application/provider_preferences.go` select the existing Docker and rootless Podman coreless-lifecycle gates, and so the follow-up candidate proves those gates really execute on its exact head SHA. This card is the follow-up disposition of [0428-226](t-20261122-impact-consent-after-preview-contract.md): PR #1627 merged with the consent fix, keeper #2 was resolved in #1627 as a test-expectation fix, and production stays runtime-retired; no production status change.

## Scope

- The complete write set for one follow-up product PR is:
  - `cmd/baha/application_provider_authorization.go` and `internal/application/provider_preferences.go` must both be real changed production paths in the qualifying diff. Keep the edits behavior-preserving and limited to the consent and provider-preference code covered by the new mappings. Synthetic paths and edits made solely to touch a file do not qualify.
  - `scripts/pr-gate-coverage.json` may add one source component per path with exactly the existing surfaces `source.gate.integration.docker.coreless.lifecycle` and `source.gate.integration.podman.coreless.lifecycle`. Bind both components to the existing focused `native/docker/environment-destroy` and `native/podman/environment-destroy` checks through their `source_components` lists. Preserve all existing mappings and gate definitions.
  - `scripts/pr-gate-plan.py` may add the exact-path selection rules that route those two production sources to the existing Docker and rootless Podman coreless-lifecycle gates. Keep source-status handling fail-closed for deletions and renames.
  - `scripts/pr-native-source-minima.json` may add the two exact path entries with those same surfaces. The existing independent exact PR/base/head approval, regular exact-release review and shared-owner review apply to those additions.
  - `scripts/test_pr_gate_coverage.py` and `scripts/test_pr_gate_plan.py` are the permitted files for focused Planner regressions through the existing validation route.
- The named script files are the only shared script paths in scope. Consent and destroy authorization behavior, the existing `TestEnvironmentDestroyNativeLifecycle` test and fixtures, gate jobs and semantics, workflow definitions, and the CI framework are outside the write set. Preserve merged PR #1627, 0428-226 acceptance evidence and production's runtime-retired status.

## Acceptance

- The candidate diff contains both qualifying production changes, their exact-path selection rules in `scripts/pr-gate-plan.py`, their narrowly scoped catalog and native-minimum registrations, and focused Planner regressions within the write set above.
- Prove that a modification to each qualifying source file independently resolves both existing coreless-lifecycle surfaces through `scripts/pr-gate-plan.py` and selects both focused environment-destroy checks through the existing catalog binding. Prove that a catalog-only diff or an unrelated change does not newly select the pair, and that deleting or renaming either qualifying source remains unresolved.
- The exact PR head SHA is recorded for every claimed run, with the actual run URL and outcome. The follow-up product PR's exact new head runs must really execute the Docker and rootless Podman coreless-lifecycle gates; for these gates `TestEnvironmentDestroyNativeLifecycle` must actually execute (not skip) and pass on that exact head, independently for both runtimes. Missing, skipped, failed, or head-mismatched execution blocks acceptance.
- Existing 0428-226 acceptance artifacts (PR #1627 merge `acc343239681feb235a33cf00c8ea754c537291f`, its evidence, and the keeper #2 test-expectation resolution) remain preserved and untouched.

## Required checks

- **Test binding (normal, auto-discovered):** the existing `pr-planner-tests` selected check runs the focused coverage and Planner regressions in the permitted test files. These regressions exercise the exact-path rules in `scripts/pr-gate-plan.py`, including independent positive selection for both production sources and the negative cases above. Record the exact regression IDs and prove that the changed Planner and regression paths select the check and that it executes those tests.
- Run `scripts/ci-fast-check.sh` before publishing the candidate.
- On the exact reviewed product candidate, run the applicable selected checks, including `PR Selected Checks`. Record the PR head SHA, any CI integration SHA, and test → check/gate → changed-path trigger → run URL and execution outcome. The two qualifying source paths must select the existing environment-destroy checks.
- Require independent live evidence for `TestEnvironmentDestroyNativeLifecycle` in both the Docker and rootless Podman jobs on that same exact product head.

## Dependencies and scope

- Product implementation and product CI may start only after the corrected card is merged to Plan `main` and actively redistributed to a product worker under a separate dispatch. The Plan change and Plan PR authorize only publication of the corrected scope.
- Use the existing trusted Planner and exact PR/base/head approval path for the two native-minimum additions. Review and approval of the product candidate remain separate from publishing this card.

## Public status history and evidence

- 2026-12-11: Created as the follow-up disposition of 0428-226 after PR #1627 merged and keeper #2 was resolved in #1627 as a test-expectation fix. The remaining confirmed coverage gap is the missing source-to-gate mapping for `cmd/baha/application_provider_authorization.go` and `internal/application/provider_preferences.go` against the existing Docker and rootless Podman coreless-lifecycle gates.
- 2026-12-11: Technical review approved both production paths as qualifying changes for the source mappings, together with the focused Planner regressions. Acceptance continues to require passing live Docker and rootless Podman executions on the same product candidate head.
- 2026-12-14: [Core #2003](https://github.com/mcpdev80/baseharbor/pull/2003) is the existing product PR. A [candidate for review](https://github.com/mcpdev80/baseharbor/commit/3dc201507e57e7200a4267fb3c5d4965b9a1c91b) was prepared against the earlier develop base `d8454d9b7a07587effda9adabc5ae57b90f40960`. Its focused Planner tests passed locally. The product PR continues to await reconciliation with current develop and the required approval for that exact base and head. No Docker or Podman acceptance is claimed for the review candidate.

## Verified integration

[Core #2003](https://github.com/mcpdev80/baseharbor/pull/2003) merged into Develop as [`1b05df0af70efbdb9cd9faa05e220e2ce632dc8b`](https://github.com/mcpdev80/baseharbor/commit/1b05df0af70efbdb9cd9faa05e220e2ce632dc8b). Its tree matches the tested integration `3ab8c0a26556270a0028e2e3d6cad078edc59389` for head `ea620f3b2d3213a9cf52883a8c41c9c313e82408` against base `13ca2400227d3b686c0bb84951750b7c10f1658e`.

The [selected Planner tests](https://github.com/mcpdev80/baseharbor/actions/runs/49291877387/job/151661346453) passed on that integration. The coverage and Planner regressions verified both affected source paths, refusal for missing approval and for rename or deletion, and selection behavior for unrelated and catalog-only changes. Both native environment-destroy jobs actually ran and passed `TestEnvironmentDestroyNativeLifecycle` on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49291877387/job/151661520503) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49291877387/job/151661520600). Both full native Core-less lifecycle jobs passed on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49291877387/job/151661520490) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49291877387/job/151661520548). The [second attempt](https://github.com/mcpdev80/baseharbor/actions/runs/49291877387/attempts/2) reran the failed Docker identity/backend job after runner setup failed. The repeated job passed all three tests, and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49291877387/job/151684067890) passed.
