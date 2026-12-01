# 0428-329 / PR #1861: PO scope disposition (2026-12-01)

## Current remote state

- PR #1861 is OPEN, branch `w334-0428-329-recoveryheuristic`, head `ade7dab3cf06658efd9a172ce3a674b887bd3c79`, base `ea5218d72e263f21e79853b679af50074dab8c25`.
- Current `develop` at this check is `64a16557d2a1493a15acbb8dffb464866c2471ee`; PR #1861 is stale against it. Refresh and use a normal `git merge origin/develop`; no force-push or cherry-pick.
- Run 46557545604 is terminal failure on older, non-current head `6164f3e6ac0aed904d66113fdafeae50f15828f6`; it is not qualification evidence for the current PR head.
- Current PR diff is exactly `cmd/baha/app_destroy_volumes_recovery_backup_test.go`, `internal/runtime/repository_volume_inventory.go`, and `internal/runtime/repository_volume_inventory_test.go`.

## PO decision

The card acceptance is authoritative: full destroy deletes every volume owned by the selected installation, including recovery/backup volumes; foreign volumes remain untouched. PR #1861's current body/test claim that an owned backup volume is preserved conflicts with that acceptance. This is a task-contract mismatch, not accepted behavior.

Keep the same PR and correct only the three files above. Determine deletion versus preservation from authoritative installation ownership/scope metadata, never substring labels. Add focused regressions proving an owned recovery/backup volume is deleted and a foreign volume with misleading recovery/backup text is not adopted or deleted. Do not merge or accept until this behavior matches the card and fresh exact-head Hosted checks pass.

## Flash dispatch note

No active owner or worker was found in the published card at decision time. Ready for one uniquely claimed lane after this Plan update. The lane must refresh PR/develop and task contract first, preserve the same three-file write set, and run only the required Hosted checks after correction.
