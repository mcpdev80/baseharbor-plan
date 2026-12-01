# PR #1930 read-only Codex review

## Urteil

**BLOCK** — PR #1930 at `a5421ba1438428a35db9c8eb4df3e8c7e0d3095c` does not qualify for acceptance. The core exit-status change and its regression are present, but the PR exceeds its authorized write-set and the requested exact-head Hosted-CI evidence is incomplete.

## Review identity and candidate

- Repository / PR: `mcpdev80/baseharbor#1930`
- Head: `a5421ba1438428a35db9c8eb4df3e8c7e0d3095c`
- Base: `develop` at `64a16557d2a1493a15acbb8dffb464866c2471ee`
- PR state when inspected: OPEN; head matched the requested SHA.
- Reviewer: independent read-only Codex session `752cbf13-0b51-473c-bdec-7d5963e3eed3` (Codeman session `codex-1930r`; displayed model GPT-6-Luna).
- Horde task ID: none supplied with this review assignment.
- Inspection sources: GitHub PR metadata and complete PR diff; exact-head source reads; workflow run `46751579236` and its jobs/logs.
- No local tests/builds, PR comments, CI reruns/triggers, branch writes, merge, or acceptance were performed.

## Acceptance criteria

1. **Child status 1/2 passthrough; `cli.Presented`; F10 guard; machine membership — PASS for the requested behavior.** `cmd/baha/app_exec.go` wraps the exact child status with `cli.WithExitCode(status.ExitStatus(), cli.Presented(...))`; the changed comment now describes codes 1 and 2. The diff does not modify the CLI presentation guard or `internal/cli/cli.go`. The exact-head `docs/reference/cli-machine-coverage.md` still marks `baha app exec` excluded, so machine-contract membership is unchanged.
2. **Exit-2 regression and CI execution — PASS, with execution inferred from the trusted shard check.** `cmd/baha/app_interact_test.go` adds `TestGuidedExecExit2Passthrough`, asserting exit code 2 and a `cli.PresentedError`. The exact-head shard script hashes that test name to `cli-2`; its checker requires every selected test to be discovered and executed, and the test has no skip path. `PR · Go unit · cli-2` succeeded in run `46751579236`. The job log reports shard success rather than the individual test name, so the named execution conclusion follows from the exact-head shard implementation and its successful result.
3. **Consent/auth, scope, machine surface — BLOCK on scope; no direct consent/auth weakening found in the diff.** No consent/auth implementation file is changed. However, the diff also changes runtime permission behavior in `cmd/baha/app_init_detection.go:475-502` and `cmd/baha/app_init_selection.go:363-377`, and adds `cmd/baha/app_init_runtime_permission_scope_test.go`. These are outside this review's authorized four-file write-set and alter an authorization-adjacent path, so they cannot be qualified as part of this PR review. The added `evidence/2026-12-01/w542/PLAN-CHECKLIST.md` is also outside the write-set. The PR changes 8 files (299 additions, 7 deletions); the authorized write-set contains only `cmd/baha/app_exec.go`, `cmd/baha/app_interact_test.go`, `docs/reference/cli.md`, and `docs/de/reference/cli.md`.
4. **Exact-head Hosted CI — BLOCK; several requested checks lack passing evidence.** Run `46751579236` completed SUCCESS for the PR integration commit `aeaee85cd4245bf1ce38f9d035e596e3aa914c73`, representing head `a5421ba1438428a35db9c8eb4df3e8c7e0d3095c` plus base `64a16557d2a1493a15acbb8dffb464866c2471ee`. Passing jobs include `PR · Trusted Plan`, `PR · Native gate plan`, `PR · Exact Candidate`, Go unit shards `cli-0` through `cli-3`, `documentation-audit`, and `mkdocs-de-strict`. The run has no `mkdocs-en-strict`, `source-contracts`, Docker `data-capabilities`, or Podman `data-capabilities` job; `Targeted HA · docker` and `Targeted HA · podman` are skipped. The requested `PR Selected Checks` integration-15368 result could not be independently confirmed: the Actions job listing contains no such job and the available combined-status endpoint returned no status rows. No run was started or repeated for this review.

## Findings

- **BLOCK — scope contamination:** `cmd/baha/app_init_detection.go:475-502`, `cmd/baha/app_init_selection.go:363-377`, `cmd/baha/app_init_runtime_permission_scope_test.go:1-174`, and `evidence/2026-12-01/w542/PLAN-CHECKLIST.md:1-31` are extra to the assigned write-set. The first three introduce unrelated runtime-permission behavior/tests; the checklist is not an allowed product or review file.
- **BLOCK — incomplete required CI evidence:** run `46751579236` lacks the named English MkDocs and source-contract checks and both requested native `data-capabilities` results; the required `PR Selected Checks` result was not verified from available status evidence.
- **Non-blocking documentation defect:** `docs/de/reference/cli.md:29-35` contains untranslated/incorrect wording (“can legal”, “präsensor”, “encodiert”) in the new contract section. The English section in `docs/reference/cli.md` is coherent.

## Evidence links

- PR: https://github.com/mcpdev80/baseharbor/pull/1930
- Exact-head Hosted run: https://github.com/mcpdev80/baseharbor/actions/runs/46751579236
- Review head: https://github.com/mcpdev80/baseharbor/commit/a5421ba1438428a35db9c8eb4df3e8c7e0d3095c
