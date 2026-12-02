# 0428-407 — Shared backend diagnostic context audit (Hunt42 / H-V42)

- **Card:** 0428-407 (`t-20261202-hunt42-shared-backend-diagnostic-context-audit`), review, low priority
- **Owner lane:** w576-0428-407-sharedbackend (this lane: w578-0428-407-sharedbackend)
- **Execution:** read-only diagnosis, no source/test/PR/CI changes (per task contract + AGENTS §4.8)
- **Measured develop SHA:** `64a16557d2a1493a15acbb8dffb464866c2471ee` (`origin/develop`, verified `git rev-parse`)
- **Target source (same SHA):** `internal/application/shared_backends_runtime.go`
- **Referenced evidence:** HV-42 findings F5 (`baseharbor-plan` `evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md`)

## Goal

Determine whether the 5-second PostgreSQL readiness diagnostics created from
`context.Background()` after a shared-backend readiness failure have a
caller-visible cancellation/latency cost, or are a bounded intentional cleanup
step.

## Trace through the readiness failure → diagnostic → return

### 1. Caller context (file:line `shared_backends.go:307`)

`waitSharedPostgresReady(ctx, compose, shared, state.Environment)` is called from
the shared-backend convergence path `reconcileSharedBackend` /
`ensureSharedBackendConverged`:

```go
} else {
    if err := waitSharedPostgresReady(ctx, compose, shared, state.Environment); err != nil {
        return false, err
    }
    if err := ensureSharedPostgresAdminIdentity(ctx, compose, shared, state.Environment); err != nil {
        return false, err
    }
    if err := reconcileSharedPostgresApplication(ctx, compose, shared, app); err != nil {
        return false, err
    }
}
```

`ctx` is the full reconcile context passed down from `cmd/baha` apply/plan. Any
caller cancellation (`context.Canceled`) or deadline (`context.DeadlineExceeded`)
is inherited by `waitSharedPostgresReady`'s own `waitCtx`.

### 2. Bounded 180s wait loop (file:line `shared_backends_runtime.go:141-187`)

```go
func waitSharedPostgresReady(ctx, compose, shared, environment) error {
    waitCtx, cancel := context.WithTimeout(ctx, 180*time.Second)   // :142
    defer cancel()
    ticker := time.NewTicker(500 * time.Millisecond)
    defer ticker.Stop()
    var lastErr error
    for {
        out, err := compose.ExecProject(waitCtx, ...)               // :150 caller ctx-aware
        ...
        select {
        case <-waitCtx.Done():                                      // :172 caller-cancellation point
            cause := lastErr
            if cause == nil { cause = waitCtx.Err() }
            diagnosticCtx, diagnosticCancel := context.WithTimeout(context.Background(), 5*time.Second) // :177
            details := strings.TrimSpace(compose.DiagnosticsProject(diagnosticCtx, ...))             // :178
            diagnosticCancel()                                                                        // :179
            if details != "" {
                return fmt.Errorf("wait for shared PostgreSQL readiness: %w; runtime diagnostics:\n%s", cause, details)
            }
            return fmt.Errorf("wait for shared PostgreSQL readiness: %w", cause)                    // :183
        case <-ticker.C:
        }
    }
}
```

`waitCtx` is a child of the caller `ctx`. `compose.ExecProject` runs via
`exec.CommandContext` (see `internal/runtime/compose_command.go:34,83`), so when
the caller cancels, `waitCtx` fires immediately.

### 3. Detached 5-second diagnostic (file:line `shared_backends_runtime.go:177-179`)

At `:172` (`waitCtx.Done()`) the diagnostic is spawned from
`context.WithTimeout(context.Background(), 5*time.Second)` — an **orphan** root
context that does **not** embed the caller's cancellation/deadline.

## Answers to the acceptance questions

**A. Can cancellation return promptly after caller cancellation? YES.**
`waitCtx` (`:142`) is a child of the caller `ctx`. `ExecProject` (`:150`) is a
`exec.CommandContext` that is killed as soon as the caller cancels, and the loop
selects on `waitCtx.Done()` (`:172`). There is no blocking call on the hot path
ahead of that select, so the caller is released essentially immediately after
cancellation.

**B. Maximum additional wait after caller cancellation. 5 seconds.**
After `waitCtx.Done()` fires, the function runs exactly one diagnostic call
bounded by a fresh `5*time.Second` timeout (`:177`) before it returns (`:178-183`).
`DiagnosticsProject` itself performs two sequential `outputProject` calls
(`compose ps -a` then `compose logs --tail 1000`), each also running under the same
5s budget via `exec.CommandContext`. Worst case after cancellation: **~5s**, then
unconditional return. No unbounded spin, no goroutine leak (the 5s `diagnosticCancel`
fires at `:179`).

**C. Behavior if the diagnostic call times out. Caller-visible error is still preserved.**
The diagnostic output is only appended; it never replaces the primary cause:
- With details → `%w; runtime diagnostics:\n%s` (`:181`) — readiness `cause` is the
  wrapped error, diagnostics are additive context.
- Empty or on diagnostic timeout → `%w` with `cause` (`:183`) — the original
  readiness failure (`lastErr` or `waitCtx.Err()`) is the sole error.
So a diagnostic timeout can **omit** the runtime snapshot but **cannot mask or
lose** the underlying readiness error.

## Caller-visible cost (the audit's core question)

**Yes — there is a bounded, user-visible latency cost.** After the caller
cancels a long-running `waitSharedPostgresReady` (up to 180s), the caller is not
returned from until the orphan 5-second diagnostic run completes (worst case ~5s).
That is the only caller-visible consequence. No correctness defect, no error
masking, no goroutine leak — a strictly bounded post-cleanup diagnostic step.

## Disposition

**No product change.** Detaching the diagnostic from the caller context is the
*correct* behavior here, not a bug:

- The diagnostic is intentionally a **post-failure cleanup/snapshot** that must
  survive caller cancellation — it exists to capture `compose ps -a` and recent
  `compose logs` *after* the caller has already decided to stop, precisely so the
  operator still sees why readiness failed even when they cancel (e.g. `Ctrl-C`,
  a parent deadline, or a faster sibling reconcile). Tying it to the dead caller
  context via a child of `ctx` would make the snapshot always-empty and defeat its
  purpose.
- The cost is **bounded at ~5s** and is the *only* residual behavior after
  cancellation; it is not an unbounded spin or leaked goroutine.
- The primary readiness error is always preserved (see C above); the 5s window
  is a reasonable diagnostic budget, not an unbounded hang.

This is the F5 pattern from HV-42 (`context.Background()` probes ignore caller
cancellation, F5 in `hv42-findings.md`). F5 itself is rated **low severity and
systematic**. For this shared-PostgreSQL path the detached context is deliberate
and appropriate, so there is **no user-visible issue** to fix and **no follow-up
card** is warranted. If a bounded, cancellation-aware diagnostic were ever
desired as a *policy* choice (e.g. suppress the snapshot when the caller was
explicitly canceled to shave the last 5s), the narrow follow-up would be:

> Replace `context.Background()` at `shared_backends_runtime.go:177` with
> `ctx` (the caller-derived `waitCtx`) so the 5s diagnostic inherits caller
> cancellation, plus a regression test asserting that a canceled caller context
> returns within a short bound instead of the full 5s.

— but this is an optimization preference, not a defect, and is **not recommended**.

## Regression form (if the above optimization were ever adopted)

A unit test in `internal/application/` that stubs `RuntimeProvider`:
`ExecProject` returns an error on the first tick (driving `waitCtx.Done()`) and a
mock `DiagnosticsProject` with a `context.Context` assertion, verifying the
returned error still wraps the readiness cause and that the diagnostic respects a
canceled caller context (returns before the 5s budget). Read-only today, so not
implemented.
