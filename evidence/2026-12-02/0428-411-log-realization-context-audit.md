# 0428-411 — Log realization context audit (Hunt42), read-only diagnosis

- Task: `t-20261202-hunt42-log-realization-context-audit` / card 0428-411
- Type: read-only review. Owned files: none. No PR.
- Develop SHA (verified `git ls-remote origin develop`): `64a16557d2a1493a15acbb8dffb464866c2471ee`
- Working tree used: `/home/marcel/dev/baseharbor-ecosystem/baseharbor` (current HEAD `491c2e47…`, develop ref `64a16557…`)
- State: COMPLETE — report artifact only, no product/test/PR/CI/runtime changes.

## Goal

Determine whether `runtimeLokiRealization.Apply`'s five-second diagnostic call from
`context.Background()` after failure delays cancellation or obscures the original
error, and whether that detached work is necessary.

## Inspection (source + existing tests, no changes)

- `internal/logs/realization.go:121-155` — `runtimeLokiRealization.Apply`:
  - `:122` `ensureProviderFiles(ctx)` — caller ctx threaded.
  - `:130` `runtime.ConfigProject(ctx, …)`, `:133` `runtime.UpProject(ctx, …)` — caller ctx threaded.
  - `:140` `waitLokiReady(ctx, …)` — caller ctx threaded.
  - `:140-150` readiness failure path (the only place in scope under review).
- `internal/logs/realization.go:140-150` — the readiness failure block:
  ```go
  if err := waitLokiReady(ctx, instance.HTTPClient, instance.Endpoint); err != nil {
      if diagnostics, ok := r.runtime.(lokiProjectDiagnostics); ok {
          diagnosticCtx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
          detail := strings.TrimSpace(diagnostics.DiagnosticsProject(diagnosticCtx, placement.Project, files.Compose, files.Env))
          cancel()
          if detail != "" {
              return LokiInstance{}, fmt.Errorf("Loki readiness: %w\n%s", err, detail)
          }
      }
      return LokiInstance{}, fmt.Errorf("Loki readiness: %w", err)
  }
  ```
- `internal/logs/query.go:19-45` — `waitLokiReady`:
  - Polls `<endpoint>/ready` every 500 ms.
  - `:37` `case <-ctx.Done(): if last == nil { last = ctx.Err() }` — on caller
    cancellation it returns `fmt.Errorf("Loki readiness: %w", ctx.Err())`, i.e. the
    original cancellation error is preserved in the chain (`errors.Is(err, context.Canceled)` holds).
- `internal/runtime/compose.go:194-216` — `Compose.DiagnosticsProject`: runs
  `compose ps -a` and `compose logs … --tail 1000` bounded by `diagnosticCtx` (5 s) and
  trims the result.
- Call chain: `internal/capability/lifecycle.go:384` `driver.Provision(ctx, …)` →
  `internal/logs/driver.go:113` `d.realization.Apply(ctx)` → `Apply` (above). The caller
  context reaches `Apply` untouched from `Execution.ProvisionAndBind(ctx)`, which owns the
  upstream cancellation (CLI `app apply`, `app up`, `baha doctor repair`, remote apply).

## Findings (file:line)

### F1 — Detached 5 s diagnostic does NOT delay caller cancellation

`waitLokiReady` at `query.go:37` observes the caller `ctx`. When the caller cancels,
`waitLokiReady` returns the wrapped `ctx.Err()` **before** line `141` is reached. The
detached `context.WithTimeout(context.Background(), 5*time.Second)` at
`realization.go:142` is only constructed on the failure path that follows an already
returned `waitLokiReady` error. Therefore:

- Maximum additional wait after caller cancellation = **0 s for the return value**: the
  error is returned immediately on cancellation; the caller never waits the 5 s.
- The 5 s diagnostic window only runs when `waitLokiReady` fails for a
  **non-cancellation** reason (timeout, non-2xx/5xx, connection error, context deadline
  from an upstream deadline that is not a cancel). In that case the caller is still alive
  and 5 s of diagnostics is additive to that failure — exactly the bounded, intentional
  cost it was designed for.

### F2 — The 5 s diagnostic does NOT obscure the original error

The success branch at `realization.go:145-146` concatenates the detail onto the original:
`fmt.Errorf("Loki readiness: %w\n%s", err, detail)`. The `%w` original error — including
`context.Canceled`/`context.DeadlineExceeded` on cancellation — stays first and remains
discoverable via `errors.Is`/`errors.As`. The empty-detail branch (`:149`) keeps the plain
`%w` wrap. The original error is never replaced or swallowed.

### F3 — Systematic `context.Background()` probe (low severity, already known)

`realization.go:142` is one of many `context.WithTimeout(context.Background(), …)` probe
sites (HV42 finding F5, e.g. `internal/telemetry/otlp.go:726`,
`internal/runtimeobservability/observer.go:250`, `internal/traces/tempo.go:360`). Here it
is **appropriate**: the diagnostics are a bounded, best-effort enrichment that must run to
completion regardless of caller cancellation (it enriches a failure that the caller is
already aborting), so deriving from the caller `ctx` would be wrong. It is intentionally
detached, not a cancellation bug.

## Necessity

The detached 5 s diagnostic is **necessary and correct**: it gives the operator concrete
`compose ps`/`logs` evidence for a Loki readiness failure that would otherwise surface as a
generic `context deadline exceeded`/`connection refused`. It is scoped to the failure path,
bounded to 5 s, and appended (never replacing) the original error.

## Disposition

**No product change.** The audit is read-only and the behavior is correct:
cancellation returns promptly (0 s added wait) and the original error is preserved. The
`context.Background()` probe is intentional, not a defect. No follow-up card is
authorized — `context.WithoutCancel`/`context.WithTimeout(ctx,…)` would regress the
intended fail-safe enrichment. (HV42 F5's general `context.Background()` audit is a
separate, broader concern already tracked there; it is out of scope for this Loki-only card.)

## Evidence

- Report: `coordinator/evidence/handoff-2026-12-02/0428-411-hunt42-loki-realization-diagnosis.md`
- Source: `baseharbor/internal/logs/realization.go:140-150` (`realization.go:142`),
  `internal/logs/query.go:19-45`, `internal/runtime/compose.go:194-216`.
- Callers: `internal/capability/lifecycle.go:384`, `internal/logs/driver.go:113`.
- Existing tests (unchanged): `internal/logs/topology_guard_test.go`.
- Precedent analog: 0428-408.
- Develop SHA: `64a16557d2a1493a15acbb8dffb464866c2471ee`.

## Cleanliness

- Read-only: no source/test/PR/CI changes, no test run, no build, no runtime launch.
- No containers/compose started. No subagents (AGENTS 4.8).
