# 0428-408 — OTLP realization context audit (Hunt42, F5) — read-only diagnosis

- **Card:** 0428-408 · `t-20261202-hunt42-otlp-realization-context-audit`
- **Owner lane:** w579-0428-408-otlprealization
- **Type:** review / read-only diagnosis (no edits, no runs, no PR)
- **Reported by:** worker (read-only); report artifact only — no owned files
- **Develop SHA (source):** `64a16557d2a1493a15acbb8dffb464866c2471ee`
- **Plan board:** `d1137c6`

## Goal (restated)

Determine whether `runtimeOTLPRealization.Apply`'s five-second diagnostic call from
`context.Background()` after apply failure **delays cancellation** or **obscures the
original error**, and whether that detached work is **necessary**.

## Source evidence (exact, develop SHA 64a16557d2)

- `internal/telemetry/realization.go:71-110` — `runtimeOTLPRealization.Apply`.
  - `realization.go:99` — `diagnosticCtx, diagnosticCancel := context.WithTimeout(context.Background(), 5*time.Second)`
  - `realization.go:100` — `detail = strings.TrimSpace(diagnostics.DiagnosticsProject(...))`
  - `realization.go:102-105` — `detail` only **appended** to the wrapped original error; never returned on its own.
- `internal/telemetry/otlp.go:721-749` — `waitOTLP(ctx, client, endpoint)`: polls with a
  per-attempt `500ms` ticker and a per-attempt `3s` sub-context, and returns **immediately**
  on `<-ctx.Done()`.
- `internal/telemetry/otlp.go:197` — `Driver.Provision` calls `d.realization.Apply(ctx)`, passing
  the caller's context through unchanged.
- `internal/telemetry/otlp.go:119` — `cmd/baha/app_*.go` → `ProvisionAndBind(ctx)` → `Provision(ctx)` → `Apply(ctx)`.

## Cancellation trace

1. `Apply(ctx)` receives the CLI apply/verify context (`cmd/baha/app_*.go` → `ProvisionAndBind`
   → capability driver → `Provision`), which is the cancellable command context.
2. Readiness wait at `realization.go:88-91` uses `readyCtx = WithTimeout(ctx, 45s)` — a **child**
   of the caller's `ctx`, not `Background`.
3. On failure, `waitOTLP(readyCtx, …)` at `otlp.go:740` selects on `<-ctx.Done()` (i.e. `readyCtx`),
   so caller cancellation (`Ctrl-C` / context cancellation) unwinds the wait **immediately**
   (≤ 500ms to the next ticker, ≤ 3s bound by the in-flight probe, both child of the cancelled `ctx`).
4. The detached diagnostic at `realization.go:99-103` is scoped to `context.Background()` with a
   **5s** timeout — it is **not** a child of the cancelled `ctx`, so it is the only place that can
   outlive caller cancellation.

## Answers

**1. Does the 5s diagnostic call delay cancellation?**
**Yes — at most ~5 seconds, and only on one narrow path.** When `waitOTLP` fails for *any* reason
(readiness not reached, or a cancelled parent), the code then enters the block at
`realization.go:99`. That diagnostic context is created from `context.Background()` (line 99), so it
is **decoupled** from the caller's cancellation and will run to completion (up to 5s) even after the
caller has cancelled. This is the Hunt42 F5 pattern: detached timeout context from `Background()`.

- The 5s is hard-capped, so cancellation is **delayed, not blocked** — the command can never hang
  beyond ~5s after the user aborts, and only when the readiness wait fails.
- If `DiagnosticsProject` itself is quick (collector not running, immediate error) the wait is far
  under 5s in practice; the 5s is only the ceiling.

**2. Does it obscure the original error?**
**No — it cannot obscure the original error.** The diagnostic result is only ever *appended* as
trailing detail (`realization.go:102-105`):
`fmt.Errorf("wait for OpenTelemetry Collector readiness: %w\n%s", err, detail)`.
The wrapped original `err` (readiness failure / cancellation via `ctx.Err()`) is the leading term and
remains the operative error. When `detail == ""` the original error is returned unchanged (line 106).
`errors.Is`/`errors.As` on the wrapped error still reach the original cause. So cancellation
(`ctx.Err()`) is visible in the returned error message and chain; it is not masked.

**3. Is the detached work necessary?**
**Arguably appropriate but not strictly required.** Rationale:
- After a readiness failure the collector may have partially started; logs/config are the only way to
  explain *why* it is not ready (the 5s window captures a collector that is still initializing).
- `context.Background()` is intentional here: diagnostics are best-effort post-mortem and should not be
  cancelled away mid-run (a cancelled probe would return nothing useful).
- The cost is a bounded ≤5s post-abort delay on the failure path only.

**Disposition:** **No product change** for the error-obscuring concern (the append preserves the
original error; there is no masking bug). The only genuine, defensible refinement is to bound the
detached diagnostic to the caller's cancellation so an aborted apply does not wait the full 5s:

```go
// realization.go:99 — current
diagnosticCtx, diagnosticCancel := context.WithTimeout(context.Background(), 5*time.Second)
// suggested (bounded follow-up only; exact write set)
diagnosticCtx, diagnosticCancel := context.WithTimeout(context.WithoutCancel(ctx), 5*time.Second)
```

`context.WithoutCancel(ctx)` (Go 1.21+) preserves any initialization/issuer side effects while making
the diagnostic immune to the aborted parent — eliminating the post-abort delay without losing the
best-effort diagnostics. **This exact change and a regression on the readiness-failure path require a
narrow implementation follow-up card** (not authorized by this read-only diagnosis). Held as **Hold**
pending Owner/Luna decision; no source/test/PR/CI action taken.

## Maximum additional wait / timeout behavior

- Max additional wait after caller cancellation: **≤ 5s** (the 5s diagnostic timeout ceiling), and
  only when `waitOTLP` returned an error.
- If diagnostics themselves time out at 5s: `detail` holds whatever `DiagnosticsProject` returned
  (likely empty/partial for a non-running collector) and is appended to the original error; the
  wrapped readiness/cancellation error remains the operative failure. Resource lifecycle is unaffected
  because the collector start failed earlier (`realization.go:82`) and the instance is never returned.

## Conclusion

The 5s `context.Background()` diagnostic call **does delay cancellation by up to ~5s on the readiness
failure path only**, and it **does not obscure the original error** (only appends trailing detail). The
detached diagnostics are **defensible as best-effort** but the `Background()` choice causes an
unnecessary post-abort delay; the bounded `context.WithoutCancel(ctx)` refinement is the single,
supported, narrow follow-up. Read-only diagnosis complete; no edits, runs, or PRs performed.
