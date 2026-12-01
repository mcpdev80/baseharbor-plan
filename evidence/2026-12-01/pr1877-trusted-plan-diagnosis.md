# Read-only diagnosis — Trusted Plan / Selected Checks on PR #1877 and #1876

- Card: `0428-391` (t-20261201-pr1877-trusted-plan-diagnosis), release v0.4.28
- Owner: w553-0428-391-diag1877
- Kind: read-only (no tests, no builds, no CI dispatch/rerun, no PR/plan edits)
- Inspected: 2026-12-02, via `gh` REST + raw hosted-job logs. All PR states re-read live at inspection time.

## 1. Exact PR states (verified live, timestamped)

| PR | State | Base | Head ref | Head SHA | Merge status | Updated (UTC) |
| --- | --- | --- | --- | --- | --- | --- |
| #1877 | OPEN | develop | reissue-clean | `013fdfb82cf9dcab862aa430459bd880c0a806fd` | BEHIND | 2026-11-27T12:26:40Z |
| #1876 | OPEN | develop | lane-0428-307-ci-catalog | `98cb8a725ac78e56959ead4dd6b7757ebabde856` | BEHIND | 2026-11-27T12:12:10Z |
| #1875 (closed dup) | CLOSED | develop | w397-0428-307-idfallback | `254621f5655051d087d79fb7668b683dcfda5b93` | — | run 45993507477 = failure |

- Current `develop` head at inspection: `64a16557d2a1493a15acbb8dffb464866c2471ee`.
- Both candidate heads are **BEHIND** current develop (they predate `64a16557`). Both are still mergeable-per-GitHub (`mergeable: MERGEABLE`) but stale.

## 2. Changed paths

- #1877: `cmd/baha/app_workload.go`, `cmd/baha/app_workload_runtime_identity_fallback_test.go`, `scripts/pr-gate-coverage.json` (commit `013fdfb82` "ci(0428-307): catalog app_workload.go + fallback test for data-capabilities gate").
- #1876: `scripts/pr-gate-coverage.json` only (the develop-tip catalog registration).

## 3. Current hosted-run evidence (read only, no rerun)

### #1877 — run 45998693008 (completed, terminal FAILURE, 2026-11-27T12:26:47Z)
Job outcomes (run 45998693008):
- `PR · Native gate plan` = success
- `PR · Source format` = success
- `Workflow policy` = success
- **`PR · Trusted Plan` = FAILURE** (job 140504513707)
- **`PR Selected Checks` = FAILURE** (job 140504716881)
- All runtime/docker/podman/release/candidate gates = skipped.

#### 3.1 `PR · Trusted Plan` root cause (job 140504513707 log)
Trusted checkout base `ea5218d72e263f21e79853b679af50074dab8c25` (`fix(0428-288)…#1833`), head `013fdfb82`, `INTEGRATION_SHA 5cb07f4715`, `BASE_REF=develop`. The planner `scripts/pr-gate-plan.py` (line 1952) raised:

```
ValueError: invalid trusted PR gate coverage catalog: uncataloged source change,
no declared runtime gate owner: cmd/baha/app_workload.go
(id source.cmd_baha_app_workload_go): add this source with its surfaces to
scripts/pr-gate-coverage.json, e.g. {"id":"source.cmd_baha_app_workload_go",
"path":"cmd/baha/app_workload.go",
"surfaces":["source.gate.atomic.docker.data.capabilities",
"source.gate.atomic.podman.data.capabilities"]};
cmd/baha/app_workload_runtime_identity_fallback_test.go …
```

The trusted planner reads `scripts/pr-gate-coverage.json` from the **develop tip**
(`effective_base` = `ea5218d7`). That catalog does not declare `app_workload.go` or
the new fallback test, so the planner fails closed.

#### 3.2 `PR Selected Checks` root cause (job 140504716881 log)
Step failed:
```
REJECT: Go test selection missing or invalid
env: UNIT_SCOPE: <empty>   UNIT_RESULT: skipped
```
`UNIT_SCOPE` is **empty** because the parent `PR · Trusted Plan` job errored before it
could emit the `pr_unit_shards` matrix (the planner never reached matrix production).
So this FAILURE is a **cascade** of the trusted-plan failure, not an independent defect:
no unit scope was produced → the missing-value guard rejects. Native selection was
`NATIVE_SELECTION=success` / `NATIVE_REQUIRED=false` / `NATIVE_RESULT=skipped` — that
gate alone would have passed; it is the missing `UNIT_SCOPE` that rejects.

### #1876 — run 45996668742 (SUCCESS, 2026-11-27T12:12:12Z) and 45993371732 (SUCCESS)
Branch `lane-0428-307-ci-catalog` (head `98cb8a725`). Both terminal **success**. #1876
only edits the develop-tip catalog and does not itself trip the trusted-plan owner
validation (its own push base already contains a complete catalog), so no failure here.

## 4. Source-coverage proof (read only)

- `scripts/pr-gate-coverage.json` at **#1877 head `013fdfb82`** DOES register both changed sources:
  - `{"id":"source.cmd.baha.app.workload.go","path":"cmd/baha/app_workload.go","surfaces":["source.gate.atomic.docker.data.capabilities","source.gate.atomic.podman.data.capabilities"]}`
  - `{"id":"source.cmd_baha_app_workload_runtime_identity_fallback_test_go","path":"cmd/baha/app_workload_runtime_identity_fallback_test.go","surfaces":["source.gate.atomic.docker.data.capabilities","source.gate.atomic.podman.data.capabilities"]}`
- `scripts/pr-gate-coverage.json` at **develop tip `ea5218d7`** does NOT contain either (diff `ea5218d7..013fdfb82` adds exactly the two source rows).
- Therefore the candidate-side catalog fix is correct and minimal; the only missing link is that #1876 (the catalog PR) is not yet merged into develop, so the trusted-base catalog still lacks the registration.

## 5. Overlap with 0428-388

- 0428-388 (`t-20261201-trusted-candidate-source-coverage`, "same-PR source coverage") is **planned / unassigned**, waiting on prerequisites `hunt37-cross-perm-dup` + `hunt47-version-gate-error-surface`.
- Its goal: fix the trusted PR planner so a PR can register a precise gate mapping for a changed source **in the same PR**, without a separate baseline catalog PR. Scope: `scripts/pr-gate-plan.py`, `scripts/test_pr_gate_plan.py`, `scripts/test_pr_gate_coverage.py`. It explicitly does **not** fix a develop-catalog gap; it changes the planner to admit same-PR candidate coverage and fail closed on unmatched/ghost rows.
- **Overlap analysis:**
  - #1877's failure is **exactly** a "candidate added coverage that the trusted base catalog does not declare" situation — the forward-registered source case 0428-388 is designed to admit. If 0428-388 lands, #1877 would likely pass `PR · Trusted Plan` on its current head without needing #1876 merged.
  - **BUT** 0428-388's acceptance is pinned to proving the path on the **#1860 recovery-manifest** source mapping (`internal/applicationbackup/recovery_manifest_workload_test.go`), and its card requires a **common-head integration reservation** because #1904 and #1901 also edit `scripts/pr-gate-plan.py`. So 0428-388 does **not** resolve #1877 on its own today; it is the owning path, not a current merge.
  - No write-set conflict with this read-only diagnosis. #1876 and #1877 are not listed as 0428-388 dependencies (only #1860 is); 0428-388 is currently **unassigned** (no active owner session to infer from).
- **Does 0428-388 change the follow-up decision?** It identifies the correct durable fix (same-PR coverage) and confirms the failure is a **forward-registered source case**, not a security/gate-weakening issue. It does **not** by itself make #1877 green today.

## 6. Are the failures current/reproducible from existing evidence?

- Yes. The failure is structural and unchanged since 2026-11-27: the trusted-base catalog (develop tip) lacks the `app_workload.*` registration, and #1876 has not been merged since. Heads `013fdfb82` / `98cb8a725`, base `ea5218d7`, develop `64a16557` are all confirmed against live GitHub.
- No new reruns were run (read-only). The evidence is self-contained: run/job IDs, exact ValueError text, and the exact `REJECT: Go test selection missing or invalid` step with empty `UNIT_SCOPE`.

## 7. Active owners / write-set overlap

- 0428-388: unassigned / waiting; planner write-set shared with open #1904 and #1901.
- #1877: product owner hunt37 (runtime-identity fallback, `w397-0428-307-idfallback`); catalog owner #1876 (`w397` / lane-0428-307).
- No conflicting active worker sessions on this read-only diagnosis. This card touches no product, CI, or Plan files.

## 8. Recommended next action (exactly one, bounded)

**Recommended: HOLD on #1877/#1876 merge now; let 0428-388 be the owning durable fix, and re-check the two PRs only after 0428-388 is accepted+merged (then re-run CI on the existing exact heads `013fdfb82`/#1877 and `98cb8a725`/#1876).**

Rationale:
- The failures are not product defects and not security issues; both candidate-side artifacts are already correct (verified by exact-blob/catalog diff). Re-running CI now against the unchanged develop catalog would fail identically (same ValueError, same empty `UNIT_SCOPE`).
- Merging #1876 alone into develop would fix #1877 today, but #1876 is still **after Codex review** (per hunt37 evidence) and both PRs are intentionally held; forcing either now would bypass that review and is out of scope for a read-only card.
- 0428-388 is the scoped, same-PR coverage fix that admits this exact forward-registered-source case. It is the responsible choke point; #1860 is its documented proof target.

**One bounded alternative if Luna wants a same-day green without waiting on 0428-388:** merge #1876 (the catalog) after its pending Codex review clears, then re-run CI on #1877 head `013fdfb82`. This is a coordinator/owner merge action, not a worker action, and reuses the identical exact head — no new implementation.

## 9. Exact future write-set (if an implementation round runs)

- To fix #1877 durably: `0428-388` → `scripts/pr-gate-plan.py`, `scripts/test_pr_gate_plan.py`, `scripts/test_pr_gate_coverage.py` (common-head reservation with #1904/#1901).
- To fix #1877 quickly (if chosen): merge #1876 `lane-0428-307-ci-catalog` → develop (post-review), then re-run CI on `013fdfb82`.
- Do NOT edit: PR metadata, Plan cards, CI workflow files, or re-dispatch/rerun CI during this read-only card.
