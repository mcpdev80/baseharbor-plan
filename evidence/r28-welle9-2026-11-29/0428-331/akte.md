# 0428-331 · Ambient os.Setenv leaks (t-20261125-hunt-v51-ambient-test-env-leak)

Lane: w410-0428-331-envleak. Repo: mcpdev80/baseharbor. PR: https://github.com/mcpdev80/baseharbor/pull/1892 (base develop).

## PLAN

1. Verified claim gate: Flash GO received; published plan card at baseharbor-plan origin/main 269252967 is kanban_status=active, owner=w410-0428-331-envleak, blocker empty (git show + plan.py show, this session).
2. Verified dependency t-20261017-release-0-4-27-updates state=accepted (plan.py show).
3. Verified no candidate existed: git ls-remote shows no refs for hunt-v51/0428-192/0428-331; develop head 6944e8761af6f07b801f55e39bb9a5409226c10b. Created NEW branch lane-0428-331-envleak from origin/develop in isolated worktree /tmp/opencode/w410-0428-331-envleak-wt/product (remote URL github.com/mcpdev80 verified via git remote -v).
4. Added audit gate TestCMDBahaTestFilesRestoreEveryRawSetenv in cmd/baha: AST-parses every cmd/baha _test.go, fails on any raw os.Setenv inside a test body without a paired restore (t.Setenv / defer os.Setenv / defer os.Unsetenv / deferred or t.Cleanup restore closure).
5. Added discriminating proof TestCMDBahaTestEnvironmentAuditRejectsUnpairedSetenv: crafted unpaired snippets are rejected, every crafted paired form is accepted (runs in normal cmd/baha package discovery).
6. Remediated the card sites:
   - runtime_integration_test_support_test.go:110,123,692(785),696(789),747(960) plus the 209/224/239 helper setenvs: TestMain bootstrap now restores a process-environment snapshot (captureProcessEnvironment); the trust-plane helper uses captureEnvironmentRestoreFunc + t.Cleanup; createRuntimeIntegrationBootstrapTarget (return-value-as-error helper) uses LookupEnv + deferred restore.
   - shared_core_dedup_runtime_test.go:124 switched to t.Setenv.
   - internal/telemetry/otlp_test.go:96 switched to t.Setenv.
   - application_lifecycle_lock_test.go:171,172,528,529 (re-exec child setup) switched to t.Setenv.
7. Prechecks (non-test, per AGENTS 4.5): gofmt clean, go vet, go build on ./cmd/baha and ./internal/telemetry.
8. Pushed branch, opened PR #1892, Hosted CI is the only test execution (AGENTS 4.6). Exact head 8d3e39dd87ee81d4f20ab18336d3a287dfdf9e2f.
9. Gate-seitiger Befund (per Coordinator-Hinweis 2026-11-29 nicht nachgestellt): PR · Trusted Plan fail auf beiden heads.
   - Wortliche Fehlerzeile (head 8d3e39dd8, job 141386024854): `ValueError: invalid trusted PR gate coverage catalog: uncataloged source change, no declared runtime gate owner: cmd/baha/shared_core_dedup_runtime_test.go (id source.cmd_baha_shared_core_dedup_runtime_test_go) ... cmd/baha/test_environment_audit_test.go ... internal/telemetry/otlp_test.go`
   - file:line: trusted develop `scripts/pr-gate-plan.py:2056` (main) -> `plan()` raise bei `scripts/pr-gate-plan.py:1952` (`_coverage_module().unresolved_source_error`); Katalog `scripts/pr-gate-coverage.json` (schema baseharbor.pr-gate-coverage/v1) katalogisiert die drei Dateien nicht; application_lifecycle_lock_test.go ist bereits katalogisiert (`cmd.baha.application_lifecycle_lock_test`). Eine Katalog-Ergaenzung in diesem PR aendert nichts am Fail (Trusted Plan liest den develop-Katalog, ci.yml:1048) und faellt zusaetzlich unter die Catalog-Validation-Regel (plan-repo AGENTS: same-PR catalog updates). Owner/CI-owner-Aktion auf develop erforderlich.
   - Head 3112c80dd run 46275307314 job 141385104715: identischer Fehler, erste Zeile bereits dort.
10. Finalize: observe own runs to terminal, record run IDs, ls-remote and grep proofs.

## Candidate and delivery proof

- Branch head: `git ls-remote github refs/heads/lane-0428-331-envleak` = 8d3e39dd87ee81d4f20ab18336d3a287dfdf9e2f (equals PR head, gh pr view headRefOid).
- merge-base: `git merge-base lane-0428-331-envleak github/develop` = 6944e8761af6f07b801f55e39bb9a5409226c10b (develop tip at dispatch).
- Commits: `git log --oneline github/develop..HEAD` =
  - 8d3e39dd8 test(0428-331): restore process environment in TestMain bootstrap and re-exec children
  - 3112c80dd test(0428-331): pair every raw os.Setenv in test files with a restore
- grep proof (no unpaired raw os.Setenv remains): the audit gate itself is the executable proof; additionally `grep -rn -E '\bos\.Setenv\(' cmd/baha/*_test.go` shows every remaining call sits in a deferred restore, capture closure or the excluded audit file.

## Test -> gate -> trigger -> execution

- New test: TestCMDBahaTestFilesRestoreEveryRawSetenv + TestCMDBahaTestEnvironmentAuditRejectsUnpairedSetenv, package github.com/mcpdev80/baseharbor/cmd/baha.
- Route: normal Go package discovery (`go list ./...` / `go test -list`), no per-test registration list, per plan-repo doctrine.
- Gate/trigger: existing cmd/baha CI group. pr-check-runner.py execute_validation 'cli-package-tests' runs `go test ./cmd/baha` package-wide (scripts/pr-check-runner.py:192-208), selected via .github/workflows/ci.yml:1421 for cmd/baha paths; go-unit-tests runs `go test ./...` (ci.yml:394). No .github/** change was needed.
- Runs: see Hosted CI section below.

## Hosted CI (exact head 8d3e39dd8)

- Run: https://github.com/mcpdev80/baseharbor/actions/runs/46275544103
- Head 3112c80dd run: https://github.com/mcpdev80/baseharbor/actions/runs/46275307314
- Terminal outcome and per-check results with literal failure lines: appended below when all checks on the final head reach terminal state (Eigenes-Run-Pflicht).
