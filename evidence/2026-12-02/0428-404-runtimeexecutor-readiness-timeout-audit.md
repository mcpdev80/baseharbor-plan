# 0428-404 — Runtime Executor Readiness/Timeout Audit (Hunt42)

- **Card:** 0428-404 · `t-20261202-hunt42-runtimeexecutor-readiness-timeout-audit` (review, area/runtime, release v0.4.28)
- **Lane:** `w571-0428-404-readinesstimeout` (read-only Hunt42, Luna-Disposition 2531)
- **Develop SHA inspected:** `64a16557d2a1493a15acbb8dffb464866c2471ee` (origin/develop)
- **Plan board SHA:** `ef2097bdad8c31b099744aa463466dcc2311a537` (origin/main)
- **Scope (per mission):** read-only; ONLY `internal/runtimeexecutor/server.go` and its request/probe deadlines. No edits, no PR, no CI, no runtime launches.

## Goal

Determine whether the request/probe deadlines in `internal/runtimeexecutor/server.go` produce a user-visible liveness/cancellation/timeout defect.

## Traced request/response path

1. `Run` registers `GET /readyz` at `server.go:104`.
2. Each request creates a derived context:
   `server.go:105` — `checkCtx, cancel := context.WithTimeout(r.Context(), 3*time.Second)`
   `server.go:106` — `defer cancel()`.
3. The bounded context is passed to the resource check:
   `server.go:107` — `if err := resources.Check(checkCtx); err != nil { ... 503 ... }`
   `server.go:112` — `writeJSON(w, http.StatusOK, map[string]string{"status": "ready"})`.
4. `resources.Check` (`objectstorage/runtime_resources.go:66`) issues a single signed S3 `GET` via
   `signedS3Request(ctx, ...)` and returns an error on transport failure or non-200
   (`runtime_resources.go:70-76`). It is a single, small, read-only probe against the
   SeaweedFS runtime endpoint.
5. Caller side: `cmd/baha/onboarding_managed_service.go:163-167` builds an `http.Client{Timeout: 2 * time.Second}`
   and issues the `/readyz` GET. Onboarding is therefore bounded by the *smaller* of the two deadlines
   (~2 s client-side vs the 3 s server-side cap).

## Effective deadline calculation

- **Server side:** `context.WithTimeout(r.Context(), 3s)` expires `checkCtx` 3 s after request receipt.
  `context.DeadlineExceeded` from `Check` is returned and mapped to `503 "provider not ready"`
  (`server.go:107-111`).
- **Client side:** onboarding probes with a 2 s `http.Client.Timeout`.
- No other caller was found in the current develop tree that drives this executor `/readyz` directly
  (grep of `internal/runtimeexecutor/`, `cmd/baha/` and `internal/objectstorage/` shows no other
  live caller of this server's `/readyz`). The broker `/readyz` (`runtimebroker`) is a separate handler
  and out of scope here.

## Defect assessment

**Verdict: NO user-visible defect supported at the current SHA.**

- **Cancellation honored correctly.** The handler derives `checkCtx` from `r.Context()`
  (`server.go:105`). When the client disconnects or the parent request is cancelled,
  `r.Context().Done()` fires, which propagates into `checkCtx`, so the in-flight S3 probe is
  cancelled promptly. There is no detached/parent-less context; cancellation is not swallowed.
- **3 s cap is a correctness bound, not a false-ready / false-unready bug.**
  - *False-ready:* the handler only writes `200 ready` on an explicit `Check` success
    (`server.go:112`). The 3 s cap can never turn a failure into readiness.
  - *False-unready from the cap itself:* `Check` is a single small GET. A 3 s ceiling is ample for a
    healthy SeaweedFS `GET` (sub-second on the loopback/S3-mock paths used in tests), so the deadline
    is not reachable under normal readiness. The cap only trips when the dependency is actually slow or
    unreachable — which is exactly when `503` is the correct response.
  - *Delayed shutdown:* this `/readyz` probe is not on the shutdown path. Graceful shutdown uses
    `cfg.shutdownTimeout()` (default 10 s, `server.go:68-73`) and `server.Shutdown(shutdownCtx)`
    (`server.go:156-161`); the 3 s readiness budget does not affect it.
- **Client/server timeout asymmetry is not a defect.** Onboarding's 2 s client timeout is simply the
  tighter bound; the server's 3 s still bounds the probe. No request path lets the 3 s cap cause a
  hang (the probe either returns or is cancelled) or a wrong readiness verdict.

The H-V42 finding (F6) flagged the inline `3*time.Second` as worth assessing for contract clarity. The
contract is well-formed: bounded by the incoming request, capped at 3 s, returns an error on timeout,
maps error → `503`, success → `200 ready`. No liveness, cancellation, or timeout contract is violated.

## Existing test references (read-only; not run)

- `internal/runtimeexecutor/client_test.go` drives the real `Check()` `/readyz` route over mTLS, with a
  dedicated `checkReachedRecorder` and mutation-control negatives verifying the exact route `Check()`
  drives (e.g. `TestCheckNegativesObserveReadyRoute`, `TestCheckNegativesWrongRecorderMutationControl`).
- `internal/runtimeexecutor/compose_test.go:36` pins the executor `/readyz` URL.
- `internal/objectstorage/runtime_resources.go:70-76` — `Check` returns an error on transport failure or
  non-200; a single S3 GET. No dedicated unit test pins the 3 s readiness budget (none required at this
  SHA, since the budget is correct by construction).

## Disposition

**Hold — no product change.** The readiness/timeout contract in `internal/runtimeexecutor/server.go:104-113`
is correct and user-defect-free at develop `64a16557d2`. The inline `3*time.Second` is a legitimate
correctness bound (bounded by the incoming request, error → `503`, never a false-ready).

**Recommended follow-up (optional, non-urgent, read-only improvement only):** expose the 3 s readiness
budget as a named package constant / `Config.ReadyTimeout` for clarity and future tunability. This is a
readability/refactor suggestion only; it is **not** required to fix a defect and must not be bundled as a
silent scope expansion into any implementation lane. If an implementation lane is opened, the exact write
set would be:

- **Write set:** `internal/runtimeexecutor/server.go` — replace the literal `3*time.Second` with
  `cfg.ReadyTimeout` (add `ReadyTimeout time.Duration` to `Config`, defaulting to `3 * time.Second` in
  a `readyTimeout()` accessor mirroring `shutdownTimeout()` at `server.go:68-73`), and
  `internal/runtimeexecutor/server_test.go` / `client_test.go` — add a test asserting the default is
  `3 * time.Second` and that a slow `Check` returns `503` when the derived context expires.
- **Expected regression form to guard:** a readiness probe that is slower than the bound must still
  return `503 "provider not ready"` (server.go:107-111); a fast probe returns `200 ready`
  (server.go:112); client cancellation still cancels the in-flight probe.

## Evidence of read-only compliance

- No source/test/PR/CI edits; no runtime launches. Changes read exclusively via
  `git show`, `git grep`, and local file reads at develop SHA `64a16557d2`.
- No subagents, no delegation.
