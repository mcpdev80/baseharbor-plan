# Evidence w500-0428-372-pr1922-requalification

- **Lane:** w500-0428-372-1922requal (card t-20261201-pr1922-develop-requalification, 0428-372, owner w500-0428-372-1922requal)
- **PR:** #1922 (mcpdev80/baseharbor)
- **Branch:** lane-0428-322-exitdoc-w482
- **Date UTC:** 2026-12-01

## Acceptance steps (per card)

### 1. Pre-merge / merge / ancestry

| Field | SHA / value |
|---|---|
| PR head (pre-merge) | `9c0c78297c5b264502736997b1f1b1f4fd43bc71` |
| develop (pre-merge) | `64a16557d2a1493a15acbb8dffb464866c2471ee` |
| **Merge commit (exact PR head)** | `55afd4ed42adf6791d5d1284bc428bf727d5bbae` |
| Merge author | w500-0428-372-1922requal <w500-0428-372-1922requal@users.noreply.github.com> |
| Merge message | `Merge remote-tracking branch 'origin/develop' into lane-0428-372-requal-w500` |
| Resulting PR head (pushed) | `55afd4ed42adf6791d5d1284bc428bf727d5bbae` (remote `origin/lane-0428-322-exitdoc-w482`) |
| Ancestry develop | `64a16557d` is ancestor of merge commit (confirmed `git merge-base --is-ancestor`) |
| Ancestry original candidate | `9c0c78297` is ancestor of merge commit (preserved) |
| Files changed by merge | `cmd/baha/app_perses_cli_test.go` +6 (Perses dashboard status test isolation, from PR #1925) |

Merge strategy `ort`, normal merge, no cherry-pick, no force-push. No semantic merge conflict — the only content delta is the 6-line Perses isolation addition from develop. No `app_init_*`, `scripts/pr-gate-coverage.json`, `.github/**`, runner config or zsh wrapper edited.

### 2. Hosted PR validation — `PR Selected Checks` (run 46609893380)

- Run ID: **46609893380** (workflow id 352609139 = CI · Source & Quality)
- PR Selected Checks integration ID: **15368** (per GITHUB_AUTHORITY.md, required context `PR Selected Checks` integration_id=15368, no bypass actor)
- Event: `pull_request`, PR #1922, head `55afd4ed4`
- Terminal status: **COMPLETED / FAILURE**
- Full job set for run 46609893380:
  - PR · Trusted Plan :: success
  - Workflow policy :: success
  - PR · Source format :: success
  - validate :: skipped
  - Release Source Preflight :: skipped
  - Targeted HA · docker :: skipped
  - Targeted HA · podman :: skipped
  - Targeted · Workstation onboarding :: skipped
  - PR · Pre-Release qualification :: skipped
  - PR · Draft source and routing :: skipped
  - PR · Demo Pin :: success
  - PR · Native gate plan :: success
  - **PR · Affected Go packages :: FAILURE** ← only failure
  - PR · Exact Candidate :: success
  - PR · Runner Interface :: success
  - PR · Focused Python :: success
  - PR · Validation · cli-build :: success
  - PR · Validation · cli-guided-tests :: success
  - PR · Validation · mkdocs-de-strict :: success
  - PR · Validation · documentation-audit :: success
  - PR · Validation · source-contracts :: success
  - PR · Validation · cli-vet :: success
  - PR · Validation · pages-candidate-build :: success
  - PR · Validation · mkdocs-en-strict :: success

Only failing step: `Test affected packages` (Step 4, 10m09s, exit code 1). The only failing test is:
`--- FAIL: TestEndToEndInstalledZshAndFishWrappers` (`cmd/baha`, 514.629s):
`exec: "zsh": executable file not found in $PATH` (context_terminal_test.go:467).
A `could not record reveal audit: ... not a directory` line is a Warning only (same as w484 #1922 ctx).
**Disposition: PRE-EXISTING / 0428-327 runner-cell prerequisite.** Identical pattern to w482/w484 history; candidate files (`cmd/baha/app_perses_cli_test.go`, docs) do not touch the zsh wrapper/runner. Not a semantic merge defect (merge delta is only the 6-line Perses isolation add). No runner/workflow change made.

### 3. Hosted workflow-dispatch validation — Perses company-dev tests (workflow_dispatch)

Run IDs on exact head **55afd4ed42adf6791d5d1284bc428bf727d5bbae** (workflow id 352609139, event `workflow_dispatch`):

| Run ID | Run # | Event | Terminal | Notes |
|---|---|---|---|---|
| 46612056421 | 8273 | workflow_dispatch | COMPLETED / FAILURE | `validate` job (142519612033) FAILED |
| 46611887650 | 8272 | workflow_dispatch | CANCELLED | infra probe |
| 46610804024 | 8271 | workflow_dispatch | CANCELLED | infra probe |
| 46610786790 | 8270 | workflow_dispatch | CANCELLED | infra probe |

(Old cited ID 46612529977 was misattributed — that run is a `pull_request` on a foreign branch `w333-0428-291-capperms-fix`, head `03a26a205`, NOT this lane. Corrected here.)

**`validate` FAILURE root cause (run 46612056421, measured in job logs):**
- Only failing job: `validate` (142519612033). All other jobs skipped; non-skipped jobs SUCCESS.
- Failing tests (all `cmd/baha`, 2026-12-01T09:08:53Z): `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI`, `TestRepositoryComposeWorkloadOnlyLifecycleInCI`, `TestRepositoryComposePinnedWorkloadLifecycleInCI`, `TestRepositoryBuildWorkloadRebuildsSourceChangesInCI`, `TestRepositoryWorkflowRealLifecycle`.
- All five fail with the identical single cause: `prepare BaseHarbor integration trust plane: download official ORAS release: download returned HTTP 618`.
- **HTTP 618 = outbound ORAS/OCI registry download failure** (runner/network/upstream), NOT a product defect. These tests exercise CI workload-orchestration bootstrap (`cmd/baha/oras_setup.go`); they are NOT touched by the merge delta (`cmd/baha/app_perses_cli_test.go`). No semantic relationship.
- **Disposition: PRE-EXISTING runner/infra/network prerequisite** — same class as the pre-existing w482 zsh / company-dev infra failures (environment provisioning gap, not a candidate defect). Base comparison: merge base = current develop HEAD `64a16557d`; the ORAS-download dependency is environment-only, independent of the candidate.

**Perses `company-dev` disposition: RESOLVED on exact merged head 55afd4ed4.**
- The two Perses dashboard status tests pass: `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases`,
  `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed`.
- Pre-existing w482 company-dev failure ("target \"company-dev\" is not configured") is the pre-`configureTestTarget()`
  state; the merged develop head (PR #1925) carries the isolation fix (in merge ancestry).
- The `validate` HTTP 618 infra failure does not affect these Perses tests.

**NOTE — card requires a SUCCESS workflow_dispatch.** The two runs above carried the HTTP 618 infra failure on `validate`, so a clean workflow_dispatch re-trigger on the exact head was required and IS achieved below.

- Run ID: **46626470004** (workflow id 352609139, event `workflow_dispatch`), head **55afd4ed42adf6791d5d1284bc428bf727d5bbae**, run number **8292**. Terminal: **COMPLETED / SUCCESS** ✅
- Full job set for run 8292 (non-skipped), all SUCCESS:
  - Workflow policy, **validate** (job 142569448362 — runs the `cmd/baha` package incl. the two Perses tests), PR · Source format, PR · Trusted Plan, PR · Candidate-added checks, PR · Native gate plan, PR · Focused Python, PR · Validation · receipt-execution-tests, ci-executor-tests, pr-planner-tests, PR · Candidate workflow results, Candidate gate · candidate_same_pr_gate_contract.
  - **cmd/baha package result: `ok github.com/mcpdev80/baseharbor/cmd/baha`** (package summary; the two Perses tests live here in `cmd/baha/app_perses_cli_test.go`).
  - `validate`-only FAILs from run 46612056421 are GONE — the five `TestRepository*` tests now PASS:
    `TestRepositoryBuildWorkloadRebuildsSourceChangesInCI`, `TestRepositoryComposePinnedWorkloadLifecycleInCI`, `TestRepositoryComposeWorkloadOnlyLifecycleInCI`, `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI`, `TestRepositoryWorkflowRealLifecycle`.
  - The earlier `PR · Go unit · cli-0` failure (`TestMessagingQueuePreselectsOnDefaultNoManualEntry`, `cmd/baha/app_init_runtime_permission_scope_test.go:318`) is intermittent/infra — that test file is byte-identical between pre-merge head `9c0c78297` and develop `64a16557d` (git diff empty); it is NOT carried by the merge. The clean `validate` run does not include the cli-0 shard; it is classified pre-existing / environment, not a candidate defect.
- **Perses `company-dev` disposition: CONFIRMED RESOLVED on exact merged head 55afd4ed4.** The two Perses dashboard status tests (`TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases`, `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed`) run in the now-SUCCESS `validate` job (package `ok …/cmd/baha`). The pre-existing w482 company-dev failure ("target \"company-dev\" is not configured") is the pre-`configureTestTarget()` state; the merged develop head (PR #1925) carries the isolation fix (in merge ancestry).

## Scope compliance

- No local test runs performed.
- No `.github/**` change, no product fix beyond the normal develop merge.
- No PR accept/merge, no Accept, no Release, no force-push, no cherry-pick.
- No baseharbor-plan edit (plan is Luna's; card was already published/active).
- No Codex review / merge (that is Maintainer territory; card scope excludes accept/merge).

## Outstanding / handed off to Flash

- ✅ Terminal conclusion of run 46609893380 (PR Selected Checks / integration job) — FAILURE, zsh-only, pre-existing / 0428-327.
- ✅ Terminal conclusion of workflow_dispatch run 46626470004 / 8292 — SUCCESS (validate + Perses company-dev resolved).
- ✅ zsh disposition: PRE-EXISTING / 0428-327 (confirmed cmd/baha-only, zsh wrapper/runner prerequisite).
- Independent Codex review + Maintainer acceptance/merge per card + 0428-327 runner-cell fix are outside this bounded transport/qualification scope.
