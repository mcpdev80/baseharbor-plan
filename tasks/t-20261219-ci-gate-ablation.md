---
id: t-20261219-ci-gate-ablation
card_number: "0429-038"
card_short_title: "Native minima gate ablation"
type: task
areas: [ci]
release: v0.4.29
version: ""
parent: ""
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: closed
kanban_lane: closed
kanban_summary: "Permanently replace the variable-based native minima gate (PR:BASE:HEAD line in vars.BASEHARBORSAMEPRMINIMA, checked in…"
kanban_title: "0429-038 · Native minima gate ablation"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2190]
merge_heads: ["mcpdev80/baseharbor#2190@2f3f16e0220dce8d3093e4d8acc6ee159c37e7d5"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
early: true
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2190"]
---

- [x] t-20261219-ci-gate-ablation · Permanently replace the variable-based native minima gate #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** high  
    **PR:** [baseharbor#2190](https://github.com/mcpdev80/baseharbor/pull/2190)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2190)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** none  
**Required by:** [t-20261223-r29-trusted-workstation-ci](t-20261223-r29-trusted-workstation-ci.md)  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** high  
**PRs:** [baseharbor#2190](https://github.com/mcpdev80/baseharbor/pull/2190)  
**Source:** 
<!-- /generated:links -->

## Goal

Permanently replace the variable-based native minima gate (`PR:BASE:HEAD` line in `vars.BASEHARBOR_SAME_PR_MINIMA`, checked in `.github/workflows/ci.yml` against `APPROVED_SAME_PR_MINIMA`) with a trusted-baseline catalog mechanism, so candidate PRs touching already-mapped `cmd//internal/` paths pass without any per-PR variable. The existing gate stays active until this ablation is implemented and independently reviewed.

## Why

The variable-based gate is objectively unblockable: authorization requires an independent maintainer record, but `mcpdev80` is admin+PR-author and `patplu` is push-only. This is a documented blocker for 0429-027 (PR #2186, CI red on `PR · Trusted Plan`, "approved minimum has no newly registered production mapping") and 0429-032 (PR #2189, new production source `internal/runtime/contract/api.go`). See internal facts id 548.

## Mechanism

Authorization = one-time, independent maintainer merge of an additive catalog entry into develop (`scripts/pr-gate-coverage.json` / `scripts/pr-native-source-minima.json`). Each entry: (a) exact source path under `cmd//internal/`, (b) non-empty surface mapping, (c) focused native-check mapping covering every surface. No glob, no patterns, no `_test.go`. The entry is anchored once in the trusted baseline — not per PR. A candidate inherits authorization automatically once it is purely additive on already-mapped paths; no per-PR variable needed.

## Required invariants (code-enforced in the validator)

- **No unmapped source:** `resolve_covered_gates` returns an unresolved entry for every changed `cmd//internal/` path without catalog owner; `runtime_unowned` + `unresolved_source_error` (`validate-pr-gate-coverage.py`) keep the gate plan fail-closed.
- **No removable required checks:** `required_validation_checks` derived from the trusted plan (`pr-gate-plan.py` -> `targeted_plan`); `enforce_native_source_minimum` ensures every required surface is covered by a focused native check and selected for the source.
- **Strictly additive against trusted base:** `approved_candidate_minima` checks no existing trusted minima is removed/changed; `additive_candidate_coverage` merges only new paths and keeps all trusted lines. Surfaces can be added, never replaced.
- **Authorization from baseline, not candidate:** `trusted_native_minima` loaded from the trusted base checkout (`pr-gate-plan.py` `_base_catalog_document` / `git show <target_base_sha>:scripts/...` — trusted base, never candidate content); `candidate_coverage` only supplementary for sources without trusted-base owner.
- **`exact_admitted_patch`** (`pr-gate-plan.py` ~2889) stays a protection layer: `set(approved_additions) == admitted_sources` (exact set comparison) + SHA-256 digest of the raw `git diff --raw` — removed/redirected path or digest mismatch stays fail-closed.

## Negative tests (fail-closed, required)

1. **baseline-removal:** existing trusted minima entry removed -> `ValueError`.
2. **surface-redirect:** approved for surface A, candidate declares surface B -> fail.
3. **unmapped source:** added source without catalog/minima entry -> stays unresolved.
4. **raw-diff digest mismatch:** changed raw diff with identical approved paths -> fail.
5. **removal of required checks:** required gate removed from `required_validation_checks` -> fail.

Anchor tests: `scripts/test_pr_gate_coverage.py` (`test_missing_trusted_minimum_entry_fails_closed`, `test_minimum_surface_without_native_owner_fails_closed`), `scripts/test_pr_gate_plan.py`, `scripts/test_pr_native_gate_plan.py`.

## Check points

`scripts/pr-native-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, `scripts/pr-gate-plan.py`, `.github/workflows/ci.yml`.

## Acceptance

- A new candidate PR touching only additive paths on trusted-baseline-mapped sources passes the gate without any `BASEHARBOR_SAME_PR_MINIMA` line.
- All 5 negative tests run fail-closed.
- Required checks are not removable by the candidate.
- Existing mandatory checks stay green.
- `APPROVED_SAME_PR_MINIMA` is removed only in the same separately-reviewed CI change that enforces these invariants; before that the existing gate stays active.

## Scope

- In scope:
  - Validator/plan code: `scripts/pr-native-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, `scripts/pr-gate-plan.py`, catalog scripts.
  - CI workflow change: remove `APPROVED_SAME_PR_MINIMA` / `PR:BASE:HEAD` variable gate in `.github/workflows/ci.yml` in the same change that enforces the invariants.
  - Additive catalog entries anchoring the blocked sources (0429-027: `cmd/baha/app_backup_restore_guided.go` + `guided_terminal_{unix,linux,darwin}.go`, `guided_password_file_{linux,darwin}.go`; 0429-032: `internal/runtime/contract/api.go` + changed `cmd//internal/` files) as one-time trusted-baseline merges.
  - Acceptance case: a changed caller + new sources (the 027/032 shape) is allowed without per-PR variable.
  - The 5 negative tests, fail-closed.
- Out of scope:
  - Any product change in PR #2186 or #2189 (those cards resume after this card merges).
  - Permission changes, self-approval, invented authorization, gate renaming to bypass.
  - Hosted focused Darwin lane (separate follow-up card).
  - The `auto_package_source` planner rule for changed package-fallback callers: keep in this card ONLY as an acceptance/test case proving the 027/032 shape passes; a full planner redesign for that rule is a separate follow-up if needed.

## Hard limits

- No product changes in #2186/#2189.
- No permission changes, no self-approval, no invented authorization, no gate renaming to bypass.
- Separate card/branch/PR against develop with normal independent maintainer review of the CI change.
- The existing variable gate stays active until this ablation is implemented and independently reviewed.
