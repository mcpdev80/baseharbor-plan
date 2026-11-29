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
9. Classified failing gate as gate-seitig (see below); no catalog edit attempted.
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
