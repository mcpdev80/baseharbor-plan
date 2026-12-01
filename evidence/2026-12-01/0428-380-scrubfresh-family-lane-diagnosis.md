# w518-0428-380 · scrubfresh family lane diagnosis

- **Lane:** w518-0428-380-scrubfamily
- **Card:** t-20261201-pr-scrubfresh-family-lane-diagnosis (0428-380), priority high, release v0.4.28
- **Scope:** read-only (gh api/run/job, git ls-remote/show/diff --name-only, session roster, plan evidence)
- **Author:** worker w518, 2026-12-01 UTC
- **Evidence path (publish by Luna):** evidence/2026-12-01/0428-380-scrubfresh-family-lane-diagnosis.md

## 1. The three candidates — exact heads, branches, authors

All three PRs are **open, unmerged, owner-authored (mcpdev80), base = develop**.

| PR | Branch head (remote ref) | Head SHA | Commits | +/− | Changed files | Created (UTC) | merge_commit_sha |
|----|--------------------------|----------|---------|-----|---------------|---------------|------------------|
| #1911 | lane-0428-324-**rebuild** | `f2be7d04655465e4138250ee9988f95e62344e4e` | 1 | 269 / 5 | 7 | 2026-11-30T07:58:45 | `24b817a07ff912e5bc4ffa711d06c5ce9cf47ead` |
| #1907 | lane-0428-324-**scrubfresh** | `8224ac20f1cf5aa1c96048591f9e8c8bb4e9536a` | 2 | 395 / 9 | 8 | 2026-11-30T00:01:19 | `22cd4c34e904c6182ab2a492211542a3cdedb31d` |
| #1902 | lane-0428-324-**scrubstderr** | `59318e2ea3d1aa4c6f9c893e01f3b91eb3dd0570` | 2 | 4627 / 4362 | 7 | 2026-11-29T21:26:36 | `99308b75f31231df3a603332d2762133077f588b` |

- develop head witness: `64a16557d2a1493a15acbb8dffb464866c2471ee` (task expected `64a16557d2` ✓ exact).
- Branch refs `lane-0428-324-rebuild`, `lane-0428-324-scrubfresh`, `lane-0428-324-scrubstderr` all **exist as remote head refs** (confirmed via `git/refs/heads` listing); the deleted-head SHA witnesses are the PR heads above.
- Commit ancestry against develop:
  - #1911 `f2be7d046` → parent `5d7386ff…` = **develop tip** ⇒ **single clean rebuild directly off develop**.
  - #1907 `8224ac20f` → `de362d55c` → develop ⇒ 2 commits.
  - #1902 `59318e2ea` → `6daa98ae` → develop ⇒ 2 commits.
- All three `diverged` from develop (ahead by their own commits, not descendants of one another).

## 2. Commit / content identity — disjoint or duplicate?

All three implement the **same H-V45 F5 fix** (card 0428-324): `internal/apierror/scrub.go` `ScrubSecret` + route the five compose/stderr sites through it + zero the dev-password buffer on `cmd/baha/dev_access.go`. They are **overlapping duplicates, not disjoint work**:

- **#1902** (original, lane `lane-0428-324-scrubstderr`, ~w418/w419): the `+4403/-4362` blob is almost entirely a **pre-existing `scripts/pr-gate-coverage.json` reformat**, not scrub content — this is the *incorrect-identity* artifact the PR #1907 body references. `+4627/-4362` inflates it with a catalog noise block.
- **#1907** (lane `scrubfresh`, ~w424 rebuild, created 2026-11-30T00:01): clean 8-file scrub PR **and the first to register the four source files in `scripts/pr-gate-coverage.json`** (+56), i.e. the first to make the Go-unit CI path reachable. Its body states it **supersedes the incorrect-identity w419 work in #1902**.
- **#1911** (lane `rebuild`, created 2026-11-30T07:58): a **second independent clean rebuild directly off develop** — same 7 scrub files as #1907 but **no `scripts/pr-gate-coverage.json` change** (single commit off develop). Body restates the same routing note and marks catalog registration as "separate/reserved."

Conclusion: #1902 is the contaminated/historical duplicate (catalog noise + wrong lane identity). #1907 and #1911 are two near-identical scrub rebuilds; #1907 additionally carries the catalog registration that #1911 lacks.

## 3. Terminal Hosted run / job matrix

| PR | Run ID | Run number | Event | Conclusion | Key failing jobs |
|----|--------|-----------|-------|-----------|------------------|
| #1911 | **46377869340** | 8154 | pull_request | **failure** | `PR · Trusted Plan` = failure; every candidate gate (Go unit, Exact Candidate, Candidate workflow results, Candidate-added checks…) = **skipped** |
| #1907 | **46328647262** | 8147 | pull_request | **failure** | `PR · Candidate-added checks` = failure; `PR · Validation · ci-executor-tests` = failure; rest success/skipped |
| #1907 | 46331411280 | 8150 | workflow_dispatch | failure | `validate` = failure (rerun of same head) |
| #1907 | 46331396383 | 8149 | workflow_dispatch | **cancelled** | interrupted prior to result |
| #1902 | **46314334720** | 8132 | pull_request | **failure** | `PR · Affected Go packages` = failure; `PR · Candidate-added checks` = failure; `PR · Validation · ci-executor-tests` = failure |

**Failing-job evidence (verbatim from hosted logs):**

- **#1907 (46328647262) `PR · Validation · ci-executor-tests`** — `AssertionError: ValueError not raised` then `FAILED (failures=1)` in `test_pr_gate_coverage.CoverageCatalogTests.test_uncataloged_source_is_rejected_with_precise_next_action`. The gate expects the uncataloged-source run to raise `ValueError`; this candidate did not.
- **#1902 (46314334720) `PR · Affected Go packages`** — `##[error]Process completed with exit code 1`; `bootstrap trust-plane teardown: orphan adoption FAILED` markers (catalog noise / foreign-run failure surface).
- **#1911 (46377869340) `PR · Trusted Plan`** — `ValueError: uncataloged source change, no declared runtime gate owner: cmd/baha/dev_access.go … internal/apierror/scrub.go … internal/runtime/compose_command.go … internal/runtime/compose_files.go` — "add this source with its surfaces to scripts/pr-gate-coverage.json" → `##[error]Process completed with exit code 1`. **This is precisely the catalog-registration gap that #1911 lacks and #1907 added.**
- **#1911 `PR · Go unit / Exact Candidate / Candidate workflow results / Candidate-added checks` = skipped** — Trusted Plan (a gating PR gate) failed first, so downstream candidate gates were skipped, not run.

## 4. Ownership: which lane/session/worktree owns which PR

- All three heads authored by **owner `mcpdev80`** (owner-association OWNER on every PR); no external contributor author.
- Branch head identities are **disjoint** (three distinct remote head refs: `…-rebuild`, `…-scrubfresh`, `…-scrubstderr`). This is the correct structural property.
- The "#1907 supersedes #1902" claim is a **body-level assertion**, not proven by a closed/superseded state (both remain open). History/preceded-by pattern is: #1902 (w418/w419, contaminated) → #1907 (w424 rebuild) → #1911 (second rebuild, 2026-11-30T07:58, newest).
- **UNKNOWN:** exact Codeman session/worktree id per PR, and the live session→card mapping on the coordinator (read-only lane; not asserted from historical card fields, per card rule). No evidence of a prior lane having used the exact branch name `lane-0428-324-rebuild` in this session — that pattern (#1884/w405 dual-lane branch identity) was checked as a risk; the three branch identities here are disjoint, so no duplicate-identity collision is evident.

## 5. Recommendation (single bounded next action)

**Recommend: #1907 (PR #1907, head `8224ac20f`) is the current qualification candidate to carry forward; #1902 is the contaminated/historical duplicate to close/supersede; #1911 is an incomplete rebuild to close or carry only after catalog registration is added.**

Reasoning:
- #1902 fails on catalog noise (foreign RunID 8132, `+4403/-4362` blob) — historical/corrupted; close.
- #1911's only real failure is the **same uncataloged-source `ValueError`** that #1907 already fixed by registering the four source files. #1911 **does not** include the catalog registration (single clean rebuild), so on the current gate it cannot pass Go-unit/Candidate-added checks — it is not yet a complete candidate.
- #1907 already carries the catalog registration and its failure is a single `ValueError not raised` in `test_uncataloged_source_is_rejected_with_precise_next_action` plus a `ci-executor-tests` suite failure — both reproducible, targeted fixes, not a structural identity problem.

**Before carrying forward, two gate gaps must be closed (this is the actionable next action):**
1. Reproduce/resolve `test_pr_gate_coverage.CoverageCatalogTests.test_uncataloged_source_is_rejected_with_precise_next_action` ("ValueError not raised") and `ci-executor-tests` on #1907's head.
2. Confirm the four scrub source files are catalog-registered with their runtime surfaces in `scripts/pr-gate-coverage.json` (the file #1907 added +56 to) so the Go-unit CI path is selected.

**UNKNOWN (honest):** exact Codeman session/worktree per PR, and whether a distinct prior lane already owned the exact `lane-0428-324-rebuild` name (preceded-by pattern #1884/w405 checked as a risk; not evidenced here). No PR action taken; no rerun performed; no candidate altered.

## 6. Evidence witnesses
- PR heads via gh API + `git/refs/heads` remote witnesses (2026-12-01).
- Run IDs 46377869340 (#1911), 46328647262 / 46331411280 / 46331396383 (#1907), 46314334720 (#1902); job conclusions + verbatim failing-job log lines from hosted logs.
- develop head `64a16557d2a1493a15acbb8dffb464866c2471ee`.
- All read-only; no edits, checkouts, tests, CI triggers, PR actions, or Plan changes.

## Luna PO review — 2026-12-01

The worker recommendation to carry #1907 forward is rejected. It conflicts with the existing PO disposition in `tasks/t-20261125-hunt45-secret-hygiene-error-path.md` and the referenced 0428-351 decision: #1907 head `8224ac20f1cf5aa1c96048591f9e8c8bb4e9536a` is excluded as a contaminated historical candidate due to a foreign-author implementation commit and unauthorized catalog-only commit. It must not be qualified, reused, rewritten, cherry-picked, or closed by this diagnostic task.

#1911 remains the clean rebuild candidate at `f2be7d04655465e4138250ee9988f95e62344e4e`, but it is not dispatchable for qualification until the accepted 0428-351 catalog dependency lands and the card owner performs the documented normal develop merge plus exact rows. The new report's Hosted failures are useful fresh evidence; its conclusion that #1911 is merely an incomplete rebuild does not supersede the existing sequencing decision. #1902 remains historical/contaminated per the prior 0428-324 record. No PR state or 0428-324 scope/status was changed.

Current ownership/session/worktree mappings are UNKNOWN as the report states. Follow-up must refresh those facts before any qualification dispatch.
