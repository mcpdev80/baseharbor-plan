# 0428-416 · Rootless setup cleanup audit — read-only diagnosis

- **Card:** 0428-416 (`t-20261202-rootless-setup-cleanup-context-audit`), owner `w592-0428-416-rootless`
- **Type:** review (read-only). No PR, no source/test/build/CI/runtime.
- **Reported by:** worker `w592-0428-416-rootless`
- **Date:** 2026-12-02
- **Develop SHA (baseharbor):** `64a16557d2a1493a15acbb8dffb464866c2471ee`
- **File under audit:** `cmd/baha/rootless_bootstrap.go`, func `runApprovedRootlessSetup` (lines 217–261)

## 1. Target: the function and its callers

`runApprovedRootlessSetup` (`cmd/baha/rootless_bootstrap.go:220`) executes exactly the
disclosed setup steps. The `defer` cleanup is at lines 234–240.

Call chain:
- `rootlessBootstrap` (line 152): `runApprovedRootlessSetup(ctx, …, runRootlessSetupStep, exec.LookPath)`.
- `runRootlessSetupStep` (line 35) → `newRootlessSetupCommand` (line 53) → `exec.CommandContext(ctx, …)`.

The caller passes the CLI's ambient `ctx` down through both the setup step and, separately,
the deferred restoration.

## 2. The cleanup path (exact source)

```go
if needsInstall {
    // Rootless setup may switch the CLI context. Preserve the caller's
    // default context even if the setup tool exits with an error.
    defer func() {
        restoreCtx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
        defer cancel()
        if err := run(restoreCtx, in, io.Discard, "docker", "context", "use", "default"); err != nil {
            resultErr = errors.Join(resultErr, fmt.Errorf("restore Docker context after setup: %w", err))
        }
    }()
    if err := run(ctx, in, out, "dockerd-rootless-setuptool.sh", "install", "--force"); err != nil {
        return fmt.Errorf("configure Rootless Docker: %w", err)
    }
}
```
(`rootless_bootstrap.go:231–243`)

Key facts:
- `restoreCtx` is derived from `context.Background()`, **not** from the caller's `ctx`.
- It is bounded by `context.WithTimeout(..., 10*time.Second)` → **10 second** restoration window.
- The restoration only runs when the setup tool **exits with an error** (the `defer` fires on
  the `return` at line 242 after the tool failed). On the success path the final explicit
  `docker context use default` at line 257 already restores the context; the deferred block is
  redundant there.
- The restoration error is joined into the returned error (`errors.Join`), so the caller still
  sees both `configure Rootless Docker` and `restore Docker context after setup`.

## 3. Caller-cancellation / failure paths (traced)

### 3a. Setup tool itself is cancelled (e.g. CLI context cancelled, Ctrl-C)
`exec.CommandContext(ctx, …)` (line 53, `ctx` = caller's ctx) sends `SIGTERM` to the setup tool
on cancellation. The tool dies, returns non-nil, the `defer` fires, and the 10s detached
restoration runs.

- **Cleanup safety:** ✓ yes — the `defer` always runs on the `return` path, regardless of whether
  the setup tool succeeded, failed, or was cancelled. The cleanup is guaranteed to execute.
- **Caller-lifetime question:** The cleanup uses `context.Background()` + its own 10s timeout, so
  it does **not** stop when the caller's `ctx` is cancelled. It runs to completion of the 10s
  window even after caller cancellation.

### 3b. Setup tool returns an error (partial failure, non-zero exit)
Same as 3a: tool fails → `defer` fires → 10s detached restoration → error joined into result.
The original `configure Rootless Docker: %w` error is **preserved** and combined with any
restoration failure via `errors.Join`.

## 4. Maximum cleanup delay / caller-lifetime bound

- **Maximum cleanup delay:** **10 seconds** (`context.WithTimeout(..., 10*time.Second)`, line 235).
  If the restoration command (`docker context use default`) hangs, it is hard-killed at 10s.
- **Can cleanup exceed the caller's expected operation lifetime?** **Yes.** Because the cleanup
  context is detached from the caller's `ctx` (derived from `context.Background()`), cancellation
  of the caller does **not** abort the restoration. If a user cancels the setup, the 10s
  `docker context use default` still runs to completion. This is **intentional by design** — the
  inline comment (lines 232–233) states the purpose: *"Preserve the caller's default context even
  if the setup tool exits with an error."* After a cancelled/failed setup the CLI context may have
  been switched by the setup tool; leaving it on the new (possibly broken) context would degrade
  every subsequent docker command. So restoring `default` is the correct, caller-visible behavior,
  not a lifetime bug.

## 5. What state remains if restoration itself times out

If `docker context use default` times out or fails within 10s:
- The restoration error is joined into the returned error (line 238), so the failure is surfaced.
- No further cleanup is attempted (no retry, no secondary fallback).
- The CLI context may remain on the tool-switched context; the caller (`rootlessBootstrap`) then
  returns an error and the engine-verification at lines 155–159 is skipped.
- No partial files, sockets, or services are left in an unrecoverable state by the design: the
  rootless Docker user service was only *enabled*, not started (start happens later at line 246),
  so the worst residual state is a switched CLI context, which the error surface makes visible.

## 6. Existing test coverage (current develop)

- `TestRootlessSetupContextRestoreFailureIsReported` (`cmd/baha/rootless_bootstrap_test.go:205`)
  drives `runApprovedRootlessSetup` with a `docker context use default` that fails and asserts (a)
  the returned error contains `"restore Docker context"` and (b) the restore call runs **last**
  (`called[len(called)-1] == "docker context use default"`). This covers the failure/restore path.
- `TestApprovedRootlessSetupCommandSequence` (`:117`) covers the successful command sequence.
- `TestRootlessSetupPartialFailuresNeverRunUnapprovedFallback` (`:160`) and
  `TestRootlessSetupMissingUIDMapAfterInstallFailsClosed` (`:190`) cover partial-failure closing.

No existing test asserts the cancellation/lifetime behavior (detached 10s cleanup after caller ctx
cancellation), but the read-only scope does not require adding one.

## 7. Disposition

**No product change required.**

Rationale:
- The cleanup **is guaranteed** after cancel/failure: the `defer` runs on every return path and the
  restoration is bounded to a 10s window off `context.Background()`.
- Cleanup **exceeding the caller's expected operation lifetime is correct, not defective**: it uses
  a detached, self-bounded context so a switched CLI context is always restored, which is the
  caller-visible safety contract documented in the inline comment.
- The original setup error is preserved and combined with restoration failures via `errors.Join`.

The only optional, bounded follow-up (implementation **hold** unless a regression is observed):
- A regression test that, when the setup-tool seam is cancelled, still observes a final
  `docker context use default` invocation within 10s. This documents the lifecycle contract.
  - Write set (only if accepted): append to `cmd/baha/rootless_bootstrap_test.go` using a cancellable
    context whose cancellation coincides with the setup-tool call; assert the deferred restore still
    runs. No source change to `rootless_bootstrap.go` is needed.

This diagnosis does not authorize implementation, acceptance, or merge.
