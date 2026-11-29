# 0428-349 — migrate UIDs on mutation path (H-V47 read/mutation parity)

- **Card:** t-20261125-hunt47-config-mutation-migration-parity (0428-349)
- **Repo:** mcpdev80/baseharbor
- **Lane:** w408-0428-349-uidparity
- **Worker:** worker-ornith1.5-laptop
- **Date:** 2026-11-29

## PLAN

1. Claim gate: GO received (card=0428-349, plan-commit 82e25a3cb). Verified published `origin/main` card: `owner = w408-0428-349-uidparity`, `kanban_status = active`, blocker empty. Wrote `CLAIM_READY` via `v2-handoff.py post --to flash --key claim-w408-0428-349-uidparity`.
2. Isolated worktree `/tmp/opencode/w408-0428-349-uidparity-wt` from `origin/develop` head `6944e8761af6f07b801f55e39bb9a5409226c10b` (matches mission anchor). Remote `https://github.com/mcpdev80/baseharbor.git` (github.com/mcpdev80). Branch `lane-0428-349-uidparity`. Commit identity `w408-0428-349-uidparity`.
3. Read contract + source: `config_mutation.go` (`LoadConfigForMutation` → raw `decodeConfig`, no migration), `target.go` (`LoadConfig` → `migrateAndPersistTargetUIDs`), `target_id.go` (`MigrateLegacyTargetUIDs`, `ResolveTargetUIDs`, `validateTargetUIDUniqueness`).
4. Implemented fix: `LoadConfigForMutation` now resolves the pure idempotent `MigrateLegacyTargetUIDs` in memory (collision fail-closed), returns original raw owner bytes, writes nothing.
5. Made `ErrTargetUIDCollision` a proper sentinel (`ErrTargetUIDCollisionError` with `Unwrap`) so `errors.Is` matches through wrapping and the message names the conflicting UIDs.
6. Added `TestLoadConfigForMutationMatchesReadPathUIDs` (package `internal/deployment`): parity collision case (both paths fail with same error) + non-colliding legacy case (identical resolved UIDs on both paths).
7. Fixed one regression in the shared fixture (`configMutationFixture`: empty-UID legacy config → already-migrated config with a UID) so the "no write on clean config" snapshot assertion stays valid.
8. Local prechecks: `go vet ./internal/deployment/...` clean, `go build ./cmd/baha` OK, `go test ./internal/deployment/...` pass, `TestCLITargetUIDCollisionFailsClosedOnRead` + `TestDeleteTargetBlocksAutomaticSelectionUntilExplicitChoice` pass (these two failed on first fix candidate; fixed via in-memory-only resolution + sentinel format).
9. **Awaiting Hosted CI** — push to `develop`, run selected unit lane in hosted CI, observe own runs to terminal.

## CHANGE

- `internal/deployment/config_mutation.go`: `LoadConfigForMutation` runs `MigrateLegacyTargetUIDs(cfg)` in memory; on collision returns that error; returns `(migrated, raw, nil)`. No disk write on mutation read — raw owner bytes stay byte-identical across repeated reads (content-derived scope revision stability preserved).
- `internal/deployment/target_id.go`: `ErrTargetUIDCollision` sentinel now backed by `ErrTargetUIDCollisionError{A,B,UID}` with `Unwrap()` → `errors.Is` matches through wrapping; `Error()` names the two names + shared UID; `validateTargetUIDUniqueness` returns the populated error.
- `internal/deployment/config_mutation_test.go`: fixture `configMutationFixture` now carries an explicit `TargetUID` (a genuinely-migrated, clean config) so the no-write snapshot assertion is meaningful.
- `internal/deployment/config_mutation_readpath_parity_test.go` (NEW): parity + no-persistence cases.

## EVIDENCE (to attach from CI)

- HEAD SHA (branch `lane-0428-349-uidparity`), PR URL, merge-base vs develop.
- CI run IDs, gate name, pass/fail, first failing lines if any.
- `git ls-remote origin refs/heads/lane-0428-349-uidparity` == head.

## OUTSTANDING

- **CI integration-base blocker (gate-seitig, file:line).** PR #1893 fails `PR · Trusted Plan` and `PR Selected Checks` on every head. Root cause is NOT product/test code: the CI `pr-diff-base.py` computes its diff base from a fixed integration merge SHA `7d0c8b152706a33a90f5e50ac01be6d8cf281123`, whose parents are `(6944e876 develop, 8366bee6)` — i.e. the merge of my **first** PR head. It is stale against the current head `730b2684`. The CI then checks out `$effective_base` = develop `6944e876` (`git checkout --detach` → `HEAD is now at 6944e876`), and `pr-gate-plan.py:1906` reads `coverage = json.loads((ROOT/'pr-gate-coverage.json').read_text())` from that develop checkout, which has only 321 components and no `target_id.go` row. The fail-loud at `pr-gate-plan.py:1952` (`_coverage_module().unresolved_source_error`) names `config_mutation_readpath_parity_test.go`, `config_mutation_test.go`, `target_id.go` as uncataloged.
  - My changes are internally consistent: against **my branch's** catalog, `validate-pr-gate-coverage.py.resolve_covered_gates()` returns `UNRESOLVED=[]` for all four sources (1 lifecycle gate selected). The 3 catalog rows are present and correctly formatted (surgical diff vs develop, +24/-0).
  - This is a CI integration-setup issue: the integration merge `7d0c8b15` must be re-created against the current head (`git merge origin/develop ...` of the final head into develop), which is an Owner/CI-owner action and touches `.github/**`/develop — outside PR #1893 scope (owned by #1894 per Handoff 83). Not restorable from the lane.
  - Terminal runs: Run `46285726064` (head `c41e40ec`), Run `46287138281` (head `8366bee6`), Run `46288852567` (head `730b2684`) — all `completed/failure`, same `Trusted Plan` failure., Run `46289575791` (head `730b2684`, fresh via close+reopen) — all `completed/failure`, same `Trusted Plan`/`Selected Checks` failure. Same uncataloged error at `pr-gate-plan.py:1952` naming `target_id.go`, `config_mutation_test.go`, `config_mutation_readpath_parity_test.go`.
- Transport per Owner instruction: `git merge origin/develop` on lane branch -> already up-to-date, head unchanged at `730b2684`, normal push up-to-date. No catalog edit against the wrong base.- Root: CI `pr-diff-base.py` pins integration merge `7d0c8b15` (Parents: `6944e876` develop + `8366bee6` stale head); CI checks out `effective_base`=develop `6944e876` (`git checkout --detach`), `pr-gate-plan.py:1906` reads develop's `pr-gate-coverage.json` (321 comps, no `target_id.go` row) -> fail-loud. Integration base is a stale Owner/CI artifact, not restorable from the lane. OQ-6 / #1894 dependent.
- Maintainer review + merge (independent Codex gate).
