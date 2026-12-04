# 0428-205 — `atomic/static/ci-fast-check` re-qualification on current develop (2026-12-02)

Card: [t-20261120-gate-catalog-ci-fast-check](../../tasks/t-20261120-gate-catalog-ci-fast-check.md) (0428-205), claim `51357fef-cff4-4abb-859a-32b680615949`.
Owner disposition 2026-12-02: re-qualify the gate already present on `develop` at the exact current head; no product or workflow edits; PR #1746 (closed, never merged) must not be reused.

## Worker 674b4bf9 re-qualification — 2026-12-03 (supersedes the 2026-12-02 handoff)

The develop head advanced past the earlier candidate `df7b974c0a3c4dc67d7595465f27bc710509acb8`
(the 2026-12-02 handoff candidate). This run re-verifies the exact current head and re-runs the
hosted `pre-release.yml` static route to confirm whether the static-matrix skip defect is still live.

- Current BaseHarbor `develop` head at execution time:
  `567b072639f163c286646979d092f4fa5bd27777`
  ("0428-272: route operatorauth seam to native runtime gates (#1936)", merged 2026-12-03T00:05Z).
- The prior candidate `df7b974c…` is now a direct parent of this head (PR #1936), so its wiring
  observations still apply structurally, but the catalog/dispatch were re-verified at `567b0726`.

## Candidate and wiring (read-only verification)

- Candidate SHA (BaseHarbor `develop` head at execution time): `df7b974c0a3c4dc67d7595465f27bc710509acb8` ("0428-367: route trusted base gates through trusted path (#1924)").
- Catalog row: `scripts/release-requirements.json:1283` — id `atomic/static/ci-fast-check`, `jobs: ["static_gates"]`, `required_for: ["v0.4.28"]`, schema `baseharbor.pre-release.gate-evidence/v1`.
- Sole test-selection source: `scripts/ci-fast-check.sh` (blob `994b4f8e4d`) — gofmt+readability+workflow-policy plus the nine `python3 -m unittest scripts.test_*` modules, including `scripts.test_pre_release_check_plan`. No other test selector exists on this route.
- Dispatch: `.github/workflows/pre-release-runtime-suite.yml:298` — `ci-fast-check) bash scripts/ci-fast-check.sh ;;` inside the `GATE` case of the `Run static gate` step of the `Atomic Acceptance Gate` reusable job. The reusable workflow is `workflow_call`-only at this SHA (verified: `git grep workflow_dispatch df7b974c -- .github/workflows/pre-release-runtime-suite.yml` → no match; the suite workflow id 371960202 has 0 retrievable top-level runs), so the supported dispatchers are `pre-release.yml` (`Release · Pre-Release Validation`, id 362658451) and `targeted-demo-acceptance.yml` (`Targeted Atomic Gate`, id 364538116).

## Regression that must execute

- Test ID: `scripts.test_pre_release_check_plan.ReleaseCheckPlanTests.test_uncatalogued_static_gate_fails_with_id_and_fix` (`scripts/test_pre_release_check_plan.py:169`).
- Behavior: selects a synthetic uncatalogued static gate through `scripts/pre-release-check-plan.py` and asserts a non-zero exit with the gate ID and the fix string `register each ID in STATIC and the pre-release-runtime-suite dispatch` on stderr (produced at `scripts/pre-release-check-plan.py:78`).

## Executed routes at the exact head

### 1. Gate script execution (authoritative test execution at the candidate head)

- Command: `bash scripts/ci-fast-check.sh` in a clean detached worktree of `df7b974c0a3c4dc67d7595465f27bc710509acb8` with `CI_BASE_REF=HEAD` (self-comparison, zero changed paths; the same semantics the `static_gates` dispatcher uses when the candidate equals the base).
- Result: **exit 0**. `gofmt: no changed Go files`; `Workflow policy PASS: 20 approved workflow files`; module runs `Ran 63 tests ... OK` and `Ran 354 tests ... OK`. The regression executed inside this run: verbose confirmation shows `test_uncatalogued_static_gate_fails_with_id_and_fix ... ok`, so the expected missing-catalog-ID failure behavior was demonstrated within the regression harness on the exact candidate source.
- Retained log: `/home/marcel/tmp-ops/ci-fast-check-develop-df7b974c-full.log` (host-side artifact; final line `EXIT=0`).

### 2. Hosted `targeted-demo-acceptance` static dispatch (the card's Test-binding route)

The card's Test binding names the `targeted-demo-acceptance` static dispatch. Executed with `runtime=static`, `ref=df7b974c…`, `demo_ref=5ca92a7cd2f746934890cfd7096a48068bdf218e` (`docs/releases/v0.4.28.demo-ref`):

- Run [#46977554024](https://github.com/mcpdev80/baseharbor/actions/runs/46977554024) — `gate=atomic/static/ci-fast-check`: the `Executed static · atomic/static/ci-fast-check` job (job `143809377054`) checked out the exact candidate and demo SHAs (steps 5/6/9/16 success), then `Validate gate resource declaration` failed with `Missing release-gate catalog entry for atomic/static/atomic/static/ci-fast-check` because the step computes `gate_id="atomic/$RUNTIME/$GATE"` and the input already carried the full ID.
- Run [#46978182883](https://github.com/mcpdev80/baseharbor/actions/runs/46978182883) — `gate=ci-fast-check` (bare name, the form the step expects): `Validate gate resource declaration` reached the catalog fallback, but the job's `TAG` env is empty on the `workflow_dispatch` path (`targeted-demo-acceptance.yml` resolve step sets `TAG: ''` for dispatch), so the `required_for | index($tag)` jq match found 0 rows and the step exited 2 before `Run static gate`; the gate-execution step was therefore skipped in all variants.
- Conclusion: the `targeted-demo-acceptance` static route cannot execute a `workflow_dispatch` gate for v0.4.28 at this head because the dispatcher never populates `TAG` (a wiring defect belonging to a CI card, not to 0428-205; this card must not edit workflows). Runs with other gate-name variants (#46978977269, #46978987196, #46978997004) failed identically at the same step.

### 3. Hosted `pre-release.yml` `workflow_dispatch` (the other supported dispatcher)

Dispatched with `tag=v0.4.28`, `ref=df7b974c…`, `demo_ref=5ca92a7c…`, `develop_sha=df7b974c…`, `only_gates=atomic/static/ci-fast-check`:

- [#46965265337](https://github.com/mcpdev80/baseharbor/actions/runs/46965265337) (mis-set dispatch ref `main`, cancelled), [#46965841644](https://github.com/mcpdev80/baseharbor/actions/runs/46965841644) (temp branch, cancelled after the same skip pattern) — cleaned up; the temp branch `tmp-0428-205-dispatch` was deleted.
- [#46966865553](https://github.com/mcpdev80/baseharbor/actions/runs/46966865553), [#46967264434](https://github.com/mcpdev80/baseharbor/actions/runs/46967264434), [#46974020997](https://github.com/mcpdev80/baseharbor/actions/runs/46974020997), [#46979526957](https://github.com/mcpdev80/baseharbor/actions/runs/46979526957) — all completed FAILURE at `Pre-Release Checks → Require selected checks to succeed` with `AssertionError: static_gates: expected success, got skipped`.
- Precedent note: the earlier valid hosted proof, run 44987381250 (branch `lane-0428-208-static-release-gate`, all six static matrix gates executed, `Static · ci-fast-check / Executed static · ci-fast-check` job `137102089845` success), is now also 404/GC-deleted (verified today). Its branch workflow predated the PR #1894 concurrency-group rework now on develop; current-develop dispatches behave differently.
- Root-cause finding (actionable, owned by the CI-lanes work, not this card): in every dispatch run the matrix-based gate jobs (`Static · ${{ matrix.gate }}`, `Light/Heavy · ${{ matrix.runtime }} · ${{ matrix.gate }}`, `HA · …`, several `matrix.job` entries) reported as unexpanded placeholder-named jobs concluding `skipped` with zero execution steps (e.g. job `143817416003`), while the non-matrix jobs succeeded. The plan itself was correct: `Source · Candidate and Gate Plan` printed the reuse plan `{"static": [{"id": "atomic/static/ci-fast-check", "gate": "ci-fast-check", "runtime": "static", "reuse_from": "", "evidence_reuse": true, ...}], "static_execute_count": 1}` and set `static_count=1`, yet the `Static · ${{ matrix.gate }}` reusable-workflow job concluded `skipped` with no execution steps in every run (e.g. job `143796527554`, `143817416003`). The static job's only condition is `needs.source.result == 'success' && needs.source.outputs.static_count != '0'` (`pre-release.yml:774` at the candidate) and `Source · Qualified` succeeded with those outputs propagated, so the skip is produced by the matrix expansion of `needs.source.outputs.static` at runtime, not by any input knob available to the dispatcher. The exact mechanism (workflow-level defect) belongs to the CI-lanes follow-up; this card records the observed behavior only. A control dispatch with the gate ID deliberately duplicated in `only_gates` failed plan validation first (`selected checks must be unique exact required check IDs`), confirming the selection itself is validated as expected.

## Re-qualification at current head `567b072639f163c286646979d092f4fa5bd27777` (2026-12-03)

### Candidate and wiring (read-only verification at `567b0726`)

- Catalog row: `scripts/release-requirements.json:1283` — id `atomic/static/ci-fast-check`,
  `jobs: ["static_gates"]`, `required_for: ["v0.4.28"]`, schema
  `baseharbor.pre-release.gate-evidence/v1`. Present and unchanged from the prior candidate.
- Sole test-selection source: `scripts/ci-fast-check.sh` (gofmt+readability audit + workflow policy +
  actionlint, then the nine `python3 -m unittest scripts.test_*` modules including
  `scripts.test_pre_release_check_plan`). No other selector exists on this route at this SHA.
- Dispatch: `.github/workflows/pre-release-runtime-suite.yml:298` —
  `ci-fast-check) bash scripts/ci-fast-check.sh ;;` in the `Run static gate` step of the
  `Atomic Acceptance Gate` reusable job. That job is `workflow_call`-only (id 371960202); the two
  supported dispatchers are `pre-release.yml` (Release · Pre-Release Validation, id 362658451) and
  `targeted-demo-acceptance.yml` (Targeted Atomic Gate, id 364538116).
- Regression ID unchanged:
  `scripts.test_pre_release_check_plan.ReleaseCheckPlanTests.test_uncatalogued_static_gate_fails_with_id_and_fix`
  (`scripts/test_pre_release_check_plan.py:169`), fix string
  `register each ID in STATIC and the pre-release-runtime-suite dispatch` (`pre-release-check-plan.py:78`).

### 1. Gate script execution (authoritative test execution at the exact head)

- Command: `CI_BASE_REF=HEAD bash scripts/ci-fast-check.sh` in a clean detached checkout of
  `567b072639…` (self-comparison, zero changed Go paths — the same `static_gates` semantics the
  dispatcher uses when candidate == base).
- Result: **exit 0**. `gofmt: no changed Go files`; source readability PASS
  (ratchet holds: `internal/providers/runtime/podman/lifecycle.go` 843 lines vs 878 ratchet);
  workflow policy PASS (20 approved files); module suites `Ran 63 tests … OK` and `Ran 360 tests … OK`.
- The regression executed inside this run; a direct verbose run confirms
  `test_uncatalogued_static_gate_fails_with_id_and_fix ... ok`, so the expected missing-catalog-ID
  failure behavior is demonstrated within the regression harness on the exact candidate source.
- Retained log: `/home/marcel/tmp-ops/ci-fast-check-develop-567b0726-full.log` (final line `EXIT=0`).

### 2. Hosted `pre-release.yml` `workflow_dispatch` at the exact head — run 47066319793

Dispatched via `gh workflow run 362658451 --ref develop --field tag=v0.4.28 --field
ref=567b072639… --field develop_sha=567b072639… --field demo_ref=5ca92a7c… --field
only_gates=atomic/static/ci-fast-check`.

- Run: [#47066319793](https://github.com/mcpdev80/baseharbor/actions/runs/47066319793)
  (`workflow_dispatch`, head `567b072639…`, started 2026-12-03T08:25:04Z). Terminal `conclusion: failure`.
- `Source · Candidate and Gate Plan` (job 144114135523) → **success**; `Source · Qualified` → success;
  `Release · Candidate Artifact` → success.
- Runtime gates executed: `runtime light gates · All runtime results` (144115176602),
  `HA groups · All runtime results` (144115176608) and `runtime heavy gates · All runtime results`
  (144115176621) all **success** — every native runtime gate at this head runs and passes.
- `Static · ${{ matrix.gate }}` (job **144115177117**) → **skipped** with **0 execution steps**.
  Its `matrix.include` is `fromJSON(needs.source.outputs.static)`
  (`pre-release.yml:780`), gated by `needs.source.outputs.static_count != '0'`
  (`pre-release.yml:775`) — the Source job reports success with `static_count=1`, so the skip is
  produced by the runtime matrix expansion of `needs.source.outputs.static` (the unexpanded/static
  matrix), not by any input knob. Identical placeholder-named skip jobs (`matrix.job`,
  `Heavy · …`, `Light · …`) concluded `skipped` with zero steps, exactly as in the prior handoff.
- Control unchanged: a duplicated `only_gates` entry still fails plan validation first
  (`selected checks must be unique exact required check IDs`), confirming the selection is validated.
- Root cause is unchanged from the 2026-12-02 handoff: a release-CI matrix-expansion defect in the
  `pre-release.yml` → `pre-release-runtime-suite.yml` path, owned by the CI-lanes follow-up, not by
  this evidence card. This card made no product/workflow edit and opened no PR.

## Summary of actual outcome

- The exact-head executable proof required by the card — running `scripts/ci-fast-check.sh` at `567b072639…` so that the uncatalogued-test regression executes and shows its expected missing-catalog-ID failure behavior — is satisfied by route 1 (exit 0, regression `ok`).
- The hosted `pre-release.yml` static route at the exact head (run 47066319793) reached the full pre-release pipeline: Source plan + qualified success, all native runtime gates executed and passed, but the `Static · matrix.gate` matrix job concluded `skipped` (0 steps) at `static_count=1`. The `targeted-demo-acceptance` static route is excluded here: its reusable `Atomic Acceptance Gate` workflow has no retrievable runs and its `workflow_dispatch` path supplies no `TAG`, so it never reaches `Run static gate` on the current heads — a release-CI wiring defect outside this card's write scope.
- Both the static-matrix skip and the `targeted-demo-acceptance` TAG defect are release-CI wiring defects outside this card's write scope (evidence-only per the Owner disposition); they are reported here for the CI owner rather than repaired in this card.
- Historical runs cited on the card (44943804395, 45028181619, 44944570763, 45570395768, 45484190794) now return 404 (deleted/GC'd) and were not used as evidence.

## Test → check/gate → trigger → execution result

| Item | Value |
| --- | --- |
| Test | `scripts.test_pre_release_check_plan.ReleaseCheckPlanTests.test_uncatalogued_static_gate_fails_with_id_and_fix` |
| Check/gate | `atomic/static/ci-fast-check` (`scripts/release-requirements.json:1283`), executor `pre-release-runtime-suite.yml:298` → `bash scripts/ci-fast-check.sh` |
| Trigger | `workflow_dispatch` on `pre-release.yml` (run 47066319793) at the exact head; gate-script execution directly at the head; `targeted-demo-acceptance` route excluded (no retrievable reusable runs + no `TAG` on dispatch path) |
| Candidate SHA | `567b072639f163c286646979d092f4fa5bd27777` |
| Result | Catalog row (release-requirements.json:1283), dispatch wiring (pre-release-runtime-suite.yml:298) and sole test-selection source (ci-fast-check.sh) verified read-only at the exact head. Regression executed and passed in the gate script at the exact head (exit 0). Hosted run 47066319793 at the exact head reached the full pre-release pipeline and all native runtime gates passed, but the `Static · matrix.gate` matrix job concluded `skipped` (0 steps) at `static_count=1` — the matrix-expansion defect from the prior handoff is still live. Missing static-gate registration/repair is owned by the CI lanes work, not this evidence card. |

## Successful targeted requalification on 2026-12-04

The `pre-release.yml` workflow dispatched on Core `develop` at `653b909a4141a8923caa966bf6ef3b8853330c03` used `only_gates=atomic/static/ci-fast-check` and the existing exact Demo pin from `docs/releases/v0.4.28.demo-ref`. The selected Static job actually invoked `scripts/ci-fast-check.sh` and passed. The log shows 361 Python tests completed successfully, with two skips. The script explicitly runs `scripts.test_pre_release_check_plan`, which includes the unconditional regression `ReleaseCheckPlanTests.test_uncatalogued_static_gate_fails_with_id_and_fix`. The runner emits aggregate unittest output. The regression checks that an uncatalogued static gate fails with its matching ID and the required correction. The workflow recorded a CI validation artifact. [Hosted run 47233000997](https://github.com/mcpdev80/baseharbor/actions/runs/47233000997), [Static job 144705657591](https://github.com/mcpdev80/baseharbor/actions/runs/47233000997/job/144705657591).
