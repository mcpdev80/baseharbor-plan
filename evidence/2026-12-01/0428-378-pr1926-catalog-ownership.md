# 0428-378 · PR #1926 catalog ownership (redacted read-only report)

- **Lane:** w512-0428-378-catalogaudit (read-only)
- **Card:** 0428-378 (`t-20261201-pr1926-catalog-coordination-audit`)
- **Coordinator session:** 89ae9f85-b4f2-4044-81a0-54eb134c8d64
- **Audit time (UTC):** 2026-12-01 ~11:30–12:15.

Read-only; no edits, no worktree checkout, no test/build/CI trigger, no plan/PR mutation. All witnesses remote (gh + ls-remote) or `git show/diff --name-only` from already-local `baseharbor-plan`.

---

## Exact live PR/develop SHAs

- develop: `64a16557d2a1493a15acbb8dffb464866c2471ee`
- PR #1926 head: `158e1279be10967c8f50eaf7f0be8deba4691d4b` (single linear commit on develop; `merge-base == 64a16557d2`; is-ancestor develop→head = true)
- Integration SHA: `9c6771d1680452d76bc230a2181fa8abce959c56` (`refs/pull/1926/merge`)

PR heads: #1869 `467913b72f`, #1918 `bb65fbb4c9`, #1890 `6a0f494ce9`, #1891 `6ec80beeb5` (all OPEN on develop base).

## Terminal run/job evidence for the catalog failure

- **Run 46632962916** (`CI · PR #1926`, pull_request, head `158e1279be`, base `64a16557d2`, 2026-12-01T11:05:00Z).
- **Job 142592015506** `PR · Trusted Plan` → FAILURE; all downstream gates SKIPPED; Source format / Workflow policy SUCCESS.
- Error: `ValueError` @ `validate-pr-gate-coverage.py:184` `additive_candidate_coverage`: `uncataloged source change, no declared runtime gate owner: internal/runtime/repository_volume_inventory.go (id source.internal_runtime_repository_volume_inventory_go)` + remediation `add this source with its surfaces to scripts/pr-gate-coverage.json` with example `{"id": ..., "path": "internal/runtime/repository_volume_inventory.go", "surfaces": ["source.gate.atomic.docker.data.capabilities", "source.gate.atomic.podman.data.capabilities"]}`.

Other five-PR terminal failures: #1869 run 45875459257 / job 140101287421 → catalog rule for `internal/deployment/damaged_namespace_test.go`; #1890 run 46533406090 / job 142265284442 → `PR · Affected Go packages` malformed-validation-matrix; #1891 run 46534740754 / jobs 142257720839,142257720813 → `pr-candidate-advisory.py`.

## Rule + pre-existing vs introduced-by-candidate

- Rule: `runtime_unowned()` returns changed `cmd/`/`internal/` non-test Go paths (+`*_native/_integration/_acceptance`); `additive_candidate_coverage()` fails if a changed path has no catalog row.
- `repository_volume_inventory.go` already exists on develop (old substring heuristic) and has **no catalog row** on develop nor the additive base (6 other `internal/runtime/` rows exist, none for it).
- The candidate **modifies** `internal/runtime/repository_volume_inventory.go` → a changed path under the rule with no row → the trigger is **introduced by the candidate**; the missing row itself is **pre-existing** base gap. → PR-specific additive failure, not a runner race and not a pre-existing develop defect.

## Write ownership + exact overlap

- **#1926** = 0428-329 candidate (commit author `w508-0428-329-volheuristic`); 0428-329 card = `status=review`, owner `Luna (PO review)`, no active worker. #1926 touches 4 Go files, **not** `scripts/pr-gate-coverage.json`.
- All five PRs share **`scripts/pr-gate-coverage.json`**. Only #1926 changes an `internal/runtime/*` non-test source; it does not edit the coverage file.
- **#1869** both edits the coverage file **and removes** `source.internal_runtime_project_names_go` (`internal/runtime/project_names.go`) — a real `internal/runtime/` row removal. #1869's own CI fails for `internal/deployment/damaged_namespace_test.go`.
- #1918/#1890/#1891 add their own coverage rows/PR-only additions; no shared-row conflicting edits visible. Requester logins for #1869/#1918/#1890/#1891 = **UNKNOWN** (token cannot read; only verifiable author is #1926's commit author).

## One safe next action

1. **PO-scope / 0428-329 acceptance:** add the exact catalog row (id `source.internal_runtime_repository_volume_inventory_go`, path `internal/runtime/repository_volume_inventory.go`, surfaces `source.gate.atomic.docker.data.capabilities` + `source.gate.atomic.podman.data.capabilities`) to `scripts/pr-gate-coverage.json` on the #1926 head, then **re-run Hosted CI at exact head `158e1279be`** (coordinator/owner; this lane's token scope cannot `POST .../reruns` — 404). Accept only on green `PR · Trusted Plan` + full matrix at that SHA.
2. **Owner decision required before:** touching `scripts/pr-gate-coverage.json` from this lane's side at all (CI catalog = Owner scope), and **never** collapsing #1869's `project_names.go` row removal into #1926's edit — #1869 is a distinct PR's write-set on the shared coverage file.
3. #1890/#1891 are **not** catalog failures (matrix-defect / advisory.py failure) — triage under their own cards; their catalog rows are not what blocks them.

No implementation or CI action performed. Conflicts documented; UNKNOWN explicit; stopped before mutation.
