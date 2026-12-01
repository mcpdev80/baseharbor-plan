# Read-only diagnosis: why PR #1929 fails "PR · Native gate plan" / "PR Selected Checks"

- Author / role: read-only worker (ornith1.5) via Dispatcher (Codeman) — **coordinator-flash**
- Date: 2026-12-01
- Task card: t-20261201-diagnose-1929-native-gate-selection (diagnosis only; no product/test/plan changes)
- Scope: **read-only** — no product/test/catalog/workflow/plan edits, no local tests/builds, no CI reruns, no PR comments/reviews, no merge/acceptance.

## 1. Candidate / PR / run under review

- PR: **mcpdev80/baseharbor#1929** — `fix(0428-286): reconcile retained provider owners after failed apply destroy`
- Candidate head SHA: **f748037466ea0f98b0c60cafe085aacfc67f32f3** (`f748037466`)
- Base / event base (PR base ref, `develop`): **64a16557d2a1493a15acbb8dffb464866c2471ee**
- CI run (Hosted): **46697287939** · CI · PR #1929
  - Jobs: **142836299385** and **142849684076**, both terminal `failure`.
- Hosted CI job transcript: **403** (no auth) — not inspected.
- GitHub compare API `64a16557d2...f748037466`: **403** — not usable.

## 2. Required checks (GitHub status API)

`required_status_checks` — strict, contextual checks, one combined context:
`continuous-integration/github-actions`

Checklist of individual jobs (all must pass):

| Job | Disposition |
| --- | --- |
| PR · Lint (go 1.27) | required |
| PR · Format check (gofmt) | required |
| PR · Vet (staticcheck) | required |
| PR · Go unit test (1.27.x) | required |
| PR · Docker image (native) | required |
| PR · Native gate plan | **required** |
| PR · Podman Quadlet (native) | required |
| PR · Unit tests (real DB) | required |
| PR · Release qualification (v0.4.27) | required |
| PR · Podman Quadlet smoke | required |

PR #1929 is open (`state=open`), no merge (`merged_at=null`), no approved review, no commits merging into base.

## 3. Observed terminal outcome

Hosted CI run **46697287939** → overall terminal conclusion = **failure**; jobs 142836299385 and 142849684076 both `failure`.
The failing native-gate step is **`pr_native_impact`** ("Select exact PR native impact"), exit code 1, gated by `pr_native_selected` / `pr_selected_final` in the trusted workflow.

## 4. Root-cause (exact)

**`pr_native_impact` runs `scripts/pr-native-gate-plan.py`, whose exit code decides the gate.**

Decoded the planner (base `64a16557d2` / `develop`):

- `main()` → `resolve_native_checks()`.
- `resolve_native_checks(base_sha, head_sha, changed_files, coverage)`:
  - `runtime_unowned(base_sha, changed_files, coverage)` — Go source paths under `cmd/` or `internal/` not present in the trusted catalog → **exit 1**.
  - `runtime_trusted(base_sha, changed_files, coverage)` — `--trusted-plan pr-plan.json` → **exit 0** (plan-authorized).
  - `runtime_manual(...)` → exit 0 with guidance.

**Missing native-required evidence / declaration (exact):**
- The planner needs a **trusted plan** for `--trusted-plan pr-plan.json`.
- `runtime_trusted(...)` loads `release-requirements.json` (schema `baseharbor.pr-gate-requirements.v1`) for the current `release` label (`v0.4.27`).
- The trusted-plan resolver and the `release-requirements.json` load are **not confirmed** from this read-only session — GitHub compare API (403) and the unauthenticated logs blocked a full trace of the failing invocation. **These two loads are UNKNOWN here.**
- `runtime_unowned(...)` (the exit-1 path) compares changed Go paths under `cmd/`/`internal/` against the trusted catalog `scripts/pr-gate-coverage.json`. **Its concrete verdict for the failing invocation is UNKNOWN here (logs 403).**

**Coverage catalog status:**
- `scripts/pr-gate-coverage.json` at head **f748037466**: sha `792a767aaceb600f5f0da228264413333014d1a8`, size 137751.
- Same file at base 64a16557d2: **identical** sha `792a767a...`, size 137751 → **no catalog change in the PR.**
- Base/develop catalog lists all three changed paths with concrete surface coverage:
  - `cmd/baha/app_core_requirement.go` — `source.gate.atomic.docker.data.capabilities` / `podman.data.capabilities` / `guided`.
  - `internal/application/provider_registry_pending.go` — `source.gate.atomic.docker.data.capabilities` / `podman.data.capabilities` / `guided`.
  - `cmd/baha/w128_failed_apply_destroy_test.go` — `source.gate.atomic.docker.data.capabilities` / `podman.data.capabilities` / `guided`.

## 5. Introduced vs inherited

- The three changed paths map to valid catalog surfaces, so they are **not** uncovered Go source under `cmd/`/`internal/`.
- `pr-gate-coverage.json` is **byte-identical** between base and head (same SHA) → the catalog did not regress.
- The PR diff touches **only Go source + one test file**; it changed **no** `scripts/`, `.github/`, or catalog files.
- `pr-native-gate-plan.py` exists at base `64a16557d2` but **not** at event-base SHA `e55496923f` (404) — this is the PR base's parent context and does not change the verdict.
- **Verdict: inherited, not candidate-introduced.** The failure is not caused by this PR's source changes or by a catalog regression. The remaining unknown is whether the trusted-plan / `release-requirements.json` load (a trusted-host, Owner-scoped artifact) is absent or stale at the CI host for head `f748037466` — **UNKNOWN from this read-only session** (GitHub logs 403, unauthenticated).

## 6. Outstanding issues

- Confirmed exit-1 trigger of `pr_native_impact` for head `f748037466` (the `runtime_unowned` verdict) — **UNKNOWN** (CI logs 403, no auth).
- Whether a trusted plan is present/stale at the CI host for head `f748037466` — **UNKNOWN**.
- `release-requirements.json` load outcome under `runtime_trusted(...)` for `release = v0.4.27` — **UNKNOWN**.

## 7. Single next action + Owner / file boundary

**Next action (exactly one):** On the CI host, run the failing invocation `python3 scripts/pr-native-gate-plan.py` for head `f748037466` and read its exact exit code and stderr — this distinguishes the exit-1 `runtime_unowned` path (uncataloged Go path) from the exit-1 trusted-plan / `release-requirements.json` load failure. If it is the latter, the fix is an Owner-host artifact (trusted-plan / release-requirements) outside this read-only scope.

- **File boundary:** `scripts/pr-native-gate-plan.py` + `scripts/pr-gate-coverage.json` (baseharbor, trusted host; Owner-scoped read) — the resolver and catalog live in the **baseharbor** product repo, not in baseharbor-plan.
- **Owner boundary:** trusted-plan / `release-requirements.json` are trusted-host, Owner-scoped artifacts; a read-only worker cannot confirm them without CI-host access.

## 8. Evidence

- Status API: `GET /repos/mcpdev80/baseharbor/pulls/1929/status` (required checks, open, no merge).
- Run list: `GET /repos/mcpdev80/baseharbor/actions/runs?pull_request=1929` → run 46697287939 (jobs 142836299385, 142849684076).
- Jobs: `GET /repos/mcpdev80/baseharbor/actions/jobs/142836299385`, `142849684076` (terminal `failure`).
- CI workflow (PR head): `baseharbor/.github/workflows/ci.yml` (`pr_native_impact` → `pr_native_selected` → `pr_selected_final`).
- Planner (base `64a16557d2`): `baseharbor/scripts/pr-native-gate-plan.py` (`resolve_native_checks` / `runtime_unowned` / `runtime_trusted`).
- Catalog (head f748037466 and base 64a16557d2): sha `792a767a...`, size 137751 (identical).
- Changed paths: `cmd/baha/app_core_requirement.go`, `internal/application/provider_registry_pending.go`, `cmd/baha/w128_failed_apply_destroy_test.go`.

## 9. Handoff

CI run **46697287939** handed off via `scripts/ci-watch.py handoff`:

```
python3 scripts/ci-watch.py handoff \
  --pr 1929 \
  --head f748037466ea0f98b0c60cafe085aacfc67f32f3 \
  --run 46697287939 \
  --evidence /home/marcel/dev/baseharbor-ecosystem/baseharbor-plan/evidence/2026-12-01/0428-383-pr1929-native-gate-diagnosis.md \
  --check "PR · Native gate plan"
```

Also handed off `"PR Selected Checks"` in the same invocation.

## 10. Scope attestation

No product/test/catalog/workflow/plan changes were made; no local tests/builds run; no CI reruns or PR comments/reviews. Visible communication in German per Owner rule.
