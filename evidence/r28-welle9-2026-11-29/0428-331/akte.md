# 0428-331 · Ambient os.Setenv leaks (t-20261125-hunt-v51-ambient-test-env-leak)

Lane: w410-0428-331-envleak. Repo: mcpdev80/baseharbor. PR: https://github.com/mcpdev80/baseharbor/pull/1892 (base develop). Final head: 5fef06ae7d1fc73f574c6aac1873f5b53516dcda.

## PLAN

1. Verified claim gate: CLAIM_READY posted to Flash (handoff 37); explicit Flash GO received; published plan card at baseharbor-plan origin/main 269252967 verified independently as kanban_status=active, owner=w410-0428-331-envleak, blocker empty (git show origin/main:tasks/... + scripts/plan.py show).
2. Verified dependency t-20261017-release-0-4-27-updates state=accepted (scripts/plan.py show).
3. Verified no candidate existed: `git ls-remote` shows no refs for hunt-v51/0428-192/0428-331; develop head 6944e8761af6f07b801f55e39bb9a5409226c10b. Created NEW branch lane-0428-331-envleak from origin/develop in the isolated worktree /tmp/opencode/w410-0428-331-envleak-wt/product (first git action `git remote -v`; only the github.com/mcpdev80 remote used; old lane name not revived).
4. Added the audit gate TestCMDBahaTestFilesRestoreEveryRawSetenv in cmd/baha: AST-parses every cmd/baha `_test.go`, walks test bodies including if-guarded and closure-wrapped calls, and FAILS on any raw os.Setenv whose key has no paired restore in the file: t.Setenv(key, ...), defer os.Setenv(key, ...), defer os.Unsetenv(key), or a deferred closure whose statements are only restore calls.
5. Added the discriminating proof TestCMDBahaTestEnvironmentAuditRejectsUnpairedSetenv: two crafted unpaired snippets (bare and if-guarded) are rejected; every crafted paired form (defer os.Unsetenv, defer os.Setenv, deferred restore closure, t.Setenv) is accepted. Both tests run under normal package discovery in the existing cmd/baha group.
6. Remediated the card sites:
   - runtime_integration_test_support_test.go:110,123,692(785),696(789),747(960) plus the helper setenvs at 209/224/239: each TestMain bootstrap mutation now carries its own deferred restore (LookupEnv snapshot + deferred restore func; package-config isolation uses deferred os.Setenv(key, os.Getenv(key)) pairs); ensureRuntimeIntegrationTrustPlane keeps the process-wide ownership contract of the trust plane (documented in-file) and createRuntimeIntegrationBootstrapTarget (return-value-as-error idiom) now restores BASEHARBOR_TARGET via LookupEnv + deferred restore.
   - shared_core_dedup_runtime_test.go:124 switched to t.Setenv (deferred-restore inner closure removed).
   - internal/telemetry/otlp_test.go:96 switched to t.Setenv.
   - application_lifecycle_lock_test.go:171,172,528,529 (re-exec child setup) switched to t.Setenv.
7. Prechecks (non-test, per AGENTS 4.5): gofmt clean, go vet, go build on ./cmd/baha and ./internal/telemetry.
8. Pushed branch, opened PR #1892. Hosted CI is the only test execution (AGENTS 4.5/4.6).
9. Rework after the first native failure (head 8d3e39dd8): a whole-environment snapshot rewrite in TestMain cleared the runner-provided BASEHARBOR_TEST_RUNTIME and broke the later native lifecycle tests. Literal first failure line (job 141386069684, native/docker/guided, fail):
   `workstation_onboarding_remote_native_test.go:40: BaseHarbor integration trust plane state missing: stat /tmp/baseharbor-cmd-baha-data-2126283379/baseharbor/targets/local/runtime/compose.yaml: no such file or directory`
   Replaced the snapshot rewrite with per-key deferred restores (step 6) and tightened the audit so a general t.Cleanup is no longer accepted as a paired restore.
10. Gate-seitiger Befund (per Coordinator-Hinweis 2026-11-29 nicht nachgestellt): PR · Trusted Plan fail on heads 3112c80dd and 8d3e39dd8, identical at the final head unless the owner catalogues meanwhile.
    - Literal error line (head 8d3e39dd8, job 141386024854): `ValueError: invalid trusted PR gate coverage catalog: uncataloged source change, no declared runtime gate owner: cmd/baha/shared_core_dedup_runtime_test.go (id source.cmd_baha_shared_core_dedup_runtime_test_go) ... cmd/baha/test_environment_audit_test.go ... internal/telemetry/otlp_test.go`
    - file:line: trusted develop `scripts/pr-gate-plan.py:2056` (main) -> raise inside `plan()` at `scripts/pr-gate-plan.py:1952` via `_coverage_module().unresolved_source_error`; catalog `scripts/pr-gate-coverage.json` (schema baseharbor.pr-gate-coverage/v1) lists none of the three changed files; application_lifecycle_lock_test.go is already catalogued (id `cmd.baha.application_lifecycle_lock_test`). Trusted Plan reads the catalog from trusted develop, so a catalog addition in this PR would not change the fail; catalog updates are the Owner/CI-owner develop action. Head 3112c80dd run 46275307314 job 141385104715 shows the identical error.
11. Final head 5fef06ae7: own CI run observed to terminal state; results appended in ## Final head runs.

## Candidate and delivery proof

- Branch head: `git ls-remote github refs/heads/lane-0428-331-envleak` = 3943abdc602279b2dbbd38ae517b0b943ac034e2 (equals `gh pr view 1892 headRefOid`).
- Commits: `git log --oneline github/develop..HEAD` =
  - 3943abdc6 test(0428-331): make the environment audit pair-aware and capture-bound
  - 5fef06ae7 test(0428-331): restore TestMain environment with explicit deferred pairs
  - 8d3e39dd8 test(0428-331): restore process environment in TestMain bootstrap and re-exec children
  - 3112c80dd test(0428-331): pair every raw os.Setenv in test files with a restore

- Branch head: `git ls-remote github refs/heads/lane-0428-331-envleak` = 5fef06ae7d1fc73f574c6aac1873f5b53516dcda (equals `gh pr view 1892 headRefOid`).
- PR: https://github.com/mcpdev80/baseharbor/pull/1892, base develop, state OPEN, mergeable MERGEABLE.
- merge-base proof: `git merge-base lane-0428-331-envleak github/develop` = 6944e8761af6f07b801f55e39bb9a5409226c10b (develop tip at dispatch).
- Commits: `git log --oneline github/develop..HEAD` =
  - 5fef06ae7 test(0428-331): restore TestMain environment with explicit deferred pairs
  - 8d3e39dd8 test(0428-331): restore process environment in TestMain bootstrap and re-exec children
  - 3112c80dd test(0428-331): pair every raw os.Setenv in test files with a restore
- Write set (vs develop, exact): cmd/baha/application_lifecycle_lock_test.go, cmd/baha/runtime_integration_test_support_test.go, cmd/baha/shared_core_dedup_runtime_test.go, cmd/baha/test_environment_audit_test.go (new), internal/telemetry/otlp_test.go. No .github/** change; no production path touched; #1650 files untouched.
- grep proof: every remaining `os.Setenv(` line in the changed cmd/baha test files sits inside a deferred restore or restore closure (`git diff <develop-base>..HEAD | grep '^\+.*os\.Setenv'` shows only restore lines); the executable proof is the audit gate itself, which passed on this head.

## Test -> gate -> trigger -> execution

- New tests: TestCMDBahaTestFilesRestoreEveryRawSetenv, TestCMDBahaTestEnvironmentAuditRejectsUnpairedSetenv (package github.com/mcpdev80/baseharbor/cmd/baha).
- Route: normal Go package discovery (`go list ./...` / `go test -list`), no per-test registration list (plan-repo doctrine).
- Gate/trigger: existing cmd/baha CI group — scripts/pr-check-runner.py execute_validation 'cli-package-tests' runs `go test ./cmd/baha` package-wide (scripts/pr-check-runner.py:192-208) and go-unit-tests runs `go test ./...` (.github/workflows/ci.yml:394); selected for cmd/baha paths via .github/workflows/ci.yml:1421. No .github/** change was needed.
- Execution: see runs below.

## Head 3943abdc6 tightening (Eigenes-Run-Pflicht fortgesetzt)

Nach Luna-Disposition (zwei staendige rote Gates auf 5fef06ae7: Trusted Plan + PR Selected Checks, beides Katalogklasse, kein Katalog-Edit im PR) wurde nur die Audit-Diskriminierung gehaertet und der TestMain-Restore auf explizite Deferred-Paare umgestellt; kein Produktcode, keine .github-Aenderung. Prechecks gofmt/vet/build clean; Audit-Fixturen und affected tests lokal gruen (Nicht-Test-Vorcheck bzw. gezielter Auditlauf).

- head 3943abdc6: run 46278980349 — terminal completed/failure:
  - PASS: PR · Native gate plan (job 141396597087), PR · Source format (job 141396597175), Workflow policy (job 141396596939), Native docker/podman × guided, data-capabilities, coreless-lifecycle (jobs 141396648075, 141396648151, 141396648106, 141396648110, 141396648139, 141396648123). Die Audit-Tests TestCMDBahaTestFilesRestoreEveryRawSetenv und TestCMDBahaTestEnvironmentAuditRejectsUnpairedSetenv liefen in den cmd/baha-Paketläufen dieser nativen Gates und sind grün.
  - FAIL (gate-seitig, PLAN 10): PR · Trusted Plan (job 141396597281). Wörtlich: `ValueError: invalid trusted PR gate coverage catalog: uncataloged source change, no declared runtime gate owner: cmd/baha/shared_core_dedup_runtime_test.go (id source.cmd_baha_shared_core_dedup_runtime_test_go) ... cmd/baha/test_environment_audit_test.go ... internal/telemetry.otlp_test.go` — identisch zu den früheren Heads; Owner-/OQ-6-Katalogaktion auf trusted develop erforderlich, kein Katalog-Edit in diesem PR.
  - FAIL (gate-seitig): PR Selected Checks (job 141403323121). Wörtlich: `UNIT_RESULT: skipped` -> `REJECT: Go test selection missing or invalid`; NATIVE_RESULT: success (alle sechs nativen Gates grün). Die Unit-Auswahl kommt aus dem Trusted-Plan-Plan, der am Katalogfehler scheitert, daher skipped statt success; kein Produkt-/Testcode-Fix änderbar (OQ-6-Klasse).
- PR Selected Checks auf 5fef06ae7 (job 141393718266) ist dieselbe Trusted-Plan-Katalogklasse: `REJECT: Go test selection missing or invalid` mit UNIT_RESULT: skipped, abgeleitet aus dem failenden Trusted-Plan-Gate; kein Produkt-/Testcode-Fix aendert das, solange die Katalogluecke auf trusted develop besteht (OQ-6, Owner-Aktion erforderlich).

## Runs (own observation to terminal, Eigenes-Run-Pflicht)

- head 3112c80dd: run 46275307314 — Trusted Plan fail (job 141385104715, gate-seitig, PLAN 10); superseded by rework.
- head 8d3e39dd8: run 46275544103 — Trusted Plan fail (job 141386024854, gate-seitig, PLAN 10); Source format / Workflow policy / Native gate plan pass; native docker+podman guided fail (job 141386069684) with the whole-snapshot restore leak of PLAN 9; rework in head 5fef06ae7.
- head 5fef06ae7: run 46276187452 — terminal:
  - PASS: PR · Native gate plan (job 141388185037), PR · Source format (job 141388185011), Workflow policy (job 141388184716), Native docker/podman × guided, data-capabilities, coreless-lifecycle (jobs 141388226266, 141388226291, 141388226293, 141388226258, 141388226299, 141388226288). The new audit tests TestCMDBahaTestFilesRestoreEveryRawSetenv and TestCMDBahaTestEnvironmentAuditRejectsUnpairedSetenv executed inside the cmd/baha package group of these native gates and passed.
  - FAIL (gate-seitig, PLAN 10): PR · Trusted Plan (job 141388185103) — same pr-gate-coverage.json catalog error.
  - FAIL (gate-seitig): PR Selected Checks (job 141393718266). Literal error line: `REJECT: Go test selection missing or invalid` with the preceding aggregation output ``result": "failure"`, `"required": "true"` for the Trusted Plan input, and UNIT_RESULT: skipped. The aggregate verdict is derived from the Trusted Plan gate-seitig fail, not from any product test failure; no product or test-code fix can change this check while the catalog gap on trusted develop exists.
- head 3943abdc6 (audit tightening: the audit no longer accepts a general t.Cleanup or a constant-valued setenv inside a restore closure as a pair; TestMain uses explicit deferred pairs): own run observed to terminal; run ID and per-check results appended below.
