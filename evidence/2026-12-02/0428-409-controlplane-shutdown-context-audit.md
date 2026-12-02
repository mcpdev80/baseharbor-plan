# 0428-409 — Control-plane shutdown context audit (Hunt42, READ-ONLY diagnosis)

- **Lane:** w580-0428-409-ctrlplane
- **Card:** t-20261202-hunt42-controlplane-shutdown-context-audit (0428-409), type `review`, release v0.4.28
- **Disposition by:** Luna (coordinator disposition 2559); read-only, no product change written
- **Date:** 2026-12-02

## Source pinned
- Cited evidence: `internal/controlplaneruntime/server_run.go` L492–529 at develop `64a16557d2a1493a15acbb8dffb464866c2471ee` (live `origin/develop`).
- Reviewed working tree: baseharbor HEAD `491c2e47d17ad52c6fda9c9a72a3cf111c1b610a` (`server_run.go` + `server.go`). Byte-identical at the target region (L477–529 and `shutdownTimeout()`); the cited develop SHA matches live remote `origin/develop`.
- Test evidence: `internal/controlplaneruntime/server_integration_test.go` `TestControlPlaneRuntimeLifecycle` (healthz/readyz/401, then `cancel()`).

## Trace: parent cancellation through both shutdown calls
`Run(ctx, cfg, store, …)` (server.go:175) builds the handler, control-plane server and docs server and calls
`serveControlPlaneServers(ctx, cfg, server, docsServer, docsErrCh, connectorErrors)` (server.go:206). The run goroutine's
`ctx` is the parent run context; when the process signals cancel it, `ctx` is canceled inside `serveControlPlaneServers`.

`serveControlPlaneServers` (server_run.go:477) runs the control-plane listener in a goroutine (L483–490) and then `select`s
over three error channels (`connectorErrCh`, `errCh`, `docsErrCh`) plus `<-ctx.Done()`. On parent cancellation it takes the
`<-ctx.Done()` branch (server_run.go:519–528):

```go
case <-ctx.Done():                       // server_run.go:519
    shutdownCtx, cancel := context.WithTimeout(context.Background(), cfg.shutdownTimeout()) // L520
    defer cancel()
    if err := server.Shutdown(shutdownCtx); err != nil {   // L522
        return fmt.Errorf("shutdown control-plane server: %w", err)
    }
    if err := shutdownDocs(); err != nil {                  // L525
        return fmt.Errorf("shutdown runtime docs server: %w", err)
    }
    return <-errCh                                          // L528
```

`shutdownDocs` (server_run.go:492–499) is a closure that builds its own
`context.WithTimeout(context.Background(), cfg.shutdownTimeout())` (L496) and calls `docsServer.Shutdown`. Both closures
create **fresh parent-derived (detached) timeout contexts via `context.Background()`, never inheriting `ctx`**. So the
parent run context is not consulted during shutdown.

Ordering: control-plane server first (L522), then docs server via `shutdownDocs()` (L525) — **sequential**, not parallel.

## Aggregate maximum delay
Per-server bound = `cfg.shutdownTimeout()` (server.go:168–173):
```go
func (c Config) shutdownTimeout() time.Duration {
    if c.ShutdownTimeout <= 0 {
        return 10 * time.Second   // production default when unset
    }
    return c.ShutdownTimeout
}
```
- Sequential worst case = control-plane server (up to `S`) + docs server (up to `S`) = **2·S**.
- With the default `S = 10 s`, aggregate worst-case shutdown = **20 s**.
- The cited "5-second contexts" framing does not match the code: the timeout is `cfg.shutdownTimeout()`, default **10 s**
  (not 5 s). A parallel execution would bound the total at a single `S` (10 s); the code does **not** parallelize.

## Error / timeout behavior (exact)
- `Serve`/`Shutdown` timeout errors are **propagated, not lost**: the `ctx.Done()` branch wraps and returns
  `server.Shutdown` errors (L522–523) and `shutdownDocs` errors (L525–526) via `fmt.Errorf("...: %w", …)`.
- `errCh` (control-plane listener result) is collected via `return <-errCh` (L528); the listener goroutine always sends
  (nil on `http.ErrServerClosed`, or the real error), so no result is dropped.
- The other three select branches (`connectorErrCh`, `errCh` non-closed, `docsErrCh`) deliberately swallow shutdown
  errors with `_ =` — an intentional scope choice, not the cancellation path.

## Disposition: NO DEFECT — no product change
**Not a defect, no follow-up.**
- **Bounded:** each `Shutdown` is hard-capped at `cfg.shutdownTimeout()` via a detached `context.WithTimeout`, so shutdown
  can never exceed one server timeout; total is at most `2·S` (≈20 s default). Shutdown stays within the process lifecycle
  and does not exceed its intended budget.
- **Detached contexts are necessary:** `ctx` is already canceled (`<-ctx.Done()`), so inheriting it would make
  `server.Shutdown` return `context.Canceled` immediately and abort graceful drain. Deriving from `context.Background()`
  is the correct way to get a real shutdown grace period.
- **No errors lost** on the cancellation path (see above).
- **No parallel shutdown follow-up needed** beyond what the code already does: sequential `2·S` is a bounded, correct
  shutdown order (control-plane server before docs). A parallel shutdown would only shave time, not fix a contract
  violation; it is out of scope for this review.

## Regression form (for any future parallel-shutdown change, not implemented here)
- Extend `server_integration_test.go:TestControlPlaneRuntimeLifecycle` to assert `Run` returns well under `2·S` (e.g.
  `< 1.5·S` or `< 15 s at default 10 s`) after `cancel()`, so a reintroduction of a sequential `2·S` bound is caught.
- (Optional) a unit test on `serveControlPlaneServers` measuring wall-clock from `cancel()` to `errCh` return under a
  short `cfg.ShutdownTimeout`.

---
*This diagnosis does not authorize implementation, acceptance, or merge. Read-only; no source/test/PR/CI changes, no
runtime launches, no subagents (AGENTS 4.8).*
