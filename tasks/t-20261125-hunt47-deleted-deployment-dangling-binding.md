---
id: t-20261125-hunt47-deleted-deployment-dangling-binding
card_number: 0428-350
card_short_title: clean bindings of deleted apps
type: bug
areas: [cli, deployment]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Reconcile dangling provider bindings against the authoritative Target inventory so stale entries in provider-registry.json can…
kanban_title: 0428-350 · clean bindings of deleted apps
priority: low
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1903"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1903@4d31809de6017e8e62c55d0570a848c24c839cc1"]
evidence: ["https://github.com/mcpdev80/baseharbor/blob/develop/internal/capability/registry.go", "https://github.com/mcpdev80/baseharbor/actions/runs/46318082327", "https://github.com/mcpdev80/baseharbor/actions/runs/46826292966", "https://github.com/mcpdev80/baseharbor/actions/runs/47276470792", "https://github.com/mcpdev80/baseharbor/pull/1951", "https://github.com/mcpdev80/baseharbor/actions/runs/47276470792/job/144852234098", "https://github.com/mcpdev80/baseharbor/actions/runs/47276470792/job/144862083396", "https://github.com/mcpdev80/baseharbor/commit/d993e186c03e1acbdff42889e001478fd2f18fa9", "https://github.com/mcpdev80/baseharbor/actions/runs/47288549858", "https://github.com/mcpdev80/baseharbor/actions/runs/47337613075"]
---

- [x] t-20261125-hunt47-deleted-deployment-dangling-binding · 0428 hunt H-V47: provider-registry bindings of deleted deployments are never collected (Validate-perpetuating garbage) #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/deployment #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** low  
    **PR:** [baseharbor#1903](https://github.com/mcpdev80/baseharbor/pull/1903)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/develop/internal/capability/registry.go), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46318082327), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46826292966), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47276470792), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1951), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47276470792/job/144852234098), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47276470792/job/144862083396), [proof 8](https://github.com/mcpdev80/baseharbor/commit/d993e186c03e1acbdff42889e001478fd2f18fa9), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47288549858), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47337613075)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Owner:** unassigned  
**Priority:** low  
**PRs:** [baseharbor#1903](https://github.com/mcpdev80/baseharbor/pull/1903)  
**Source:** 
<!-- /generated:links -->

## Summary

Reconcile dangling provider bindings against the authoritative Target inventory so stale entries in `provider-registry.json` can be removed automatically. Preserve live bindings and shared instances.

## Scope

- In scope:
  - Correct the existing #1903 implementation in `internal/application/provider_registry.go`: distinguish a successfully read empty deployment inventory from an unavailable Target. A successful empty inventory permits deployment-identity garbage collection; a lookup error preserves bindings whose provider instance still exists.
  - Add the focused regression in a new `internal/application/provider_registry_gc_test.go`, covering both cases together with the existing missing-instance case. Keep all changes on the existing PR #1903.
- Out of scope:
  - v1 file migration (0428-341); destroy-all disclosure (0428-343).

## Acceptance

- A successful empty inventory removes a binding whose provider instance still exists but whose deployment is absent; an unavailable inventory preserves that binding. A missing-instance binding is removed in the same pass, while a live deployment binding remains unchanged.
- `baha app list`/plan paths never surface provider capacity owned by removed deployments; regression asserts the GC in `internal/application`.

## Required checks

- **Modified features:** `internal/application/provider_registry_test.go` suites (binding isolation, legacy migration) stay green.
- **New tests:** retain `TestReconcileGarbageCollectsDanglingBindings` and add a focused empty-versus-unavailable inventory regression in package `internal/application`; auto-discovered unit lane.
- **CI integration and mapping:** add the new test file's exact coverage entry to the same PR after #1901 releases the shared classifier/catalog surface. No `.github/**` change. Do not start Hosted qualification until the same-PR mapping is present.
- **Mapping selection proof:** plan artifact.
- **Hard acceptance gate:** SHA -> test ID -> gate -> run URL.

## Dependencies and file ownership

- Owned files or areas: `internal/application/provider_registry.go`, `internal/application/provider_registry_gc_test.go`.
- Deferred shared integration files: `internal/application/provider_registry_test.go`, `internal/capability/registry.go`, and `scripts/pr-gate-coverage.json`. Do not edit them before the #1901 writer releases these surfaces; integrate all needed #1903 changes in the same PR afterward.

## Handoff

- 2026-11-29: PR #1903 head `0eda463581ecc7683794bc647290ba8dc2805c5f`, 7 commits ahead / 0 behind `develop`. Hosted run [46318082327](https://github.com/mcpdev80/baseharbor/actions/runs/46318082327) fails `PR · Trusted Plan` because `internal/application/provider_registry.go` is uncataloged; `PR Selected Checks` fails and affected checks are skipped. The run skips affected jobs after this resolver failure; prior run 46314426508 also has unresolved zsh-cell and ci-executor failures. Do not count local test reports as acceptance evidence. Hold until #1901 lands; then Lane (or a fresh lane after release) merges `origin/develop`, adds the exact remaining #1903 row in this same PR, and runs required Hosted CI.
- The change in `provider_registry_test.go` is an additive 58-line test at EOF; no shared hunk was observed in this diff. Preserve it and resolve any rebase conflict normally after #1901.
- Cast from hunt H-V47 intake (akte `evidence/r28-welle6-2026-11-27/bughunt-hv47-upgrade-migration/`, origin/main 59a288736, anchor develop 99d9ddebc) as a NEW row BF-47-11 discovered during the BF-47-1 fixture probe at intake: `Register()` on a registry whose bindings already reference the instance does not dedupe, and `releaseDeployment` prunes instances only for the released application — the dangling-binding case above was reproduced live while probing the v1 revive path (the post-reconcile registry retained a binding whose instance was pruned in the interrupted-release variant). Severity low: garbage grows only after interrupted destroys, no data loss.
- Current state, branch, PR and evidence links. Newest first.


## PO Integration Dependency — 2026-11-29

PR #1903 overlaps PR #1901 in `internal/capability/registry.go`, `internal/application/provider_registry_test.go`, and `scripts/pr-gate-coverage.json`. Lane owns all classifier and coverage changes through #1901. Until #1901 lands, Lane may edit only the disjoint `internal/application/provider_registry.go`; the shared files stay untouched. After #1901 lands, integrate with `git merge origin/develop` and a normal push, then add any still-required exact #1903 coverage rows in the same PR and run all selected Hosted checks on its final head. Record `t-20261125-hunt47-version-gate-error-surface` as a formal card dependency before moving #1903 to review/acceptance; this sequencing does not block the disjoint application implementation.

Run 46314426508 on #1903 also found two separate blocking failures: `PR · Affected Go packages` failed `TestEndToEndInstalledZshAndFishWrappers` because zsh is absent from that CI cell (job 141508021427), and `PR · Validation · ci-executor-tests` failed `test_deleted_source_with_base_cataloged_sibling_resolves_planner_green` (job 141508021487; `scripts/test_pr_ci_fallback.py:230`). The runner-cell failure is an Owner-scope `.github/**` finding; no worker may repair it. Neither failure can be skipped or treated as acceptance evidence.


## PO disposition — exact-head run 46318082327

#1903 is OPEN at `0eda463581ecc7683794bc647290ba8dc2805c5f` refreshed 2026-12-02. Its product code and existing regression are present, but `targetDeploymentIDs` conflates successful empty inventory with lookup failure (`len(records) == 0` returns nil), so the explicit acceptance case for an existing provider instance with no deployment record is not implemented. Start only the disjoint correction in `provider_registry.go` and new `provider_registry_gc_test.go`; defer the shared test file and catalog until #1901 releases them. The 0428-351 dependency gates same-PR catalog integration, Hosted qualification, review and acceptance, not this independent code/test work. Preserve the existing runner/ci-executor holds; no local tests, CI reruns, acceptance or merge.

2026-12-02 PO-Entscheidung: Lane hat den disjunkten Code/Test-Slice auf #1903 geliefert; aktueller Candidate-Run belegt den noch fehlenden Catalog-Blocker. Lane ist freigegeben, PR/Branch/Worktree bleiben erhalten. Karte wartet jetzt explizit auf 0428-351, danach folgt nur die gemeinsame Catalog-Integration und Hosted-Requalifikation im selben PR.

## Preserved dependency record

PR #1903 bleibt OPEN auf 5c24d7e3. Run 46826292966 auf diesem Head ist terminal failure bei Trusted Plan und PR Selected Checks; provider_registry.go ist noch nicht klassifiziert, Native data-capabilities wurde übersprungen. Die gemeinsame Catalog-Zeile ist für 0428-351/#1901 reserviert. Nach Abschluss und Freigabe von #351 dieselbe Zeile im bestehenden #1903 ergänzen, current develop normal mergen und exakten Head qualifizieren; den alten Head nicht erneut laufen lassen.

## Current qualification — 2026-12-04

After #1901 was accepted under 0428-351 and the focused Planner route from [#1951](https://github.com/mcpdev80/baseharbor/pull/1951) merged, the existing [#1903](https://github.com/mcpdev80/baseharbor/pull/1903) branch was updated normally to `6f1110875f70d36b412aa02e610d519675121fc3` on `develop` `5907f562962d59cdf82d5245a343f9629ab8e3a0`. The patch distinguishes a successful empty Target inventory from an unavailable inventory, preserves old bindings without an environment when the same application still has a deployment on that Target, and keeps the required named regression. Independent source review and exact local plan resolution passed. The [exact Hosted run](https://github.com/mcpdev80/baseharbor/actions/runs/47276470792) is pending; the card remains active.


## Exact failure detail — 2026-12-04

Core #1903 remains active at head `6f1110875f70d36b412aa02e610d519675121fc3`. Run [47276470792](https://github.com/mcpdev80/baseharbor/actions/runs/47276470792) is terminal FAILURE. Affected Go job [144852234098](https://github.com/mcpdev80/baseharbor/actions/runs/47276470792/job/144852234098) actually fails `TestCapabilityRemovalPreservesSharedProviderOwnerAndOtherApp` (`app_core_requirement_test.go:108`): the assertion reports `shared ownership/consumer lost`, with the shared instance present but `Bindings: []`. The separate Atomic Docker data-capabilities job [144862083396](https://github.com/mcpdev80/baseharbor/actions/runs/47276470792/job/144862083396) passed. This proves the test assertion failed on this candidate; current evidence does not establish whether the underlying cause is product behavior or fixture/setup. Do not infer either classification until the test path and fixture are examined. No product acceptance.


## Fresh hosted qualification — 2026-12-04

Core #1903 is now OPEN at exact head `d993e186c03e1acbdff42889e001478fd2f18fa9`; exact-head run [47288549858](https://github.com/mcpdev80/baseharbor/actions/runs/47288549858) is queued. The prior run's failing `TestCapabilityRemovalPreservesSharedProviderOwnerAndOtherApp` and passing Atomic Docker result remain historical evidence on the previous head. Do not treat either as current-head qualification; the fixture-versus-product cause remains undetermined pending the new run and review.

## Verified qualification and merge

[#1903](https://github.com/mcpdev80/baseharbor/pull/1903) previously passed the affected Go packages and actual Docker Data Capabilities at `0f3f2f9915bc4b16810e23bae615c9e58567a730` in [run 47292413663](https://github.com/mcpdev80/baseharbor/actions/runs/47292413663). The fixture records both authoritative deployments before testing retention of the shared provider.

The existing candidate passed [run 47337613075](https://github.com/mcpdev80/baseharbor/actions/runs/47337613075) at `4d31809de6017e8e62c55d0570a848c24c839cc1` on Develop `da15c117ff39107e42cfaa08777f85fc95e15670`. The selected CLI and source validations, [actual Docker Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/47337613075/job/145057889818) and [required aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/47337613075/job/145069747718) passed. Independent review confirmed the authoritative Target inventory checks and shared provider retention. #1903 merged to Develop at `5b4f727e36904f5048ed4d198b591cbc9d40f54e` with the exact tested tree.

## Accepted reconciliation correction — 2026-12-04

The package regressions `TestDanglingGCEmptyInventoryRemovesBinding`, `TestDanglingGCUnavailableInventoryPreservesBinding`, `TestDanglingGCInventoryPresentKeepsBinding`, and `TestReconcileGarbageCollectsDanglingBindings` cover the required inventory and binding conditions. `TestDanglingGCNoncanonicalRootFailsClosed` and `TestReconcileUsesRegistryTargetForDeploymentInventory` check the Target boundary, and `TestCapabilityRemovalPreservesSharedProviderOwnerAndOtherApp` covers the CLI shared-owner case. The [published review validation](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47342100194) and live merge witness bind the accepted reconciliation correction to the reviewed #1903 head.
