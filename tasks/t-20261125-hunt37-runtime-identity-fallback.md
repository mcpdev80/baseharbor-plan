---
id: t-20261125-hunt37-runtime-identity-fallback
card_number: "0428-307"
card_short_title: "runtime-identity fallback"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Remove the shared legacy app-token fallback for broker-consuming services that lack an explicit runtime permission. Each service…
kanban_title: 0428-307 · runtime-identity fallback
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1877]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1877@feaa68e597d0c4b2f6c4cdfa06d315f97a8ef093"]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1877", "https://github.com/mcpdev80/baseharbor/actions/runs/46867282075", "https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31", "https://github.com/mcpdev80/baseharbor/actions/runs/47326717648", "https://github.com/mcpdev80/baseharbor/actions/runs/47330133786", "https://github.com/mcpdev80/baseharbor/commit/6d62f9fe25c3a9448cb0f55b2e527b8dadb630b4"]
---

- [x] t-20261125-hunt37-runtime-identity-fallback · 0428 hunt H-V37: runtime-identity fallback silently downgrades to shared legacy app token (medium) #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1877](https://github.com/mcpdev80/baseharbor/pull/1877)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1877), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46867282075), [proof 3](https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47326717648), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47330133786), [proof 6](https://github.com/mcpdev80/baseharbor/commit/6d62f9fe25c3a9448cb0f55b2e527b8dadb630b4)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1877](https://github.com/mcpdev80/baseharbor/pull/1877)  
**Source:** 
<!-- /generated:links -->

## Goal

Remove the shared legacy app-token fallback for broker-consuming services that lack an explicit runtime permission. Each service must use an explicit, authorized runtime identity scoped to its own application/service.

## Scope

- In scope: requalify the canonical existing product/test PR #1877 after a normal merge of current `develop`; preserve its implementation and run the checks selected for the final exact head. Existing PR paths: `cmd/baha/app_workload.go`, `cmd/baha/app_workload_runtime_identity_fallback_test.go`, and `scripts/pr-gate-coverage.json` (existing rows only).
- Out of scope: candidate consent changes, a new identity store, broad authorization redesign, edits to separate catalog PR #1876, a new PR, or edits to the preserved dirty w397 worktree. Requalify #1877 only in a fresh isolated worktree after 0428-306 releases the shared coverage-file lane; if its normal merge conflicts in that file, stop and report.

## Acceptance

- A missing per-service runtime identity fails closed; it never falls back to a shared legacy app token.
- A valid explicit identity remains scoped to its authorized service/application and cannot access a sibling service.
- Errors explain the missing authorization without exposing token values or secret material.
- Add focused positive and negative regressions, including the prior fallback case; bind them to the existing package/gate that actually runs them.
- Preserve all existing consent and operator-authorization checks.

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

- Owned files or areas: `cmd/baha/app_workload.go`, `cmd/baha/app_workload_runtime_identity_fallback_test.go`, `scripts/pr-gate-coverage.json` (existing rows only; no new catalog edits).
- Shared files: coordinate through the owning task.


## Owner decision — 2026-11-25

Remove the shared legacy app-token fallback. Require an explicit, narrowly scoped runtime identity; do not retain an implicit compatibility fallback.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

- **w397 (2026-11-27):** implemented the fix + focused regressions and registered
  them in the trusted CI coverage catalog. Product branch `w397-0428-307-idfallback`
  head `254621f5655051d087d79fb7668b683dcfda5b93` (PR #1875, base develop):
  `cmd/baha/app_workload.go` admits a service to `RuntimeIdentityServices` only on
  an explicit runtime permission (legacy `BASEHARBOR_RUNTIME_TOKEN_FILE` binding no
  longer admits; unauthorized services fail closed with
  `ErrRuntimeIdentityRequiresExplicitPermission`); new
  `cmd/baha/app_workload_runtime_identity_fallback_test.go` pins the prior fallback
  case (negative) and the explicit-permission case (positive). Local prechecks
  (`go build`, `go vet`, `gofmt`) clean; both tests pass under the exact CI
  `cli-package-tests` auto-discovery shard and `atomic/{docker,podman}/data-capabilities`
  native gate (trusted planner `coverage_status=resolved`, narrow matrix).
  Blocker: two Hosted CI runs (#1875) FAIL in `PR · Trusted Plan` — the trusted
  planner reads `scripts/pr-gate-coverage.json` from the develop tip
  (`effective_base`), and the registration is not an ancestor of that tip.
  Resolution (owner/coordinator scope): merge catalog PR #1876
  (`lane-0428-307-ci-catalog` → develop, head `98cb8a725`) to develop, then re-run
  CI on `254621f565`. Evidence:
  `evidence/2026-11-27/w397-0428-307-idfallback.md`.

- **w397 resolved the blocker root (2026-11-27):** verified the trusted CI reads
  the catalog from `effective_base`, which for a develop-targeted PR push where
  `INTEGRATION_SHA == HEAD_SHA` equals the develop tip (ci.yml line 832). #1876 is
  still unmerged, so the develop tip is `ea5218d7` (catalog absent). Simulating
  `effective_base` = develop **with the registration** (diff `ea5218d7..254621f565`
  against the registered catalog), the trusted planner becomes `coverage_status=resolved`,
  selects the `atomic/{docker,podman}/data-capabilities` focused native gate plus
  `cli-package-tests` (auto-discovery runs both new tests); no release matrix. The
  fix, tests and registration are complete and minimal; the only missing link is
  #1876 merging to develop.

## Task

Cast from hunt H-V37 (akte plan main 687af1678, evidence/r28-welle6-2026-11-26/bughunt-hv37-compose-identity/): H-V37-D (MEDIUM) - broker-consuming services WITHOUT explicit runtime permission silently fall back to the SHARED legacy app token instead of a per-service runtime identity. Fail-closed or explicit consented fallback per secure-by-design; product-adjacent to consent surfaces - implementation must NOT weaken consent checks; add regression proving per-service scoping.



## Current PR receipt (2026-11-27)

- #1875 was the implementation + focused-regressions PR (closed as an identical duplicate of #1877 on 2026-11-30) at head 254621f5655051d087d79fb7668b683dcfda5b93; run 45993507477 failed the trusted develop-catalog gate.
- #1876 is held after Codex review at head 98cb8a725ac78e56959ead4dd6b7757ebabde856; review evidence: https://github.com/mcpdev80/baseharbor-plan/blob/ff473fde6a6bdf8f17b28caacf186c8fe1d65b14/evidence/2026-11-27/0428-307/pr1876-exacthead-review.md.
- #1877 is the canonical-identity reissue carrier at head 013fdfb82cf9dcab862aa430459bd880c0a806fd; run 45998693008 failed because the trusted develop catalog does not yet declare runtime-gate ownership for the changed source files.

## Duplicate PR disposition — 2026-11-30

After independent review and exact file-blob comparison, [#1875](https://github.com/mcpdev80/baseharbor/pull/1875) was closed as superseded by the canonical-identity reissue [#1877](https://github.com/mcpdev80/baseharbor/pull/1877). Both heads have identical blobs for `cmd/baha/app_workload.go`, `cmd/baha/app_workload_runtime_identity_fallback_test.go` and `scripts/pr-gate-coverage.json`; #1875 head `254621f5655051d087d79fb7668b683dcfda5b93` and its branch/history remain available. #1877 stays open and is not qualified or merged; separate catalog PR #1876 also stays open. Closing #1875 does not accept this card or assert that the product fix has landed.

2026-12-02 PO-Requalifikation nach Flash 2937: PR #1877 bleibt OPEN auf 013fdfb82cf9dcab862aa430459bd880c0a806fd; der letzte Trusted-Plan-Fail liegt vor dem candidate-coverage-Landing in develop. Ghost-Claim w397 entfernt; keine Live-w397-Session. Das erhaltene Worktree /home/marcel/dev/baseharbor-ecosystem/workers/w397-0428-307-idfallback-wt ist dirty (lokale Loeschung scripts/pr-gate-coverage.json und untracked evidence) und bleibt unangetastet. Fuer Nacharbeit nach 0428-306 nur frisches isoliertes Worktree auf Basis des bestehenden PR #1877 verwenden; keine parallele Aenderung am gemeinsamen scripts/pr-gate-coverage.json. #1876 nur nach Live-Abgleich behandeln; normale develop-Merge-Regel, keine Force-Aktion.

2026-12-02 PO-Disposition: w617 freigegeben. PR #1877 ist offen bei SHA 1d06bd10d56eb7b1ea31540b0274fd8eedde5940; der develop-Abgleich ist abgeschlossen. Keine Abnahme wegen des terminal fehlgeschlagenen Zusatzchecks. PR und Worktree bleiben erhalten. Flash ermittelt die zuständige Karte für die fehlende Gate-Deklaration. Erst nach dieser Korrektur gezielte Hosted-CI-Verifikation.

## Verified qualification and merge — 2026-12-04

Existing [PR #1877](https://github.com/mcpdev80/baseharbor/pull/1877) passed [run 47326717648](https://github.com/mcpdev80/baseharbor/actions/runs/47326717648) at `f53a23c1de6ffdc0cfadad71d266ea588c38a70a` on Develop `09247746d7d78f7caff18541440e3451cdc0cc31`. The real Docker Data Capabilities job, the existing CLI package validation and the required aggregate passed. Independent review confirmed the missing-permission rejection and explicit-permission regression. This is the #1877 route proof for 0428-422.

After #1879 merged, the same product diff advanced normally to `feaa68e597d0c4b2f6c4cdfa06d315f97a8ef093` on Develop `2559ee8126b0970a4b3624cc0f8941b568759ac3`. [Run 47330133786](https://github.com/mcpdev80/baseharbor/actions/runs/47330133786) passed the existing CLI checks, the [actual Docker Data Capabilities job](https://github.com/mcpdev80/baseharbor/actions/runs/47330133786/job/145032468648) and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47330133786/job/145040324802). #1877 merged to Develop at `6d62f9fe25c3a9448cb0f55b2e527b8dadb630b4` with the exact tested tree.

## Accepted product correction — 2026-12-04

`TestRepositoryWorkloadBindingPlanRejectsLegacyBindingOnlyService` checks rejection of the legacy-only token binding. `TestRepositoryWorkloadBindingPlanAdmitsExplicitPermissionService` checks the explicit permission path and the selected service list. Both are discovered in the existing `cmd/baha` package checks. Independent review confirmed the narrow change and unchanged consent boundary. The [published review validation](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47333880090) and the live merge witness bind the accepted correction to the reviewed #1877 head.

## Catalog duplicate closed — 2026-12-04

[Core #1876](https://github.com/mcpdev80/baseharbor/pull/1876) was closed after independent review verified that its complete diff consisted of the same two source mappings already integrated through #1877. Current Develop contains both exact rows and both mapped files. The branch `lane-0428-307-ci-catalog`, its head `5abd13c5291b1c39cb8992b359668d908047cf87`, and the review evidence are preserved.
