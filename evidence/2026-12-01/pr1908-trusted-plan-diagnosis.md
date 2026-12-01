# PR #1908 Trusted-Plan gate diagnosis — read-only report

Card: `0428-390` (t-20261201-pr1908-trusted-plan-diagnosis) · lane `w548-0428-390-diag1908` · release v0.4.28
Execution: READ-ONLY. No repo/worktree mutation, no branch/PR/plan update, no test/build/CI dispatch/rerun, no PR comment/review, no subagent.
Authoritative source: `gh api graphql` against `mcpdev80/baseharbor` (heads, run/check states, step logs fetched live on 2026-12-01 ~22:20 UTC); `git grep`/`git fetch` against `origin/develop` in the product checkout; card contract from `origin/main` in `baseharbor-plan`.

## 1. PR #1908 verified state

| Field | Value |
| --- | --- |
| Title | `guard(0428-294): fail loudly on missing git and sudo prerequisites` |
| State / Mergeable | OPEN / MERGEABLE (mergeStateStatus `BEHIND`) |
| Head (verified) | `a0c3608fb94f52c7d472bb962f62c5e1098ca27f` (commit by `w426-0428-294-gitguards`) |
| Base branch | `develop` |
| Base head (verified) | `64a16557d2a1493a15acbb8dffb464866c2471ee` |
| Changed files (4) | `cmd/baha/dev_hosts.go`, `cmd/baha/dev_hosts_test.go`, `internal/development/pinned_git_archive.go`, `internal/development/pinned_git_archive_test.go` |
| Rollup | `FAILURE` |

Created 2026-11-30T00:19:21Z, updated 2026-11-30T15:46:36Z.

## 2. Run / check outcomes at exact head (terminal — 2026-11-30T00:19:xx UTC)

GitHub Actions workflow run `46328195859` (CI · PR #1908, `pull_request` event, attempt 1). One completed check suite with 20 check runs. Terminal outcomes:

| Check run (dbId) | Status | Conclusion |
| --- | --- | --- |
| Workflow policy (141551734328) | COMPLETED | SUCCESS |
| **PR · Trusted Plan (141551734500)** | **COMPLETED** | **FAILURE** |
| PR · Source format (141551734573) | COMPLETED | SUCCESS |
| validate (141551735311) | COMPLETED | SKIPPED |
| Release Source Preflight … | COMPLETED | SKIPPED |
| Targeted HA · podman … | COMPLETED | SKIPPED |
| PR · Draft source and routing … | COMPLETED | SKIPPED |
| (remaining 12 runs) | COMPLETED | SKIPPED (cascade from the Trusted Plan gate) |

All other runs were skipped because `PR · Trusted Plan` is an upstream gate for them.

## 3. Precise failing step + source evidence

`PR · Trusted Plan` (check run dbId 141551734500), **step 4 "Resolve exact immutable PR inputs using trusted base policy"** → FAILURE; steps 5–9 SKIPPED.

- Failed step: `Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1` (step 3 OK), then the trusted-plan resolver script exits 1.
- The run's annotation detail is empty (the trusted check lives behind the trusted-actor REST bucket; the user token's REST `check-runs`/`status` endpoints 404 here, and the GraphQL `CheckRun.annotations.rawDetails` + `summary` are null). No log text is retrievable without the trusted-actor bucket.
- Root cause reproduced from the develop catalog (read-only) at `origin/develop`: `scripts/pr-gate-coverage.json` contains **no `SOURCE` row** for either changed source:
  - `cmd/baha/dev_hosts.go` — not cataloged (no `source.cmd_baha_dev_hosts_*` id / surface anywhere in develop).
  - `internal/development/pinned_git_archive.go` — not cataloged.
  - The head itself (`a0c3608…`) also adds **no** row for either path (verified `git grep` of the head tree).

Matching production failure already in evidence, identical mechanism:
- `w480-366-eofmutproof-trusted-plan-joblog.txt` @ head `e66b58ce…` → `ValueError: uncataloged source change, no declared runtime gate owner: cmd/baha/trust.go … add this source with its surfaces to scripts/pr-gate-coverage.json`.
- `w515-330-destroyvocab/handoff-2026-12-01.md` (PR #1888, run 46250902398, head `c16b52dd60`) → `uncataloged source change … cmd/baha/control_plane_destroy.go … provider_change_consent.go …`.

So `PR · Trusted Plan` at head `a0c3608…` fails for the same reason: `cmd/baha/dev_hosts.go` is an uncataloged `cmd/baha/` runtime source with no declared runtime-gate owner, and the head does not self-register it. The resolver (per the `validate-pr-gate-coverage.py` path in evidence) raises on `uncovered_source` before any runtime gate is selected — hence the cascade skip of every downstream run.

## 4. Is this current or stale?

**CURRENT.** The failure is live at the exact PR #1908 head (`a0c3608…`), run 46328195859, `PR · Trusted Plan` dbId 141551734500, terminal FAILURE — fetched live today. It is reproducible from the current develop catalog (no `dev_hosts`/`pinned_git_archive` row on `origin/develop`), and is the same `uncataloged-source` class already documented for PRs #1888 and the #1904-era #1921 base. No new CI run was made.

## 5. Task 0428-294 / ownership finding

- 0428-294 owner = `w426-0428-294-gitguards` (commit author on `a0c3608…`), the git-guards lane. No live worktree/claim for that lane was read (this is read-only; missing sessions ≠ idle, per card acceptance).
- The two prior diagnoses (0428-388 overlap report, 0428-330 handoff) establish the governing rule: a card that adds new sources to `scripts/pr-gate-coverage.json` must land that coverage on **develop** before the trusted-plan check validates it. The fix is a **coverage-catalog** change (additive), not a product/`.github` change, and it must be coordinated on a common integration head with the git-guards lane and the planner side.

## 6. Recommended single bounded next action

**Additive develop-catalog fix owned by 0428-294 / w426-0428-294-gitguards (do not self-run CI):**

1. In `scripts/pr-gate-coverage.json`, add two additive `SOURCE` rows for the two new paths, bound to the *real* destroy-consent surfaces that the prior lanes reference as already-live (`source.gate.atomic.docker.data.capabilities` / `source.gate.atomic.podman.data.capabilities` for the dev-hosts path, plus the correct surfaces for `pinned_git_archive.go` once its runtime impact is confirmed) — i.e. same pattern as `source.cmd_baha_control_plane_destroy_go`.
2. The row(s) must be added to **develop** (or a develop hop carrying them), because the trusted-plan check reads `BASE_SHA` = develop; a lane-only branch that is not merged into develop leaves the catalog missing the source again.
3. Re-run `PR · Trusted Plan` **on the common integration candidate head** (one integration candidate per chain) to confirm `PR · Trusted Plan` passes; every downstream run was skipped on this PR because of this gate, so the fix must be validated end-to-end on that shared head, not on the PR branch alone.
4. Coordinate the write-set with the planner-side lane so the two shared-file writers (`scripts/pr-gate-plan.py` / `scripts/pr-gate-coverage.json`) do not clobber each other; no `.github` edit, no parallel pipeline, no blanket full-matrix PR test.

**Do NOT** (out of scope for this read-only card): edit source/tests/CI, dispatch/rerun CI, comment/review #1908, or claim/assign — report this to Flash so Luna defines the disposition.

## 7. Outstanding issues / UNKNOWN

- Exact failing step log text is UNKNOWN (trusted-actor REST bucket not reachable from this user token; GraphQL annotation/summary null). Confirmed only via the terminal FAILURE conclusion + the reproducible uncataloged-source catalog gap + two prior identical failures.
- Exact correct `surfaces` list for `internal/development/pinned_git_archive.go` is UNKNOWN until its runtime impact is classified; `cmd/baha/dev_hosts.go` surfaces follow the `cmd/baha/` convention already used in develop.
- No live 0428-294 worktree/claim read (read-only scope) — owner confirmed only by commit identity.
