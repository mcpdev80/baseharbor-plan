# Read-only diagnosis — PR #1860 catalog / Trusted Plan / Selected Checks blocker

Lane `w546-0428-387-diag1860` · card `0428-387` · task `t-20261201-pr1860-catalog-refresh-diagnosis`
Date: 2026-12-01 (read-only inspection, no tests/builds/CI/push).

## 1. Current PR state

- PR: `mcpdev80/baseharbor#1860` `test(0428-312): assert workload volumes in recovery manifest (H-V39/F4)`
- State: **OPEN**, draft = false, base `develop`
- Head (verified via `gh pr view` + `git ls-remote refs/pull/1860/head`): **`057ce8c55416f8970a40e88af3dbaf7115ec26ec`** — matches the mission-expected head exactly.
- Parent pair (merge commit): `(6deab9ff68d15060525cc3078e828027e65e9955 , ea5218d72e263f21e79853b679af50074dab8c25)` where the second parent is `origin/develop` tip.
- develop tip (verified): `ea5218d72e263f21e79853b679af50074dab8c25`.
- Files changed in #1860 (exactly 2, 118 add / 0 del):
  - `internal/applicationbackup/recovery_manifest_workload_test.go` (new Go test, 3 tests)
  - `scripts/pr-gate-coverage.json` (one new catalog row)

## 2. Latest hosted check / run evidence (terminal, no new runs started)

- Run `45934371723` (GitHub `databaseId`), head `057ce8c55`, event `pull_request`, base `develop`, created 2026-11-27T03:28:30Z, updated 2026-11-27T03:29:15Z — **conclusion `failure`**.
- Only run for head `057ce8c55` (confirmed via `gh run list --commit 057ce8c55`; no newer run exists).
- Failing checks on that run:
  - `PR · Trusted Plan` — **fail** (job `140294078507`)
  - `PR · Selected Checks` — **fail** (job `140294213409`)
- Passing: `PR · Native gate plan`, `PR · Source format`, `Workflow policy`.
- Everything else (`PR · Go unit shards`, `PR · Native`, `PR · Validation`, `Consumer Pins`, pre-release, HA docker/podman, …) — **skipping** (native runtime never selected because Trusted Plan fails first).
- Terminal error line (from prior akte, identical across runs `45934371723`, `45933303115`, `45929952932`):

  ```
  ValueError: invalid trusted PR gate coverage catalog: uncataloged source change,
  no declared runtime gate owner:
  internal/applicationbackup/recovery_manifest_workload_test.go
  (id source.internal_applicationbackup_recovery_manifest_workload_test_go):
  add this source with its surfaces to scripts/pr-gate-coverage.json
  ```

## 3. Catalog finding — CURRENT / NOT fixed

**The failing catalog check remains current (BLOCKED, not a product defect).**

Root cause (confirmed against live data + CI semantics):

1. `ci.yml` `PR · Trusted Plan` resolves `controller = effective_base = target_tip = current develop` (`ea5218d72`) for a 2-parent merge. It reads `scripts/pr-gate-coverage.json` **from the trusted develop controller**, not from the PR candidate tree.
2. `develop` `ea5218d72` currently has the `recovery_manifest_workload_test_go` row **absent** (`grep -c recovery_manifest_workload` on the develop catalog = 0).
3. The PR candidate at `057ce8c55` **does** contain the row (`scripts/pr-gate-coverage.json:2720-2728`), but candidate-side rows do not authorize the trusted-plan validator (`validate-pr-gate-coverage.py` `unresolved_source_error` requires the declared owner on the trusted base).
4. Diff `ea5218d72..057ce8c55` marks the test file as ADDED, so the fail-closed validator blocks the run.

**Consequence: #1860 cannot pass `PR · Trusted Plan` / `PR · Selected Checks` until the missing catalog row lands on trusted develop.** This is a baseline/gate-registration gate (family 0428-359 / plan #136), not a functionality defect. No functional test was ever selected or executed, so no runtime failure is demonstrable.

The missing row (exact JSON, identical to the PR-head candidate row):

```json
{
  "id": "source.internal_applicationbackup_recovery_manifest_workload_test_go",
  "path": "internal/applicationbackup/recovery_manifest_workload_test.go",
  "surfaces": [
    "source.gate.atomic.docker.data.capabilities",
    "source.gate.atomic.podman.data.capabilities"
  ],
  "runtime_specific": true
}
```

Insertion point on develop: **immediately after `scripts/pr-gate-coverage.json:2718`** (the `source.internal_applicationbackup_identity_regression_test_go` row); current develop line 2719 is the `source.cmd_baha_app_identity_dashboard_status_test_go` row.

## 4. Task 0428-312 contract / ownership finding

- Task contract exists: `t-20261125-hunt39-volume-recovery-manifest` (card `0428-312`), `parent: v0.4.28`, `prs: [#1860]`, `kanban_status: planned`, `kanban_lane: ready`, `owner: "Luna (handoff; no active worker)"`.
- It is a real, valid product task: the #1860 test implements its `H-V39` acceptance (assert recovery-manifest coverage for workload volumes).
- **No active worker / no blocking live ownership:** `owner` field = "Luna (handoff; no active worker)". No live session is running this card; this diagnosis lane `w546-0428-387-diag1860` is read-only inspection only. The historical worktrees `w372-0428-312-1860hop` (forward-hop + push, head `057ce8c55`, run `45934371723` failure) and `w380-0428-312-1860pre` (local-only baseline gate analysis) already landed their evidence on `origin/main`. Their records do **not** reserve the card against a new assignment; they document the blocker.
- The blocker is external to any single worker write-set: it is the develop-side catalog row, which must land via the family's baseline catalog PR (plan #136) / the #183-Pin sequence — **not** via a same-PR edit to #1860.

## 5. Bounded next action (recommended)

**Keep #1860 HELD until the baseline catalog row lands on trusted develop; then requalify.**

- Do NOT attempt a same-PR fix: #1860's candidate already carries the correct row; the trusted-plan validator deliberately ignores candidate-side rows. Re-pushing #1860 with a new hop would re-trigger the identical `failure`.
- The one remaining missing artifact for #1860 to go green is exactly the single develop catalog row (section 3), landed by family 0428-359 (plan #136). Until then, `PR · Trusted Plan` is BASELINE-GATED.

**Files a future implementation/qualification task may own** (exact paths in `mcpdev80/baseharbor`):

1. `scripts/pr-gate-coverage.json` — add the one `recovery_manifest_workload_test_go` row at develop line 2719 (section 3). This is the sole blocker for #1860's trusted-plan gate.
2. After that row lands on develop + #183-Pin sequence: re-hop the #1860 branch onto the new develop tip under the canonical lane identity, push, and run a fresh hosted CI on the exact new head expecting `PR · Trusted Plan` => pass and `PR · Selected Checks` => SUCCESS (new Run-ID).
3. If a future Impl task also owns the test file `internal/applicationbackup/recovery_manifest_workload_test.go`, keep its 3 test IDs unchanged: `TestWorkloadVolumesAssertedInRecoveryManifest`, `TestRecoveryManifestFailsClosedOnMissingOwnedWorkloadVolume`, `TestRecoveryManifestDiscoveryDoesNotInventWorkloadVolumeStateClass`.

## 6. Evidence / witness summary

- PR head verified: `057ce8c55416f8970a40e88af3dbaf7115ec26ec` (gh pr view + `git ls-remote refs/pull/1860/head`).
- develop tip verified: `ea5218d72e263f21e79853b679af50074dab8c25` (ls-remote).
- develop catalog: `recovery_manifest_workload_test_go` row ABSENT (curl raw catalog at develop tip; grep count 0).
- PR-head catalog: row present at `scripts/pr-gate-coverage.json:2720-2728`.
- CI: single run `45934371723` on head `057ce8c55` = `failure` (Trusted Plan + Selected Checks); no newer run.
- Prior akte on `origin/main`: `evidence/w372-0428-312-1860hop/akte.md` (forward-hop + blocker) and `evidence/w380-0428-312-1860pre/akte.md` (baseline-gate classification + exact missing row / insertion point).

<!-- read-only diagnosis, 0428-387, lane w546-0428-387-diag1860 -->
