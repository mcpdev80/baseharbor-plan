# 0428-386 · PR #1927 evidence-gap diagnosis

Read-only diagnosis for card `t-20261201-pr1927-evidence-gap-diagnosis`.
Owner: w544-0428-386-evidencegap · PR: mcpdev80/baseharbor#1927
Report date: 2026-12-01 · Evidence: GitHub Actions metadata, exact trusted-base planner outputs, CI workflow sources.

## 1. PR #1927 candidate

- PR #1927 "0428-287: route stuck-apply full reset through incomplete-inventory recovery"
- State: OPEN, non-draft, mergeable, clean. Branch `lane-0428-287-reset-w529`, base `develop`.
- Author: `mcpdev80` (repo owner id 22537373) — owner-authored, so `pr_candidate`/`candidate_remote_consent_*` auth gate by user id passes.
- Head SHA (this card's target): `70324d8ea3d151a08d9f69fd6c1d08fb600202e4`.
- PR base SHA: `64a16557d2a1493a15acbb8dffb464866c2471ee`.
- Files changed (base → head):
  - `cmd/baha/application_destroy_authorization.go` (+30/-0, source)
  - `cmd/baha/installation_reset_preservation_test.go` (+201/-0, test)
  - `cmd/baha/w287_destroy_after_failed_apply_test.go` (+169/-0, test)

## 2. Gap A — cancelled test-only run 46687180470 (run #8307)

- Run 46687180470 (run #8307), workflow "CI · PR #1927", head_branch `lane-0428-287-reset-w529`.
- HEAD SHA: `6893927fc4165f10ecc1914c274d91f705288f10` (a later commit than this card's head; 2 commits ahead of base on the branch).
- Event: `pull_request`, attempt 1, terminal `conclusion=cancelled`, `status=completed` (cancelled by a person at 16:30:17Z).
- Job graph: 37 jobs, all `status=completed`. **No job has `conclusion=failure` and no job has `conclusion=passed`.** The run produced no RED or GREEN test execution: every check was either skipped or cancelled mid-flight.
- Conclusion: run 46687180470 produced **zero usable evidence**. Cancellation is not a RED result; there is no completed test, test ID, or log to cite. Reporting it as RED would violate the task contract ("Do not describe cancellation as a RED result").

## 3. Gap B — exact-head run 46689498605 (run #8308) and the podman gate

- Run 46689498605 (run #8308), head SHA `70324d8ea3d...` (this card's exact head).
- Event `pull_request`, `conclusion=failure` (one shard failed: `PR · Go unit · cli-2`), `status=completed`.
- 37 jobs total. Jobs that matter:
  - `PR · Native gate plan` → success
  - `Targeted HA · podman` → **skipped**
  - `candidate_remote_consent_podman` → **skipped**
  - `candidate_remote_consent_docker` → skipped
  - `PR · Go unit · cli-2` → **failure** (the only failed job)

### 3.1 Why `Targeted HA · podman` and the `candidate_remote_consent_*` gates skipped

Source: `.github/workflows/ci.yml` (exact selectors):

- `targeted_ha_podman` (job "Targeted HA · podman"):
  `if: github.event_name == 'push' && startsWith(github.ref_name, 'runtime-validation/ha/') && (contains(github.ref_name, '/podman/') || contains(github.ref_name, '/both/'))`
  PR #1927 is a `pull_request` on `lane-*`, so `event_name != 'push'` and `ref_name` does not start with `runtime-validation/ha/`. **The selector cannot match a normal PR.** This job only runs on `runtime-validation/ha/*` pushes. It is structurally absent from all PR CI, not a per-PR skip.
- `candidate_remote_consent_podman` / `_docker` / `_same_pr_gate_contract`: gated by
  `if: ... needs.pr_plan.outputs.runtime_required == 'true' && ...` (see `pr_candidate` at ci.yml:1055 and the candidate-gate jobs). They run only when the trusted plan marks native runtime `required`. See 3.3.

### 3.2 Existing Hosted rootless-Podman evidence for the exact candidate

- No Hosted run qualifies the exact PR #1927 candidate with rootless Podman. The only Podman native acceptance path in this repo (`.github/workflows/podman-acceptance.yml`, job `podman-quadlet`, `if: github.event_name != 'push' || github.ref_name != 'develop'`) runs on non-develop pushes / `workflow_dispatch`, not on `lane-*` PR CI. Its native single-default / Keycloak jobs run only on `develop` pushes with a changed control-plane impact. No existing run records `native/podman/data-capabilities` or `native/podman/installation-destroy` for the PR #1927 candidate. Skipped/absent jobs count as no evidence (task acceptance).

### 3.3 Root cause: the trusted plan does not select a native Podman gate

The decision is deterministic and reproducible from the exact trusted base `64a16557d2`:

- Authoritative artifact (downloaded from run #8307, artifact `trusted-pr-plan` / `pr-plan.json`):
  - `coverage_status: resolved`, `broad_required: false`, `unresolved_coverage: []`
  - `selected_gates: ["atomic/docker/data-capabilities"]`
  - `package_validation_required: true`
  - `required_validation_checks`: cli-build, cli-gofmt, cli-package-tests, cli-vet, source-contracts
  - reasons: the two new test files route to `cli-package-tests`; the focused data-capabilities gate from `cmd/baha/application_destroy_authorization.go`.
- I reproduced the same classification with the exact trusted base files:
  - Coverage catalog (base `64a16557d2`) maps `cmd/baha/application_destroy_authorization.go` to component surface `source.gate.atomic.docker.data.capabilities` + `podman.data.capabilities`; both new test files map to the same focused surface.
  - `resolve_covered_gates` returns the single focused gate `atomic/docker/data-capabilities` (not `runtime_specific`).
  - `pr-native-gate-plan.py` `resolve_matrix` only includes gates whose runtime is `docker`/`podman` (native_checks). The focused gate `atomic/docker/data-capabilities` is **not** a native check, so the native matrix is empty → `required: false`.
  - `pr-selected-runtime-matrix.py` run against that plan: `runtime_include: [{id: atomic/docker/data-capabilities, runtime: docker, gate: data-capabilities}]`, `required: true`, but this is the *focused* runtime gate, not a Podman native acceptance.

Net: the trusted base treats `application_destroy_authorization.go` as a shared, runtime-neutral source change. It selects the **focused** `atomic/docker/data-capabilities` gate (which the CI runs via the runtime-selected focused gate), and it does **not** select the native `native/podman/data-capabilities` acceptance that 0428-287 requires. That is why `PR · Native · podman` never materializes and the focused data-capabilities gate is the only runtime gate — and why the run failed only on `cli-2` (a Go unit shard), not on podman.

## 4. What 0428-287 actually requires vs. what the PR produces

0428-287 (install-reset) needs **rootless-Podman** evidence for the destroy/recovery path — the native `native/podman/data-capabilities` gate, which per `ci-native-pr-gate.sh` runs `TestApplicationCapabilityLifecycleExistingCore` and `TestApplicationCapabilityLifecycleFootprintShowDigestConsent` under rootless Podman. The trusted base currently routes the destroy-source change only to the focused `atomic/docker/data-capabilities` gate, so the Podman native acceptance never runs. The two new test files route only to `cli-package-tests`.

## 5. Smallest conforming next action (execution left to a separate round)

The trusted base classification is the authority and it is deterministic; the smallest same-PR fix is a **coverage-catalog mapping change only**, not a source or workflow change:

- File: `scripts/pr-gate-coverage.json` (base `64a16557d2`), component row `source.cmd.baha.application_destroy_authorization_go` (`path: cmd/baha/application_destroy_authorization.go`).
- Add `source.gate.atomic.podman.data.capabilities` to that component's `surfaces` (currently only the docker surface is declared). A Podman-specific source surface with no Docker sibling keeps its Podman gate (per the planner's runtime substitution rule), so the focused→native resolver then selects `native/podman/data-capabilities` for this PR, which runs the required rootless-Podman acceptance.
- This does not broaden unrelated checks and does not add a new gate; it completes an existing catalog row to cover the Podman axis the destroy path already touches.
- Then a single PR #1927 push re-triggers CI; `PR · Native · podman` should appear with `native/podman/data-capabilities`, and `candidate_remote_consent_podman` becomes eligible. Leave that push/observation to a separately dispatched implementation/qualification round (this card is read-only).

## 6. Outstanding / open points for 0428-287

- Confirm the exact catalog edit (surface add vs. a `runtime_specific` flag) against the current trusted base at the time 0428-287 re-triggers; re-run `pr-native-gate-plan.py` locally to predict the matrix before dispatching.
- The `cli-2` failure in run #8308 at `70324d8ea3d` is unrelated to the podman gap; it must be resolved separately (Go unit shard) and does not close the podman evidence gap.
- No existing Hosted Podman run qualifies the exact candidate; the conforming path is the catalog edit + a fresh PR #1927 run, not reusing skipped/absent evidence.

## 7. Evidence index

- PR #1927: `https://github.com/mcpdev80/baseharbor/pull/1927` (head `70324d8ea3d`, base `64a16557d2`, owner `mcpdev80`).
- Run #8308 (exact head): `https://github.com/mcpdev80/baseharbor/actions/runs/46689498605` (conclusion failure, `PR · Go unit · cli-2` failed; `Targeted HA · podman` skipped, `candidate_remote_consent_podman` skipped).
- Run #8307 (cancelled): `https://github.com/mcpdev80/baseharbor/actions/runs/46687180470` (37 jobs, no pass/fail, cancelled 16:30:17Z).
- `pr-plan.json` (run #8307 artifact): `selected_gates=["atomic/docker/data-capabilities"]`, `coverage_status=resolved`, `broad_required=false`.
- Selectors: `.github/workflows/ci.yml` (jobs `targeted_ha_podman`, `pr_candidate`, candidate gates).
- Planner: `scripts/pr-native-gate-plan.py`, `scripts/pr-selected-runtime-matrix.py`, `scripts/validate-pr-gate-coverage.py`, `scripts/pr-gate-coverage.json` (base `64a16557d2`).
- Native gate: `ci-native-pr-gate.sh` (`native/podman/data-capabilities` → `TestApplicationCapabilityLifecycleExistingCore` + `FootprintShowDigestConsent` under rootless Podman).
