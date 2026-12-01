# PR #1904 Trusted-Plan overlap diagnosis — read-only report

Card: `0428-389` · lane `w547-0428-389-overlapdiag` · release v0.4.28
Execution: READ-ONLY. No repo/worktree mutation, no branch/PR update, no test/build/CI, no subagent.
Authoritative verification: `gh api` against `mcpdev80/baseharbor` (heads fetched live), `git show`/`git grep`/`git ls-tree` against `origin/develop` in the product checkout, card contracts from `origin/main` in `baseharbor-plan`.

## 1. Verified heads and current base

| PR | Title | Head (verified) | Base | State | Mergeable |
| --- | --- | --- | --- | --- | --- |
| #1904 | app: reject cross-permission duplicate workload component (0428-308, H-V37-A) | `7f134b56affe39254947c481f7fea3187267ee90` | develop | OPEN | MERGEABLE |
| #1901 | fix(r28): name version-gate direction (0428-351) | `08510d6bc1efaf4a5d15748ef440088e16aeeb64` | develop | OPEN | MERGEABLE |
| #1860 | test(0428-312): assert workload volumes in recovery manifest (H-V39/F4) | `057ce8c55416f8970a40e88af3dbaf7115ec26ec` | develop | OPEN | MERGEABLE |

Current base on both sides: `develop`. Confirmed via `gh api …/pulls/N --json baseRefName` (all `develop`) and product `origin/develop`.

## 2. File-ownership / overlap matrix (file × PR)

Files relevant to the trusted-plan / selected-checks mechanism:

| File | #1904 | #1901 | #1860 | #0428-388 (367 contract) |
| --- | :-: | :-: | :-: | :-: |
| `scripts/pr-gate-plan.py` | **✓** | **✓** | — | owned (candidate side) |
| `scripts/pr-native-gate-plan.py` | **✓** | — | — | — |
| `.github/workflows/ci.yml` | **✓** | — | — | — |
| `scripts/pr-gate-coverage.json` | — | **✓** | **✓** | shared catalog (read authority) |
| `scripts/test_pr_gate_plan.py` | — | **✓** | — | — |
| `scripts/test_pr_gate_coverage.py` | **✓** | — | — | — |
| `scripts/validate-pr-gate-coverage.py` | **✓** | — | — | — |
| `scripts/pr-candidate-gate-dispatch.py` | — | — | — | **owned** |
| `scripts/pr-candidate-advisory.py` | — | — | — | **owned** |
| `scripts/test_pr_candidate_advisory.py` | **✓** | — | — | **owned** |
| `scripts/pr-candidate-gate-checks.json` | **✓** | — | — | owned (candidate) |

**Core overlap:** `scripts/pr-gate-plan.py` is edited by **both #1904 and #1901** — the single most-critical shared file. `scripts/pr-gate-coverage.json` is edited by **both #1860 and #1901** (additive catalog rows).

## 3. What each PR changes (functional summary)

### #1904 — Trusted-Plan source-authority hardening (planner side)
`scripts/pr-gate-plan.py`:
- Introduces an **additive trusted package-fallback** in `plan()`: `auto_package_source()` + `trusted_base_has_package_tests()` + `has_generic_planner_route()`. New/changed ordinary Go product sources (`cmd/`, or an already-tested `internal/` package) route to a new `trusted_package_fallback_sources` list *only* when they pass the generic planner catch-alls (`unresolved` / `cli-unresolved-runtime-impact`). **It never overrides a catalog row or path-specific rule.**
- Restricts candidate additions: `candidate_sources = [p for p in source_unowned if p in catalog_paths]` — a candidate can only offer routes for sources with **no trusted-base owner**; it cannot extend/replace catalog-assigned surfaces.
- Adds **ghost-row detection**: `_candidate_tree_paths()` verifies a still-live `SOURCE` catalog row actually exists on the exact `head_sha`; a deleted row is exempted. Base catalog (`target_base_sha`) is the authority, never the working-tree catalog.
- Adds an `internal/application/manifest_validation.go` + `runtime_identity_workload_test.go` explicit classifier branch (application-policy check, no Docker/Podman lifecycle).
`scripts/pr-native-gate-plan.py`: **new `--trusted-plan` mode**. The native planner now consumes the *same-run* trusted main planner's `trusted_package_fallback_sources`, validated against exact `target_base_sha`/`head_sha`/`integration_sha` and `coverage_status == resolved` + `broad_required is False` + `package_validation_required`. Unknown/stale plans **fail closed**; candidate coverage cannot populate this set.
`.github/workflows/ci.yml`: wires `--trusted-plan` into `select` job (downloads `trusted-pr-plan` artifact, passes base/head/integration SHAs), dedupes `ci-policy` from the parallel validation matrix, adds `candidate_remote_consent_{docker,podman}` jobs.
`scripts/test_pr_candidate_advisory.py`: new coverage for new-gate-on-manifest-execute, broker-build-identity, and remote-consent setup-contract assertions.

### #1901 — Version-gate direction routing (planner side)
`scripts/pr-gate-plan.py`: path-specific `require()` branches for `internal/capability/registry.go` (single-file → unresolved; full candidate → data-capabilities), `internal/application/{backup_metadata,recovery_metadata,update_metadata}.go` → data-capabilities, test-only `internal/application/provider_registry_test.go` → data-capabilities, and `internal/runtimeresourceapi/handler.go` → lifecycle + data-capabilities. **Path-exact, not directory-wide.**
`scripts/pr-gate-coverage.json`: adds explicit catalog rows for the above production + test sources (data.capabilities / lifecycle surfaces), plus a few cross-cutting rows.
`scripts/test_pr_gate_plan.py`: regression cases asserting each new route resolves and that the application catch-all stays fail-closed.

### #1860 — The candidate-side failure under test (the whole point of this card)
`scripts/pr-gate-coverage.json` only: adds one missing `SOURCE` row:
```
"id": "source.internal_applicationbackup_recovery_manifest_workload_test_go",
"path": "internal/applicationbackup/recovery_manifest_workload_test.go",
"surfaces": ["source.gate.atomic.docker.data.capabilities",
             "source.gate.atomic.podman.data.capabilities"]
```
`internal/applicationbackup/recovery_manifest_workload_test.go` **does not exist on develop** (confirmed via `git ls-tree origin/develop`), and no such row exists on develop (the only `applicationbackup` row on develop is `identity_regression_test.go`). This is a **forward-registered** candidate source: the new test file lives only in #1860's head; its catalog row is absent on develop.

## 4. Key finding: does the `PR · Trusted Plan` invocation pass candidate coverage for #1860?

**No — the current `PR · Trusted Plan` invocation cannot pass #1860 as-is, and #1860 is the PR that fixes exactly that.**

- The `plan()`/`resolve_covered_gates()` logic requires every changed source to have a catalog `SOURCE` owner. #1860's new test file has **no owner on develop** (forward-registered, absent on base).
- Neither #1901 nor #1904 adds the `source.internal_applicationbackup_recovery_manifest_workload_test_go` row (confirmed by grepping both coverage.json patches — 0 matches).
- #1901's coverage additions are entirely different paths (version-gate metadata/registry), and #1904's package-fallback is planner-only and does not write catalog rows.
- Therefore **the missing catalog row is uniquely #1860's contribution.** #1860 is not a symptom of a broken invocation — it is the candidate-side row that *completes* the coverage the trusted-plan mechanism requires. It cannot be satisfied by #1904 or #1901 without either (a) folding the single row into another PR, or (b) a follow-up PR.

## 5. Gate-protection assessment under each plausible fix (fail-closed check)

The invariant to protect (367 contract + AGENTS.md): a **trusted-base selected gate must remain required and routed under every plausible fix**; candidate declarations are additive only; a candidate must not relabel trusted gates.

| Fix option | Effect on trusted-base gates | Fail-closed verdict |
| --- | --- | --- |
| **A) #1860 alone (adds its one row, no planner edits)** | No planner behaviour changes. The new row is a *new* candidate source row for a brand-new test file; it does not touch any existing trusted row. Trusted gates unaffected. | Safe. This is purely additive catalog content; the trusted base catalog on develop is unchanged. |
| **B) Fold the row into another PR** | The row must still land in `pr-gate-coverage.json` only; same additive property. | Safe *if* the row is copied verbatim (id, path, both surfaces). Risk: a merge-order or rebase conflict on the JSON array. |
| **C) #1904's ghost-detection on #1860's row** | #1904 adds `_candidate_tree_paths()`: a still-live row whose declared file is absent on the *base* (`target_base_sha`) **fails loud**. #1860's row names a file absent on develop → **without #1860 also adding the file, #1904's guard would reject the row.** With #1860 present (file + row in same head) the presence check passes. | #1904's guard is correctly fail-closed for ghost rows, but it makes the two changes **logically dependent**: the forward-registered row must be accompanied by the forward-registered file in the *same* head, or the trusted-plan check aborts. This is the exact conflict to surface. |
| **D) #1901's coverage additions merged with #1860** | #1901 rows are distinct paths; additive. No trusted gate overwritten. | Safe (additive), but still does not provide #1860's missing row. |

**Bottom line on gate protection:** every option is additive and preserves the trusted base under fail-closed semantics. The **only** genuine risk is #5/C: **#1904 introduces a hard presence requirement for catalog `SOURCE` rows** (`_candidate_tree_paths` / ghost-detection). A forward-registered candidate row that is *not* accompanied by the file in the same head will now abort the trusted-plan check. #1860 satisfies this only because it carries both the file and the row together.

## 6. Constrained next action for 0428-388 (planner fix)

0428-388 is the **planner fix** that makes #1860 dispatch cleanly. Keep the write-set **exclusively** in the trusted-plan planner mechanism and **do not touch** 367's candidate-side files.

### Safe to edit (overlaps #1904/#1901 territory, needs care)
- `scripts/pr-gate-plan.py` — the trusted-plan planner. **This is the one shared file with both #1904 and #1901.** Any change here must re-run and pass `scripts/test_pr_gate_plan.py` and `scripts/test_pr_gate_coverage.py`.
- `scripts/test_pr_gate_plan.py`, `scripts/test_pr_gate_coverage.py` — regression tests for the planner.
- `.github/workflows/ci.yml` — only if the fix requires a trusted-plan job; coordinate so it stays additive to #1904's `--trusted-plan` wiring.

### Do NOT edit (367-owned candidate side — out of 388's lane)
- `scripts/pr-candidate-gate-dispatch.py`, `scripts/pr-candidate-advisory.py`, `scripts/test_pr_candidate_advisory.py`, `scripts/pr-candidate-gate-checks.json`.

### Coverage catalog
- `scripts/pr-gate-coverage.json` is a **shared read-authority**: a candidate must not relabel trusted gates. 388 may add rows only as additive forward-registration; it must never subtract/rewrite an existing trusted row. This is the file #1860 and #1901 both edit additively.

### Recommended disposition for 388
- **Do not drop.** It is not redundant: with #1904's new presence/ghost gate, a forward-registered candidate source like #1860's now *needs* an explicit planner-side resolution path (or a documented, tested exception for same-PR forward registration) so the trusted-plan check neither fails-loud on the missing base file nor silently passes.
- **Narrow scope:** 388 should implement exactly the minimal trusted-planner rule that (a) allows a `SOURCE` row whose file is present in the *same candidate head* (forward-registration) to resolve via its declared surfaces, and (b) keeps the fail-loud abort for genuine ghost rows (row present, file absent on both base and candidate head). Reuse #1904's `_candidate_tree_paths` semantics as the correctness bar — do not diverge from it.
- **Dependency/ordering:** keep the chain `… → #1860` intact. 388's planner rule should be validated *together* with #1860's file+row so the ghost-detection passes end-to-end. Coordinate the shared `scripts/pr-gate-plan.py` write-set with #1904's lane (#308) so the two trusted-planner PRs do not clobber each other; they must be integrated on a common head, not merged into divergent branches.
- **Conflicts to surface to Flash:** `scripts/pr-gate-plan.py` (shared with #1904 and #1901) is the single point of contention. If #1904's `--trusted-plan` presence gate is already live on the integration head, 388's row must satisfy it (file present in same head) — otherwise 388 must add the tested forward-registration exception.

## 7. Outstanding issues
- Exact CI run/check IDs for the current #1904/#1901/#1860 trusted-plan execution were **not** fetched (this card is read-only diagnosis per mission; no CI dispatch was run). The next owner should record the terminal run IDs for `Plan · Trusted Plan` / `PR Selected Checks` on each head when 388 is implemented.
- Verify integration order of the three shared-file PRs (#1904 planner, #1901 planner, #1860 coverage) against the current develop HEAD before any merge — all three are additive but converge on `scripts/pr-gate-plan.py` / `scripts/pr-gate-coverage.json`.


## Luna supplement — current remote and hosted-run evidence (2026-12-01)

Read-only GitHub connector refresh confirmed the same open PR heads and `develop` base branch:

| PR | Head | PR base SHA | Latest PR workflow run | Relevant terminal jobs |
| --- | --- | --- | --- | --- |
| #1904 | `7f134b56affe39254947c481f7fea3187267ee90` | `5d7386ffed4531afe264a4195271cd19f9c5cb73` | [46751458546](https://github.com/mcpdev80/baseharbor/actions/runs/46751458546) | `PR · Trusted Plan` success (143015425030); `PR · Native gate plan` failure (143015579526), step `Select exact PR native impact` |
| #1901 | `08510d6bc1efaf4a5d15748ef440088e16aeeb64` | `0ffd4312204f1ad9044a91b6aa786f37b8434859` | [46508881423](https://github.com/mcpdev80/baseharbor/actions/runs/46508881423) | `PR · Native gate plan` failure (142178983052), step `Select exact PR native impact`; `PR · Candidate-added checks` failure (142178983161), step `Execute additive checks on the integration candidate` |
| #1860 | `057ce8c55416f8970a40e88af3dbaf7115ec26ec` | `ea5218d72e263f21e79853b679af50074dab8c25` | [45934371723](https://github.com/mcpdev80/baseharbor/actions/runs/45934371723) | `PR · Trusted Plan` failure (140294078507), step `Resolve exact immutable PR inputs using trusted base policy`; `PR Selected Checks` failure (140294213409), step `Require complete selected Go shard coverage` |

Current remote `develop` is `64a16557d2a1493a15acbb8dffb464866c2471ee`; the three candidates are based on earlier develop SHAs and remain open. No run was dispatched. This supplements the worker report's run-ID gap; it does not change the read-only disposition or authorize integration/merge.
