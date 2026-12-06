---
id: t-20261126-hunt46-recovery-backup-volume-heuristic
card_number: "0428-329"
card_short_title: "tighten recovery/backup match"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: "destroy --all removes every volume in the selected installation's destruction scope, including volumes labeled for recovery or…"
kanban_title: 0428-329 · tighten recovery/backup match
priority: ""
depends_on: [t-20261206-trusted-volume-inventory-ci-catalog]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1861", "mcpdev80/baseharbor#1926"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
kanban_followup_needed: "PR #1926 closed without merge on 2026-12-04 at head 158e1279be10967c8f50eaf7f0be8deba4691d4b; its remote branch is retained. Its four-file diff included internal/runtime/manual_repro_0428_329_test.go beyond the approved three-file scope, and run 46632962916 failed Trusted Plan before Docker/Podman qualification. Preserve the product requirement and approved scope; keep 0428-329 Planned for a later correctly scoped implementation."
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1861", "https://github.com/mcpdev80/baseharbor/actions/runs/46557545604", "https://github.com/mcpdev80/baseharbor/pull/1926", "https://github.com/mcpdev80/baseharbor/actions/runs/46632962916", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-329-w508-r3-handoff.md", "https://github.com/mcpdev80/baseharbor/commit/158e1279be10967c8f50eaf7f0be8deba4691d4b"]
---

- [ ] t-20261126-hunt46-recovery-backup-volume-heuristic · 0428 hunt H-V46: recovery/backup volume preservation uses a case-insensitive substring search (medium) #task #release/v0-4-28 #status/planned #view/planned #kind/task
    <!-- generated:card -->
    **PR:** [baseharbor#1861](https://github.com/mcpdev80/baseharbor/pull/1861), [baseharbor#1926](https://github.com/mcpdev80/baseharbor/pull/1926)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261206-trusted-volume-inventory-ci-catalog](t-20261206-trusted-volume-inventory-ci-catalog.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1861), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46557545604), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1926), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46632962916), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-329-w508-r3-handoff.md), [proof 6](https://github.com/mcpdev80/baseharbor/commit/158e1279be10967c8f50eaf7f0be8deba4691d4b)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261206-trusted-volume-inventory-ci-catalog](t-20261206-trusted-volume-inventory-ci-catalog.md)  
**Priority:** not set  
**PRs:** [baseharbor#1861](https://github.com/mcpdev80/baseharbor/pull/1861), [baseharbor#1926](https://github.com/mcpdev80/baseharbor/pull/1926)  
**Source:** 
<!-- /generated:links -->

## Goal

`destroy --all` removes every volume in the selected installation's destruction scope, including volumes labeled for recovery or backup. This is full destruction; retaining installation data would be app deletion rather than destroy. Ownership detection must still keep volumes outside the selected installation scope untouched.

## Acceptance

- Full destroy deletes every installation-owned volume, including recovery/backup volumes; no label-based preservation exception applies within the destruction scope.
- Ownership is determined by authoritative ownership/scope metadata, not substring heuristics. A foreign volume must not become part of the destroy scope because an unrelated label contains “backup” or “recovery”.
- Add focused regressions proving an owned recovery/backup volume is deleted and a foreign volume remains untouched.
- Bind the tests to existing checks and native runtime gates where the inventory path requires them; do not add a parallel CI framework.
- Record exact candidate SHA, tests, selected gates, triggers, and actual results.

## Dependencies and file ownership

- Required trusted-catalog prerequisite: [0428-428 · CI: trust volume inventory for both capability gates](t-20261206-trusted-volume-inventory-ci-catalog.md) must be integrated before a fresh product candidate is prepared.
- Owned files or areas: `cmd/baha/app_destroy_volumes_recovery_backup_test.go`, `internal/runtime/repository_volume_inventory.go`, `internal/runtime/repository_volume_inventory_test.go`.
- Shared code files: none identified. The catalog files are tracked only by the separate prerequisite above; do not include them in this product task or expand its three-file write set without a new PO disposition.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from hunt H-V46 (akte evidence/r28-welle6-2026-11-27/bughunt-hv46-state-lifecycle/ on origin/main 62de9bb74, anchor develop 2a141387d; re-verified against develop 384d857b5 at intake). BF-46-6 LIVE. `InventoryRepositoryVolumes` returns `RepositoryVolume{Shared bool}`; a volume is `Shared=true` (preserved) when mounted-shared, foreign/conflicting, unlabeled, or carries a recovery/backup label. The recovery/backup preservation (repository_volume_inventory.go:73-77) is a heuristic: `strings.Contains(strings.ToLower(key), "recovery")` plus a value substring check — a case-insensitive substring search, not an authoritative ownership record. A volume whose recovery data is labeled with a non-"recovery"/"backup" substring is classified as exclusively owned and deleted under full-destroy. Fix: tighten to an authoritative label-key match so full-destroy cannot delete recovery/backup data via a mislabeled volume.

## Handoff to Codeman (2026-11-29)

PR #1861 is open at ade7dab3cf06 and behind develop; Trusted Plan/Selected Checks failed. Recheck head, catalog dependency and CI before correction.

## Historical evidence preserved — 2026-11-30

Historical Plan #139 snapshot is preserved at [w334 evidence](../evidence/2026-11-27/w334-0428-329-recoveryheuristic/akte.md). Newer #1861 evidence and its actual current state remain authoritative; this is not product acceptance.

## Superseded Plan PR disposition — 2026-11-30

Plan PR [#139](https://github.com/mcpdev80/baseharbor-plan/pull/139) was closed after its target evidence and seven additional historical task descriptions were preserved on main. Those descriptions and their read-only triage are in [legacy task disposition](../evidence/2026-11-30/legacy-task-disposition/README.md); several still need current-board disposition, and no old card numbers were reactivated. PR head `9e238c7a2daea535da8e7f79f7f64bdd8801e9d5` and its branch/history remain available, including other historical stack material. This closure does not accept or merge the associated product work.


## PO scope disposition — 2026-12-01

The current PR body/test claim that an owned backup volume is preserved conflicts with acceptance: full destroy deletes every installation-owned volume, including recovery/backup volumes. Keep ownership derived from authoritative installation scope, and keep foreign volumes untouched regardless of misleading label text. Correct this same PR within the exact three-file write set recorded above. See [scope evidence](../evidence/2026-12-01/0428-329-scope-disposition.md). PR #1861 is stale against current develop; merge develop normally, correct the behavior, then run fresh exact-head Hosted checks. No acceptance or merge.


## PO transport disposition — 2026-12-01

Supersedes the previous recommendation to continue PR #1861. Flash and local Git confirm that `ade7dab3cf06658efd9a172ce3a674b887bd3c79` has no common ancestor with current `develop` `64a16557d2a1493a15acbb8dffb464866c2471ee`; normal develop integration is impossible. Preserve the old branch/evidence, supersede and close #1861, and create the sole replacement PR from current develop by manually recreating the approved behavior in the same three files. No cherry-pick, rebase, or force-push. Fresh exact-head Hosted checks and independent review are required; no acceptance or merge. See [transport evidence](../evidence/2026-12-01/0428-329-transport-disposition.md).

## Luna-Entscheidung — Refresh-Handoff 1777, 2026-12-01

Der Basisvergleich widerlegt die frühere Vermutung eines transienten Runner-Rennens: Run `46632962916` scheitert reproduzierbar am fehlenden Trusted-Plan-Katalogeintrag für `internal/runtime/repository_volume_inventory.go`; nachgelagerte Checks wurden übersprungen. Kandidat #1926 bleibt in `review`, nicht angenommen. Die gemeldete vierte Testdatei weicht außerdem vom engen Write-Set ab. Kein Rerun, Katalog-Edit, PR-Kommentar oder Merge, bis 0428-378 die gemeinsame Katalog-Ownership und den minimalen Integrationspfad geklärt hat.


## Trusted Plan coverage condition from 0428-378

The #1926 Trusted Plan failure in run [46632962916](https://github.com/mcpdev80/baseharbor/actions/runs/46632962916) reported the missing coverage row for `internal/runtime/repository_volume_inventory.go`, a source surface needed for this card's Docker/Podman data-capabilities acceptance. Any correction must bind that exact source row and the relevant same-PR test/source change. The proposed #1869 rows were rejected with its false-path patch and create no remaining dependency on #1918. Any #1926 row needed for this card must still be serialized against verified active shared-catalog work, including #1918/#1891 where their current diffs overlap; 0428-378 assigns no current lane owner and authorizes no catalog edit. This is a CI-coverage requirement, not evidence that the volume-destruction behavior has passed. See [0428-378 coordination evidence](../evidence/2026-12-01/0428-378-pr1926-catalog-ownership.md).


## Earlier route reclassification — 2026-12-04

At that point, the product correction and its runtime proof were separate: the local 0428-329 probe demonstrated the owned-volume-delete/foreign-volume-preserve contract, but no trusted existing route ran that exact probe on Docker and Podman, and #1926 was behind develop. The former Review lane was premature. Keep the product requirement Planned until an existing owner-controlled path can execute the exact probe on a fresh integrated candidate.

## #1926 closed without merge — 2026-12-04

Core #1926 closed unmerged with head `158e1279be10967c8f50eaf7f0be8deba4691d4b`; its remote branch remains at that head. The four changed public files were `cmd/baha/app_destroy_volumes_test.go`, `internal/runtime/manual_repro_0428_329_test.go`, `internal/runtime/repository_volume_inventory.go`, and `internal/runtime/repository_volume_inventory_test.go`. The manual reproduction file exceeded the previously approved three-file scope. Run [46632962916](https://github.com/mcpdev80/baseharbor/actions/runs/46632962916) failed Trusted Plan, and Docker/Podman qualification jobs were skipped. This is not product acceptance or trusted runtime proof. Preserve the accepted product requirement for a later implementation within its three-file scope.

## Separate trusted catalog prerequisite — 2026-12-06

The missing trusted minimum for `internal/runtime/repository_volume_inventory.go` is tracked separately in [0428-428](t-20261206-trusted-volume-inventory-ci-catalog.md). That task owns exactly `scripts/pr-gate-coverage.json` and `scripts/pr-native-source-minima.json`. Keep those files out of this product task and integrate their reviewed catalog-only candidate into `develop` before preparing the product candidate. The existing mixed product/catalog PR #1970 receives no exact-tree exception.
