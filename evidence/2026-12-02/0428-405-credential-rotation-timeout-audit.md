# 0428-405 — Credential rotation timeout audit (Hunt42, read-only)

- **Task / card:** `t-20261202-hunt42-credential-rotation-timeout-audit` · 0428-405 · *Credential rotation timeout* (review, `release/v0.4.28`)
- **Scope:** read-only; `internal/traces/credential_rotation.go` + rotation state/recovery
- **Measured develop SHA (baseharbor):** `491c2e47d17ad52c6fda9c9a72a3cf111c1b610a`
- **Execution:** read-only. No source/test/CI/PR/runtime changes. No subagents.

## Goal

Determine whether the credential-rotation readiness verification's fixed 45-second timeout in `internal/traces/credential_rotation.go` matches the caller deadline and whether expiration leaves the rotation in a safe, accurately reported state.

## Trace: entry point → 45s cap → state transitions

1. **Rotation entry point** — `Driver.RotateAccessPKI(ctx)` at `internal/traces/credential_rotation.go:108`. It runs two phases; each phase calls an inline `reconcile` closure and then `RetireTLSOverlap`.
2. **The 45s cap** — inside `reconcile` at `internal/traces/credential_rotation.go:164`:

   ```go
   verifyCtx, cancel := context.WithTimeout(ctx, 45*time.Second)
   defer cancel()
   if err := waitReady(verifyCtx, client, endpoint); err != nil {
       return fmt.Errorf("verify Tempo after PKI reconcile: %w", err)
   }
   ```
   The `45*time.Second` deadline **derives from the caller `ctx`** (`context.WithTimeout(ctx, …)`), so it is a *secondary* cap: it only binds when the caller's deadline is farther out than ~45s. If the caller passes `context.Background()` / an unbounded ctx, the effective bound is ~45s.
3. **Readiness probe** — `waitReady` at `internal/traces/tempo.go:666` polls `GET /ready` at 500 ms until `2xx` or `ctx.Done()`. On timeout it returns `ctx.Err()` (wrapped as `context deadline exceeded`), which bubbles up verbatim.
4. **Second verification bound** — `verify` (storage rotation, `credential_rotation.go:59`) and `VerifyTraceAt` (`internal/traces/tempo.go:631/644`) add a **30 s** poll on the fresh verification trace before retirement.
5. **State machine / recovery** — `objectstorage.RotatePlatformBucketCredentialsAt` (`internal/objectstorage/platform_bucket_rotation.go:34`) drives a persisted journal (`credential.Rotation`, `internal/credential/rotation.go:26`). Phases: `Prepare → Reconcile → Verify → Retire`.
   - Failure at `Verify` (e.g. the 45s timeout) triggers `rollbackAndReset` → `Rollback` restores the old valid path and **clears the journal** (`rotation.go:108+`, `platform_bucket_rotation.go:161`).
   - Failure at `Retire` keeps the journal at `VERIFIED` so a retry only attempts retirement (new material stays valid).
6. **`RotateStorageCredentials`** (`credential_rotation.go:21`) uses the same `RotatePlatformBucketCredentialsAt` engine; its `verify` hook also calls `waitReady(ctx, …)` (unbounded caller ctx) then the 30 s trace query.

## Assessment: can expiration leave a stuck/misleading state?

**No user-visible liveness/stuck defect is supported by the current bound.** Findings:

- **No partial-rotation exposure.** `Verify` runs *before* any retirement. If `waitReady` hits the 45 s cap, the old (still-valid) identity is never retired and the journal is rolled back and cleared, so the system is left exactly where it started — no half-rotated credential, no misleading success. Success is only reported after both the 45 s readiness probe and the 30 s fresh-trace query pass.
- **Accurate failure signal.** The timeout returns `context deadline exceeded` via `waitReady`; `RotateAccessPKI` wraps it as `reconcile replacement Tempo PKI with overlap: context deadline exceeded`. No silent/ambiguous "reconciled but unverified" state.
- **Safe recovery / retry.** Retire-timeout recovery re-enters at `VERIFIED` (retire-only retry with new material valid). Verify-timeout recovery rolls back to the prior valid path. Both are observable (explicit error, no hang) and resumable.
- **The 45 s cap is a real secondary bound, not a bug.** It only bites when the caller deadline ≥ 45s; it does not conflict with the caller deadline — it is a subset. The only scenario where it is *binding* is an unbounded/long caller ctx where the gateway genuinely cannot be ready within 45s (e.g. slow TLS reload / upstream). In that case the rotation fails closed and rolls back — safe, just not resilient to a slow-but-eventually-ready gateway.

## Disposition

**Narrow implementation follow-up — low priority (no correctness/security defect).**

The current bound is safe and correctly reported; no product change is required. The one bounded improvement for a follow-up card is to make the verify-bound *share the caller deadline* instead of hard-coding 45s, so a slow-but-eventually-ready gateway does not fail a rotation that would otherwise succeed:

- **Write set:** `internal/traces/credential_rotation.go:164` (Tempo PKI `reconcile`) and symmetrically `internal/telemetry/realization.go` `waitOTLP` verify bound and `internal/logs/credential_rotation.go` Loki equivalents — replace `context.WithTimeout(ctx, 45*time.Second)` with `ctx` (caller-bound) or a small configurable margin.
- **Regression expectation:** existing native PKI test `internal/traces/pki_reload_test.go` (`TestTempoPKIRotationReloadsNativeGatewayTrust`, caller ctx = 20s) and HA integration `internal/traces/tempo_ha_runtime_integration_test.go` (`RotateAccessPKI` / `RotateStorageCredentials`, caller `ctx`) must still pass; add a pilot asserting verify now honors a caller deadline of e.g. 10s (fails ≤10s, not 45s) and one asserting a 120s caller deadline still succeeds after a >45s gateway readiness.

## Follow-up card recommendation

Hold unless slow-gateway resilience is prioritized. If a card opens, scope it to the deadline-shrink above plus the two pilot regressions; do not touch the rotation state machine or retire ordering (already safe).

---

*Diagnosis authored 2026-12-02 by worker lane `w573-0428-405-credrotation`. Read-only. Does not authorize implementation, acceptance, or merge. Luna to publish plan status.*
