# 0428-402 — Observer probe context audit (Hunt42, read-only)

- Card: `t-20261202-hunt42-observer-probe-context-audit` (`0428-402`), owner `w568-0428-402-observerprobe`.
- Type: read-only diagnosis. No source/test/PR/CI/runtime changes. No subagents.
- Report generated: 2026-12-02.

## Target SHA

- Current develop: `64a16557d2a1493a15acbb8dffb464866c2471ee` (verified `git show <sha>:internal/runtimeobservability/observer.go`, non-test source).
- Board head: `fe40eb12e44`; baseharbor-plan evidence origin main head used for the report path.

## Probe entry point and caller lifecycle

Probe exporter goroutine and its context origin:

- `internal/runtimeobservability/observer.go:129` — `go observer.runTraceExporter()`.
- `internal/runtimeobservability/observer.go:248-260` — per-pump export loop:

  ```go
  func (o *Observer) runTraceExporter() {
      for event := range o.traceQueue {
          ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
          err := o.exportTrace(ctx, event)
          cancel()
          if err != nil {
              o.traceDropped.Add(1)
              o.writeExportError(err)
          }
      }
  }
  ```

- The 5 s bound is `context.Background()`-derived (`:250`), i.e. an independent
  wall-clock timeout. It is **not** derived from any caller context.
- `traceQueue` is a bounded `chan traceEvent` of depth 256 (`:93`). When full,
  `Wrap` (`:174`) drops with `o.traceDropped.Add(1)` and returns immediately — the
  request path never blocks on the exporter.
- The exporter goroutine terminates only when `traceQueue` is closed (`range` over
  the channel). There is no `context.CancelFunc`, no `Close()`/`Stop()` method, and
  no `ctx.Done()` select. It is a process-lifetime goroutine.

Callers (`internal/controlplaneruntime/server_run.go:132` component `runtime-broker`,
`internal/runtimeexecutor/server.go:115` component `runtime-executor`) create the
observer in-process, register `observer.Wrap(mux)` as the HTTP handler, and run the
server via `serveControlPlaneServers`. Server shutdown on `ctx.Done()` performs a
graceful `server.Shutdown(shutdownCtx)`; it shuts down HTTP listeners and idle
connections only — it does **not** close `traceQueue` or cancel the exporter
goroutine. No caller wires the observer into any process-shutdown lifecycle.

## Answer to the audit question

**Can the probe outlive the caller operation? — Yes.**
The exporter's context is `context.Background()`-derived (`observer.go:250`), so a
caller operation (a request, or the caller goroutine that invoked `Wrap`/server run)
**cannot** cancel the probe via caller cancellation. The 5 s bound is the only
limitation, and it is a self-contained deadline for the single `exportTrace` call.
The goroutine itself has no caller-cancellation signal at all, so it runs for the
lifetime of the process.

**Is the outlive user-visible? — No.**
The outlive is observable in the trace stream (the exporter is never interrupted by
caller cancellation), but it has **no user-visible consequence**:

1. The request path never blocks on the exporter. `Wrap` selects on a full queue
   (`observer.go:174`) and drops instead of waiting, so a request's latency, status
   code, and request/error/duration counters are unaffected by the probe.
2. The 5 s deadline already bounds any single export; on failure the span is
   recorded as dropped (`traceDropped`) and a warning log is written
   (`writeExportError`), so there is no unbounded delay and no hang.
3. There is no shared/persisted probe state that a leaked 5 s export could corrupt
   or expose to a later caller. Each `traceEvent` is a self-contained payload.
4. Shutdown is not delayed by the probe: `server.Shutdown` never waits on the
   exporter goroutine (it is not a tracked resource), so process teardown latency is
   unchanged. The only leaked resource on process exit is one goroutine with one
   buffered channel — already the existing process-lifetime shape; nothing grows.

The only concrete side effect of `context.Background()` is at the exporter boundary:
a *very* slow or hanging OTLP endpoint is bounded by the 5 s deadline, but that
deadline is independent of caller cancellation — meaning a caller could cancel while
an export is already in flight and the export still runs to its own 5 s completion.
This is a lifecycle-observation gap, not a correctness/hang/leak defect. Card
`0428-314` already dispositioned the separate explicit-cancel leak; this finding is
narrowly about caller-cancellation semantics at `:250`.

## Disposition

**Narrow implementation follow-up** — not a defect with a user-visible regression,
but a real lifecycle-observation gap worth bounding. The `runTraceExporter`
goroutine should be cancellable so graceful process shutdown stops in-flight
exports instead of letting a single `context.Background()`-scoped 5 s export
outlive shutdown.

Exact write set (candidate):

- `internal/runtimeobservability/observer.go`:
  - Add `cancelCtx context.Context` + `cancel context.CancelFunc` fields to
    `Observer`; capture them in `NewFromEnvironment` right after
    `go observer.runTraceExporter()` (`:129`).
  - Change `:250` to `ctx, cancel := context.WithTimeout(o.cancelCtx, 5*time.Second)`
    so the probe deadline is scoped to the observer's (cancelable) context.
  - Add an exported `func (o *Observer) Stop()` that calls `o.cancel()`; call
    `defer observer.Stop()` (or add to the existing shutdown path) in
    `internal/runtimeexecutor/server.go` and
    `internal/controlplaneruntime/server_run.go` shutdown paths (before/alongside
    `server.Shutdown`).
- Tests (regression, in `internal/runtimeobservability/observer_test.go`):
  - A test that after `observer.Stop()`, an in-flight `exportTrace` against a slow
    endpoint returns promptly (context cancelled) rather than running its full
    5 s deadline.
  - A test asserting the exporter honors a cancelled context (export fails fast with
    `context.Canceled`), guarding against a reintroduction of unbounded
    `context.Background()`-scoped probing.

Expected regression form if omitted: a cancelled caller / process shutdown no
longer stops the 5 s export; the exporter keeps running to its `Background`-scoped
deadline, and no `Stop()` exists to terminate it.

## Notes for follow-up card

- Do not reintroduce the `0428-314` explicit-cancel leak hypothesis (already
  dispositioned). Keep scope to caller-cancellation + shutdown lifecycle.
- No product change is authorized by this diagnosis. The above is a bounded
  recommendation with exact `file:line` and regression form for a follow-up card.
- Out of scope for this card: source/test edits, builds, test runs, CI, PR
  operations, runtime launches.
