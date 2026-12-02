# Luna GitHub verification — 0428-247 / PR #1934

Verified 2026-12-02 against GitHub API:

- PR #1934 is OPEN, non-draft, base `develop`, head `f4a906e556cb88d9be1a2c557f8a2e5de43d41c1`; merge state `CLEAN` at verification.
- The current PR diff is limited to `cmd/baha/main.go` and `cmd/baha/target_create_authorization_test.go`, both within the card's permitted implementation/test scope.
- Run `46839979224` is terminal `success`, event `pull_request`, and has the exact PR head above.
- `PR Selected Checks` is `success` from GitHub Actions integration `15368`; `PR · Affected Go packages`, `PR · Native gate plan`, `PR · Exact Candidate`, and all `PR · Go unit · cli-0..3` jobs report success.
- The worker handoff claims `TestUpNameResumesThroughCommandEntrypoint` failed in `cli-2`; the GitHub API instead reports the cli-2 job and its test step `success`, and the run log contains no such failure. Treat that claim as an evidence discrepancy, not as a red gate.
- The worker reports END_DONE, but no matching live w608 Codeman session remains. The worktree remains present and clean; preserve it. No acceptance or merge is recorded.

Disposition: implementation and exact-head Hosted evidence are ready for a fresh independent Codex review. Do not accept or merge until that review and the card's full criteria are independently confirmed.
