---
id: t-20261125-hunt37-cross-perm-dup
card_number: "0428-308"
card_short_title: "reject cross-permission"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Reject a workload manifest that assigns the same service to more than one runtime permission, so a service has one unambiguous…"
kanban_title: 0428-308 · reject cross-permission
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1904]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46317245423", "https://github.com/mcpdev80/baseharbor/actions/runs/46756186297", "https://github.com/mcpdev80/baseharbor/actions/runs/46751458546", "https://github.com/mcpdev80/baseharbor/actions/runs/46763656231", "https://github.com/mcpdev80/baseharbor/pull/1943", "https://github.com/mcpdev80/baseharbor/actions/runs/47243749928", "https://github.com/mcpdev80/baseharbor/actions/runs/47245270265", "https://github.com/mcpdev80/baseharbor/pull/1904", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780023298", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780106509", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663126", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663132", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663181", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663202", "https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144790355473"]
head_sha: 1bb06822180c9a22876acea9cfaf3fcab00f84cf
merge_heads: [mcpdev80/baseharbor#1904@1bb06822180c9a22876acea9cfaf3fcab00f84cf]
progress_source: symphony
---

- [x] t-20261125-hunt37-cross-perm-dup · 0428 hunt H-V37: reject cross-permission service duplication #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **PR:** [baseharbor#1904](https://github.com/mcpdev80/baseharbor/pull/1904)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46317245423), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46756186297), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46751458546), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46763656231), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1943), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47243749928), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47245270265), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1904), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780023298), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780106509), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663126), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663132), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663181), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144780663202), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070/job/144790355473)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261201-trusted-candidate-source-coverage](t-20261201-trusted-candidate-source-coverage.md)  
**Priority:** not set  
**PRs:** [baseharbor#1904](https://github.com/mcpdev80/baseharbor/pull/1904)  
**Source:** 
<!-- /generated:links -->

## Goal

Reject a workload manifest that assigns the same service to more than one runtime permission, so a service has one unambiguous authorized capability. Preserve valid manifests with unique services and the existing per-permission validation behavior.

## Scope

- In scope: `internal/application/manifest_validation.go` cross-permission uniqueness validation and focused regressions in `internal/application/runtime_identity_workload_test.go`.
- Out of scope: runtime-token issuance, broker behavior, consent or authorization semantics, CLI/API surfaces, `.github/**`, and unrelated permission validation refactors.
- Write set is limited to those two files unless an existing package test inventory or trusted gate mapping requires a narrowly documented same-PR update outside `.github/**`.

## Acceptance

- `validateRuntimePermissions` rejects a service name that appears in two different runtime permissions, even when each permission uses a different capability; the error identifies the duplicate service without exposing secrets.
- Duplicate names within one permission remain rejected, and distinct services in distinct permissions remain valid.
- Extend `TestRuntimeIdentityWorkloadOverrideUsesServiceScopedTokenForExplicitPermission` with a manifest containing the same service under two permissions and assert parse-time rejection; retain or add a positive case proving distinct service grants remain valid.
- No runtime identity, token, consent, or operator authorization behavior changes beyond rejecting the ambiguous duplicate manifest.

## Required checks

- Bind coverage to the existing `internal/application` Go unit-test package and identify the exact test IDs exercised by Hosted CI; no local test execution.
- Confirm the exact changed paths select the existing trusted package gate and `PR Selected Checks`, and record source SHA, run ID, gate result, and evidence link.
- If the trusted mapping does not classify either source file, add the minimal needed non-workflow mapping in the same product PR; do not alter `.github/**` or remove any applicable check.

## Dependencies and file ownership

- Dependencies: none. This Write set is disjoint from 0428-322/323 CLI work and 0428-307 runtime identity fallback.
- Owned files: `internal/application/manifest_validation.go`, `internal/application/runtime_identity_workload_test.go`.

## Handoff

- Source finding: `evidence/r28-welle6-2026-11-26/bughunt-hv37-compose-identity/w168-0428-224-hunt-v37.md`, H-V37-A. It identifies `validateRuntimePermissions` at `internal/application/manifest_validation.go:189-240`, the missing cross-permission uniqueness guard, and the regression anchor `TestRuntimeIdentityWorkloadOverrideUsesServiceScopedTokenForExplicitPermission`.
- Dispatch only after this card is published and the worker claim is verified; use a fresh isolated worktree and normal push transport.

## Task

Cast from hunt H-V37: H-V37-A (LOW) - duplicate service entries across permissions are not rejected; add validation + test.

## Claim transfer — 2026-11-30

Flash verified CLAIM_READY for w425-0428-308-zshscope (session 61a2363c), live and working; mission matches 0428-308 and base is current origin/develop `5d7386ffed`. GO follows this published claim. Scope is the focused zsh-wrapper diagnosis for the existing hosted-check blocker; no `.github/**` changes.

## Handoff — 2026-11-30

PR #1904 is OPEN at exact head f953f2b733104e40714ce868db0c01ea8517f299. Hosted run 46317245423 completed FAILURE on that head; the affected Go package regression ran, but the affected-package and PR Selected Checks gates failed. Flash diagnosis (w425, no product changes): the test requires zsh/fish; ci.yml provisions them only in the cli-3 unit cell, while the affected-package shard uses a separate Ubuntu cell without those shells (ci.yml:1370-1371; scripts/pr-go-unit-shard.py:18,49-55,87; cmd/baha/context_terminal_test.go:460,467). This is an Owner-scope CI provisioning defect. Recommendation to Owner: provision the required shells in the specific affected-package cell, without broadening the matrix. No acceptance until the exact-head required Hosted checks pass.

## Owner instruction — minimal affected-package runner fix (2026-11-30)

The Owner's active PR-completion instruction authorizes this card to include the exact CI prerequisite correction in the same PR. The current develop workflow's `pr_affected_go` cell runs affected Go packages without `zsh`/`fish`; run 46317245423 shows `TestEndToEndInstalledZshAndFishWrappers` failing because `zsh` is unavailable. Add installation of both shells only to `pr_affected_go`, matching the existing `cli-3` prerequisite. Do not change matrix selection, add unrelated checks, or run a broad suite. This is the sole exception to the earlier `.github/**` scope exclusion; required selected checks must pass on the final exact PR head before acceptance.

- Owned files or areas: `scripts/pr-candidate-gate-checks.json`, `scripts/pr-gate-plan.py`, `scripts/test_pr_gate_coverage.py`

## CI routing update — 2026-11-30

The shell install was added only to `pr_affected_go` in commit `2c689bdf138bb5496b9fb60ce243181c6811cabf`. The first hosted candidate run (46433861206) then found that the two exact application files had no resolved candidate coverage mapping. Commit `311308ac7821e03e8f6a5038e44cce6272c257c3` adds an exact planner mapping and regression. It keeps the existing `source-contracts` package check and resolves the files through their trusted catalog rows: Docker/Podman `data-capabilities` for `manifest_validation.go` and Docker/Podman `lifecycle` for `runtime_identity_workload_test.go`. Targeted planner tests passed; the shallow CI fast-check passed 345 tests with 2 skipped. The full-history checkout fast-check hits an existing fixture failure in `test_deleted_source_with_removed_catalog_row_resolves_planner_green`, unrelated to this diff and skipped under the shallow CI checkout used by GitHub. Run 46433861206 belongs to the superseded head and was canceled; final head 311308ac7821e03e8f6a5038e44cce6272c257c3 is running selected checks in run 46434776463. Keep this card active until the final exact-head checks pass and the merge is verified.

## Current exact-head failure — 2026-12-01

Run 46434776463 completed FAILURE at head `311308ac7821e03e8f6a5038e44cce6272c257c3`. The affected Go package job and shell-install step succeeded; `PR Selected Checks` failed because `scripts/pr-gate-plan.py` reported unresolved application lifecycle/provider-resolution coverage for `internal/application/manifest_validation.go` and `internal/application/runtime_identity_workload_test.go`. Dispatch this card for a focused diagnosis and minimal correction in the candidate coverage catalog/planner and its focused regression only. Do not edit workflow selection, product code/tests, documentation or runtime scripts in this round; do not broaden checks. Requalify the resulting exact head with the existing required Hosted checks.

Flash observes full matrix run 46756186297 at head 7f134b56affe terminally. Interim rollup reports 20 success, 16 skipped, and failures in PR Native gate plan plus PR Selected Checks; run outcome is not acceptance. Reconcile exact terminal job/check states and investigate the 308 planner change if failures persist. No accept/merge until exact required gates and independent review pass.

Luna live refresh 2026-12-01: run 46756186297 is terminal CANCELLED at exact head 7f134b56affe39254947c481f7fea3187267ee90. PR Selected Checks and PR Native gate plan in this workflow run are SKIPPED, not failures or passes; validate completed unit/package tests but its runtime integration step was CANCELLED, so downstream required evidence is absent. Flash to establish cancellation cause and arrange only the required exact-head PR qualification; no acceptance/merge. Prior workflow_dispatch run 46752534330 does not replace PR Selected Checks.

Luna-disposition 2026-12-02 after lane w543 release: PR #1904 remains OPEN at exact head 7f134b56affe39254947c481f7fea3187267ee90, base develop 5d7386ffed4531afe264a4195271cd19f9c5cb73. Required correction stays within existing 0428-308 scope (`scripts/pr-gate-plan.py` + scoped tests): run 46751458546 failed PR · Native gate plan step Select exact PR native impact; log says "trusted planner artifact is stale or unresolved" (merge candidate HEAD 8d4197c19a5b6bcc0d69571f37ddcfe05024f41a, PR_HEAD 7f134b56..., BASE 64a16557...). Workflow-dispatch run 46763656231 ended CANCELLED and PR Selected Checks was SKIPPED, not evidence. Ready for a focused correction and a qualifying PR-triggered exact-head Hosted run; no acceptance/merge. Flash must check live ownership/write sets before dispatch.


## Luna-Disposition — required-gate / transport blocker — 2026-12-02

PR #1904 remains OPEN at `40f26c702b7766fa28cfca40063a862a40c636d4`; required run `46784075647` failed both `PR · Native gate plan` and `PR Selected Checks`. No gate exception is authorized: required CI cannot be bypassed. A rebase that removes the existing merge commit from branch ancestry would rewrite the published history and require force transport, also prohibited. Keep the PR and retained w554 worktree unchanged, do not accept/merge, and preserve the failed run as evidence. The card is blocked until an authorized forward-only ancestry solution or alternative compliant integration path is established. Owner decision required because current reported remedies conflict with binding no-force and required-CI gates.


## Planner route and current product candidate — 2026-12-04

Core PR [#1943](https://github.com/mcpdev80/baseharbor/pull/1943), exact head `9c2763b159d3861059aebfc497d32345e0380fca`, merged at `5997ef17f45552b0787b9423ca2b0690c567a3f8`; Hosted run [47243749928](https://github.com/mcpdev80/baseharbor/actions/runs/47243749928) completed successfully, including required job [144742254461](https://github.com/mcpdev80/baseharbor/actions/runs/47243749928/job/144742254461). Its Planner grant covers only `internal/application/manifest_validation.go` and `internal/application/runtime_identity_workload_test.go` as source-contract validation; it does not accept or merge product PR #1904.

For product PR #1904, [run 47245270265](https://github.com/mcpdev80/baseharbor/actions/runs/47245270265) passed on exact head `03d7e5e3ec83dc256be24dc89558cb8f29a37456`, including Affected Go packages, all four selected Docker and Podman data-capabilities and lifecycle checks, and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47245270265/job/144760614703). After a normal merge of the current `develop`, [run 47249436399](https://github.com/mcpdev80/baseharbor/actions/runs/47249436399) was qualifying current product head `c56a22d8a719b8feecaa54176f942d5320a853f5`. Product acceptance was still pending at that point.

That paragraph records the then-current state and is superseded by the final qualification below.

## Final exact-head qualification — 2026-12-04

Product PR [#1904](https://github.com/mcpdev80/baseharbor/pull/1904) was merged normally at `b1bfc7d26ccab1462ff5ddedcf72be0fce7efb16` on 2026-12-04 03:19:34 UTC after exact PR head `1bb06822180c9a22876acea9cfaf3fcab00f84cf` passed [Hosted run 47255030070](https://github.com/mcpdev80/baseharbor/actions/runs/47255030070), triggered by `pull_request`. `PR · Trusted Plan` job 144780023298, the unfiltered `PR · Affected Go packages` job 144780106509, `PR · Selected Checks` job 144790355473, and all four selected Docker/Podman data-capabilities and lifecycle jobs (144780663126, 144780663132, 144780663181, 144780663202) completed successfully.

The affected package executed `TestRuntimeIdentityWorkloadOverrideRejectsCrossPermissionDuplicateService` and retained the positive `TestRuntimeIdentityWorkloadOverrideDistinctServicesRemainsValid`; `TestRuntimeIdentityWorkloadOverrideUsesServiceScopedTokenForExplicitPermission` remains in the same package path. The earlier red planner evidence and planner-only #1943 route remain preserved above; they are not being represented as the final product qualification.

## Acceptance — 2026-12-04

The exact reviewed PR head is recorded in the Plan merge witness and matches the normally merged PR head. The merge witness names merge commit `b1bfc7d26ccab1462ff5ddedcf72be0fce7efb16`. The exact-head Hosted run and all required package, strict-selection and four selected native jobs are successful as listed above. The acceptance criteria are satisfied without a release-qualification claim.
