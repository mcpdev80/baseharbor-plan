# 0428-413 · Terminal disconnect diagnosis (machine-terminal-disconnect-audit)

- Task card: `t-20261202-machine-terminal-disconnect-audit` (0428-413), read-only review.
- Anchor develop SHA (baseharbor, verified): `64a16557d2a1493a15acbb8dffb464866c2471ee`.
- State: READ-ONLY diagnosis. No source/test/PR/CI changes. No subagents.
- Follows HV42 slice finding F2 (`internal/machinehttp/terminal.go:47`), which flagged the
  `context.WithDeadline(context.WithoutCancel(streamCtx), deadline)` build as a potential
  orphaned-cancel / leak. This card narrows to the **client-disconnect / session-lifecycle**
  contract only and disposes that finding against the full trace.

## Trace: where cancellation + deadline are set

1. `internal/machinehttp/handler.go:150-156` — `ServeHTTP` wraps stream routes
   (`/streams/` and `*/events`) with `context.WithDeadline(r.Context(), streamMaxRuntime)`.
   `streamMaxRuntime = 5 * time.Minute` (`handler.go:26`). The authenticated principal
   expiry (`principal.ExpiresAt`) shortens this deadline when it is sooner.
2. `internal/machinehttp/terminal.go:41-43` — `handleTerminalOpen` derives
   `deadline := time.Now().Add(streamMaxRuntime)` (capped by `principal.ExpiresAt`), then builds
   the execution context:
   ```go
   ctx, cancel := context.WithDeadline(context.WithoutCancel(streamCtx), deadline)
   ```
   `streamCtx` comes from `authorizeStreamRequest` (`handler.go`), i.e. the `r.Context()`
   produced in step 1.
3. `internal/machinehttp/terminal_store.go:62-80` — `terminalRecord.startLifetime` owns the
   cleanup contract:
   - a `time.AfterFunc(10s)` timer cancels the record via `r.cancel()` **only if the events
     stream is not attached** (idle creation without a live client is not left running).
   - `context.AfterFunc(r.ctx, ...)` stops the timer, closes the session, removes the store
     entry, and closes the audit on **any** `r.ctx` cancellation.
4. `cmd/baha/machine_http_runtime_explorer.go:75-90` — `OpenTerminal` threads `ctx` through
   `targetsession.WithPool` + `withOrganizationEnvironment` into `explorer.Terminal(ctx, …)`.
5. `internal/runtimeexplorer/terminal.go:44` — `Service.Terminal` validates ownership and scope,
   then calls `backend.ContainerTerminal(ctx, …)`.
6. `internal/runtime/compose_terminal.go:21-25` — the concrete runtime builds the process with
   `exec.CommandContext(ctx, c.command, …)` (Compose/podman via the same `TerminalBackend`),
   i.e. **the process is bound to exactly the deadline/cancel context from step 2.**
7. `internal/runtime/terminal/process_linux.go:45-48` — `terminal.Start` wraps `ctx` in a child
   cancel and registers `context.AfterFunc(lifetime, …){ s.Close() }`, so `ctx` cancellation
   closes the session and its process.

## Finding — does a client disconnect let execution keep running?

**No. A disconnected client does not let terminal execution outlive its bound deadline.**

The `exec.CommandContext(ctx, …)` at `compose_terminal.go:21` keeps the process alive only for
the lifetime of `ctx` (the terminal's `record.ctx`). When `record.ctx` is cancelled, the
process receives `SIGKILL` (via `processSession.Close()` → `syscall.Kill(-pid, SIGKILL)`,
`process_linux.go:124`) and the session is closed.

`record.ctx` is cancelled on every relevant path:

- `handleTerminalEvents` (`terminal.go:110-130`) — the events stream reads from
  `record.session` and calls `record.ctx` on its own `r.Context()` via
  `context.AfterFunc(r.Context(), …){ record.cancel() }` (`terminal.go:130`). When the HTTP
  client disconnects, `r.Context()` is cancelled and the reader is stopped; the existing test
  `TestTerminalForeignActorExpiryDisconnectAndReplayFailClosed` asserts
  *"disconnect left idle reader running"* → fails-closed and *"disconnect did not close
  session"* → fails-closed (`terminal_test.go:225-237`).
- `handleTerminalClose` (`terminal.go:150`) and `authorizedTerminal` policy denials call
  `record.cancel()`.
- The 10s idle timer (`terminal_store.go:65`) cancels an **unattached** terminal.
- Principal expiry shortens `record.ctx` to `principal.ExpiresAt`, closing idle terminals
  (covered by the same test).

The `WithoutCancel(streamCtx)` wrapper is therefore **not** a client-disconnect escape hatch:
the returned `ctx` carries the explicit `streamMaxRuntime`/expiry deadline and its own `cancel`.
`streamCtx` (the original request context) is deliberately detached from its upstream cancel so
that a cancelled *upstream* request (e.g. the admission response path) does not tear down an
already-admitted, independently-lifecycle-managed terminal. The client's own disconnect is
handled by the per-connection `r.Context()` in `handleTerminalEvents`, not by `streamCtx`.

## Effective deadline & lifecycle contract

- **Effective deadline:** the terminal process runs until the earlier of
  (a) `streamMaxRuntime` (5 minutes, `handler.go:26`/`terminal.go:42`) or (b) the operator
  principal expiry (`principal.ExpiresAt`), whichever comes first. On disconnect the bound
  `exec` process is `SIGKILL`ed at that cancellation — not left running to the deadline.
- **Lifecycle contract:** admission detaches the terminal's execution context from the streaming
  request's cancel to grant a stable, bounded lifecycle (deadline + 10s attach timer + capacity
  limits), while a *live* events client stays bound per-connection. An idle, un-attached
  creation is reaped after 10s. This matches the code comment at `terminal_store.go:64`:
  *"Creation does not entitle a client to leave a process unattended."*

This **is the intended contract**. The `WithoutCancel` choice is a deliberate lifecycle
decoupling, not a resource leak.

## HV42 F2 disposition

F2 (`hv42-findings.md`) flagged the anonymous-parent build as an orphaned-cancel risk. Against
the full trace: the `cancel` is captured in `terminalRecord.cancel` and invoked on every terminal
lifetime end (close, policy-denied, events-stream disconnect, 10s idle, expiry) and cleared by the
`AfterFunc` that also closes the session. There is no path that admits a terminal without a
reachable cancel, and no path that leaves a process running after disconnect. **F2 is
closed-as-not-a-defect for the client-disconnect question.** (A separate, out-of-scope hardening
note: the 10s idle reaper only fires when unattached — an attached idle stream relies on the
client's `r.Context()`. This is the designed behavior, not a bug, and needs no change.)

## Disposition

**No product change / Hold — not a defect.** Client disconnect does not let terminal execution
outlive its bound deadline; the terminal lifecycle contract (bounded deadline, 10s idle reaper,
per-connection events cancellation) behaves as intended. No follow-up card warranted.

## Regression form (if the contract were ever changed)

Add/extend `terminal_test.go`: after `openTestTerminal`, simulate a client disconnect on the
attached `/events` connection and assert (1) `session.closed` fires within the test window,
(2) the bounded `record.ctx` deadline still terminates the session, and (3) the idle 10s reaper
closes an un-attached terminal. Assert no goroutine/`done` leak after disconnect.

## Source & test references

- `internal/machinehttp/handler.go:26` (`streamMaxRuntime`), `:150-156` (stream deadline wrap)
- `internal/machinehttp/terminal.go:41-43` (deadline + `WithoutCancel` build), `:122-130`
  (events per-connection cancel), `:150` (close cancel)
- `internal/machinehttp/terminal_store.go:62-80` (10s idle reaper + `AfterFunc` close/cleanup)
- `cmd/baha/machine_http_runtime_explorer.go:75-90` (`OpenTerminal` ctx threading)
- `internal/runtimeexplorer/terminal.go:44` (`Service.Terminal` → `ContainerTerminal`)
- `internal/runtime/compose_terminal.go:21-25` (`exec.CommandContext(ctx, …)`)
- `internal/runtime/terminal/process_linux.go:45-48`, `:117-128` (`Start` bind + `SIGKILL` close)
- `internal/machinehttp/terminal_test.go:183-237` (`TestTerminalForeignActorExpiryDisconnectAndReplayFailClosed`)
- Evidence cross-ref: HV42 F2, `hv42-findings.md` (flagged but not a defect)

## Cleanliness

- Read-only: no source/test/PR/CI changes, no runtime launches.
- No subagents/delegation.
