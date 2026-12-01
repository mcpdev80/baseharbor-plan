# 0428-329 / PR #1861 transport disposition (2026-12-01)

## Witnesses

- Existing PR head: `ade7dab3cf06658efd9a172ce3a674b887bd3c79`, old PR base `ea5218d72e263f21e79853b679af50074dab8c25`; current develop: `64a16557d2a1493a15acbb8dffb464866c2471ee`.
- Flash measured no merge base between existing head and current develop; the local Git object graph independently confirms `git merge-base` returns no result. Normal `git merge origin/develop` is therefore impossible. Rebase, cherry-pick and force-push are prohibited.
- Current candidate file set is three files: `cmd/baha/app_destroy_volumes_recovery_backup_test.go`, `internal/runtime/repository_volume_inventory.go`, `internal/runtime/repository_volume_inventory_test.go`.
- Read-only inspection of the existing candidate confirms the intended assertions: an owned recovery/backup volume is selected for deletion, while a foreign volume with misleading backup text remains outside the destructive scope. This is code inspection only; no Hosted qualification or acceptance is implied. Run 46557545604 is a failure on older SHA `6164f3e6ac0aed904d66113fdafeae50f15828f6`, not evidence for the current candidate.

## PO decision

Supersede the prior recommendation to continue the same #1861 branch. Preserve its branch and evidence, close #1861 as superseded, and create the sole replacement candidate from current `origin/develop`. Recreate the approved behavior manually within the same three-file write set; do not cherry-pick, rebase or force-push. Keep only one open integration PR for 0428-329. After the replacement PR is opened, update this card's PR link and obtain fresh exact-head Hosted checks. No acceptance or merge until all card criteria and independent review are complete.
