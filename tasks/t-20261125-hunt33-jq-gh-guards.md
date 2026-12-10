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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Make scripts/ci-workflow-policy.sh fail early with a clear prerequisite message when jq is unavailable, rather than exposing an…"
kanban_title: 0428-300 · hunt33-jq-gh-guards
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1909]
merge_heads: ["mcpdev80/baseharbor#1909@47d4f259fed56d6c9411b5bd35c0848e5c16ce33"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46329517361", "https://github.com/mcpdev80/baseharbor/actions/runs/46330936924", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/handoff-2026-11-29/0428-300-run-46330936924-terminal.md", "https://github.com/mcpdev80/baseharbor/pull/1909", "https://github.com/mcpdev80/baseharbor/commit/3ff8a3e2236dc4c7d7ec1191b979e71e20cb0a6a", "https://github.com/mcpdev80/baseharbor/actions/runs/47286710265", "https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144169", "https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144182", "https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144266", "https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144348", "https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144886344462", "https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144893159345", "https://github.com/mcpdev80/baseharbor/actions/runs/47303759201", "https://github.com/mcpdev80/baseharbor/actions/runs/47560528166", "https://github.com/mcpdev80/baseharbor/commit/47d4f259fed56d6c9411b5bd35c0848e5c16ce33", "https://github.com/mcpdev80/baseharbor/commit/a8761188a4ce557be8ec9c8794c9cd91aab6415d", "https://github.com/mcpdev80/baseharbor/commit/0f563289bac0e82da5587e964547b09927ca13cb"]
---

- [x] t-20261125-hunt33-jq-gh-guards · 0428 hunt H-V33: hunt33-jq-gh-guards #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1909](https://github.com/mcpdev80/baseharbor/pull/1909)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46329517361), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46330936924), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/handoff-2026-11-29/0428-300-run-46330936924-terminal.md), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1909), [proof 5](https://github.com/mcpdev80/baseharbor/commit/3ff8a3e2236dc4c7d7ec1191b979e71e20cb0a6a), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144169), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144182), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144266), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144885144348), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144886344462), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265/job/144893159345), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47303759201), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47560528166), [proof 15](https://github.com/mcpdev80/baseharbor/commit/47d4f259fed56d6c9411b5bd35c0848e5c16ce33), [proof 16](https://github.com/mcpdev80/baseharbor/commit/a8761188a4ce557be8ec9c8794c9cd91aab6415d), [proof 17](https://github.com/mcpdev80/baseharbor/commit/0f563289bac0e82da5587e964547b09927ca13cb)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1909](https://github.com/mcpdev80/baseharbor/pull/1909)  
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

## Lane pause receipt — 2026-11-30

Coordinator reported CLAIM_READY 514 had been prepared in the Coordinator Plan checkout instead of the BaseHarbor product repository; there is no BaseHarbor worktree or branch for the lane and no product changes. The session is currently idle. The Coordinator Plan checkout currently verifies clean on `luna/20261130-claims-324-308` at `24b277c8024a6f40b7e63497ac426ef167bb2bd7`, equal to origin/main. The previously reported untracked `evidence/r28-welle9-2026-11-29/0428-349/` path is absent now; Coordinator did not clean or delete it. Coordinator must explain that discrepancy and preserve any external copy. Create a fresh isolated BaseHarbor product worktree from current origin/develop, then send a new session/mission/base-specific CLAIM_READY. No product changes until Coordinator republishes the active claim and Coordinator sends GO.

2026-11-30: fresh live CLAIM_READY verified in isolated product worktree lane-0428-300-jqghguards, clean porcelain, HEAD equals origin/develop 5d7386ff, worktree config.worktree identity is Lane, no remote branch. Prior Plan-checkout claim invalidated; Coordinator may send GO now.

PO disposition 2026-11-30: review records the existing exact-head candidate and terminal evidence only. Required selected_gate docker/lifecycle run 46329517361 failed; follow-up workflow_dispatch 46330936924 also failed validate and is not a replacement. No acceptance or merge. Obtain a fresh correction claim and changed exact-head Hosted qualification after triaging the test failures.

2026-11-30 PO disposition (Handoffs 660/661): keep PR #1909 open, unaccepted and unmerged. Runs 46329517361 (job 141555896182) and 46330936924 fail in CI infrastructure, not the card diff. The configured demo ref is a branch name, so comparing git rev-parse HEAD to DEMO_REF cannot succeed. Workflow and runner provisioning are Owner scope; no worker product correction is authorized. Trigger: Owner resolves DEMO_REF to an immutable SHA and confirms runner setup; then resume exact-head required Hosted checks and independent review.

## Exact qualification on develop — 2026-12-04

Core PR [#1909](https://github.com/mcpdev80/baseharbor/pull/1909) targets `develop`. The existing immutable Demo pin and prebuilt candidate worked through the normal PR route. The previous [run 47286710265](https://github.com/mcpdev80/baseharbor/actions/runs/47286710265) passed actual Docker data-capabilities and failed the new jq-present fixture because it inherited a pull-request event in a temporary directory without a Git repository.

The fixture now uses an explicit workflow-dispatch event for its isolated helper call. The positive and missing-jq probes passed under a simulated PR environment. The updated original branch is `048a1c52a9856859ddcf8c8df6de897e03769ddb`, based on `07fb6c7ff2662c46b3df25b053eff75452f13bca`. [Run 47290492174](https://github.com/mcpdev80/baseharbor/actions/runs/47290492174) is pending. The change remains confined to the shell helper and its test.

## Live status — 2026-12-04

PR [#1909](https://github.com/mcpdev80/baseharbor/pull/1909) remains open at `100965f8dd6fb55520e6d6cc644d78cff67a0cf3`. Its [required check](https://github.com/mcpdev80/baseharbor/actions/runs/47303759201/job/144952615390) and actual [Docker Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/47303759201/job/144942362175) passed on Develop `e81f3da0f837efb440092f58750ca08a386765b6`. Develop has advanced, so this is historical qualification. The existing Owner hold remains recorded.
