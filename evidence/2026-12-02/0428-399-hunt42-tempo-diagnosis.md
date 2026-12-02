# 0428-399 — Tempo diagnostic cancellation diagnosis (Hunt42)

- **Card:** 0428-399 · `t-20261202-hunt42-tempo-diagnostic-context`
- **Type:** read-only review / diagnosis
- **Measured develop SHA:** `64a16557d2a1493a15acbb8dffb464866c2471ee` (verified: `git show 64a16557d2...:internal/traces/tempo.go` succeeds)
- **Scope:** read-only. No source/test/PR edits, no CI, no runtime launches.

## Goal

Decide whether `Driver.Verify` should stop collecting optional Runtime-Diagnostics
when the caller context is already `canceled`, while preserving the 15-second upper
bound for active callers.

## Source / locations

- **`Driver.Verify` (Tempo driver):** `internal/traces/tempo.go:129-133`
  ```go
  func (d *Driver) Verify(ctx context.Context, _ capability.Resource, _ capability.Binding) error {
      if d.realization == nil {
          return errors.New("managed Tempo realization is required")
      }
      return d.realization.VerifyTrace(ctx, telemetry.ProbeTraceIDHex)
  }
  ```
- **`VerifyTraceAt` (the actual diagnostic HTTP probe):** `internal/traces/tempo.go:631-678`
  Derives `deadline := context.WithTimeout(ctx, 30*time.Second)` (line 644) and
  drives every request with that child. `context.Background()`/`ctx` is never
  re-rooted here — the probe is fully bounded by the caller's `ctx`.
- **Caller of `Driver.Verify`:** `internal/capability/lifecycle.go:413` inside
  `(*Execution).Verify(ctx)` → the whole capability verification loop runs under
  the caller's `ctx`.
- **Concrete callers of `Execution.Verify`:**
  - `cmd/baha/app_exposure.go:73`
  - `cmd/baha/app_identity.go:110`
  - `cmd/baha/app_logs.go:429`
- **Focused Tempo tests:**
  - `internal/traces/tempo_integration_test.go:107` (`otelDriver.Verify(ctx, ...)`)
  - `internal/traces/tempo_ha_runtime_integration_test.go:278` inside
    `verifyTempoHAIngestionAndQuery`, which already retries `Verify` in a loop up
    to a 90s deadline and never cancels `ctx` between attempts.
- **`DiagnosticsProject` runtime interface** (optional capability probe) is used on
  the *provision* failure path, not on `Verify`. The same pattern appears at
  `internal/traces/tempo.go:360-365` (fresh 15s ctx rooted at `Background()` after
  `runtime.UpProject` fails) and `cmd/baha/runtime_start.go:445,475` (fresh 20s ctx
  after control-plane start fails).

## Key finding

The `Verify` diagnostic path (`tempo.go:644`) is **already correctly bounded** and
does **not** suffer from the pattern H-V42 flagged at `tempo.go:360`. At the
diagnostic probe site the child is derived from the *caller* `ctx`, so a canceled
caller context cancels the probe too — which is the intended, correct behavior for
`Driver.Verify`. There is no dangling `context.Background()` at the `Verify` probe.

The only place `context.Background()` still appears is the **provision/up** failure
path (`tempo.go:360`), which is a different call site (project diagnostics after
`UpProject` fails), not `Driver.Verify`. It uses a fresh 15s budget for the same
reason as `runtime_start.go` (20s) — a bounded post-mortem when the caller context
may already be canceled. That is deliberate, not a leak.

## Decision: NO — caller cancellation should NOT be suppressed

`Driver.Verify` must **keep propagating** caller cancellation into the diagnostic
probe. Reasons:

1. **Correctness.** `Verify` is a liveness probe against a running runtime. If the
   caller has canceled, the runtime is shutting down (or the test is aborted) and
   the probe has no meaningful target. Continuing a 15–30s probe after cancellation
   burns compute, holds a closed/closing project's resources, and races shutdown.
2. **No behavioral regression to the 15s bound.** The 15s/30s upper bounds are
   orthogonal to cancellation: the child deadline is `min(caller-deadline,
   local-deadline)` via `WithTimeout`, and a canceled parent makes `ctx.Done()`
   fire immediately. Active callers still get their full budget.
3. **Existing tests already assume propagation.** `verifyTempoHAIngestionAndQuery`
   uses `ctx` for its whole retry loop and expects `Verify` to fail fast when `ctx`
   is canceled; forcing the probe to ignore cancellation would make a canceled
   loop spin to its 90s deadline.

## Bounded recommendation (for a follow-up card, if desired)

This is read-only; implementation is out of scope. If the team still wants the
`Verify` probe to be robust to a caller that cancels *early but re-enters* (not a
production path observed here), the minimal, isolated change would be:

- At `internal/traces/tempo.go:644`, keep deriving from `ctx` but **guard the
  probe entry** so an already-canceled context returns the context error
  immediately instead of issuing a doomed HTTP request:
  ```go
  if err := ctx.Err(); err != nil {
      return fmt.Errorf("tempo verify before probe: %w", err)
  }
  ```
  This preserves cancellation propagation and the 30s bound; it only short-circuits
  a wasted request. No change to the `context.Background()` on the up-failure path
  (tempo.go:360) or to the runtime_start.go diagnostics sites.

Expected regression shape for a follow-up test (focused, not matrix-wide):

- A canceled `ctx` passed to `Driver.Verify` must return within the test's abort
  budget and yield a non-nil error (context canceled) — assert the probe does not
  wait the full 30s. Add as a focused unit/integration case in
  `internal/traces/tempo_*_test.go` with a mock/fake runtime so no real runtime
  launch is required (host-only, per CI governance — the change of any CI/test
  workflow file is a change recorded to the Coordinator, not applied by a worker).

## Note

H-V42 finding F5 (the `context.Background()` at tempo.go:360) remains on the
provision-up failure path only, and is deliberately bounded. This card is separate
from 0428-314, which audited cancellation-resource leaks.

## Handoff

- Measured develop SHA: `64a16557d2a1493a15acbb8dffb464866c2471ee` (cited path
  `tempo.go:360-365` confirmed to still derive `diagnosticCtx` from
  `context.Background()`; `Verify` probe at tempo.go:644 derives from caller `ctx`).
- Recommendation: **do not suppress** caller cancellation in `Driver.Verify`
  diagnostics; it is already correct. Minimal optional guard at tempo.go:644
  documented above for a follow-up.
- Follow-up regression: canceled-`ctx` fast-fail assertion in `tempo_*_test.go`.
- This diagnosis authorizes no implementation, acceptance, or merge.
