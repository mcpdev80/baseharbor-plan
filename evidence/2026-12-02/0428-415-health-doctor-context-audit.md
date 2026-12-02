# 0428-415 · Health doctor context audit — read-only diagnosis

- Task: `t-20261202-health-doctor-context-audit` (board 72f3150), Hunt H-V42, review type, v0.4.28
- Lane: `w591-0428-415-healthdoctor` (Luna-Disposition 2598), read-only, no PR, no owned files
- Report author: worker, read-only diagnosis; report artifact only
- Current develop SHA: `64a16557d2a1493a15acbb8dffb464866c2471ee`
- Source pinned at: `internal/health/doctor.go#L55-L115` (commit 64a16557d2)

## Goal

Determine whether the health doctor's three runtime checks created from `context.Background()`
honor the doctor's overall command lifetime, or can keep running after the caller stopped waiting.

## Per-check context map (file:line → timeout → caller → cancellation behavior)

The three `context.Background()` contexts in `internal/health/doctor.go` are created at:

| Check | Context line | Timeout | Caller | Cancellation behavior |
| --- | --- | --- | --- | --- |
| `checkContainerRuntime` (docker/podman `info`) | `doctor.go:70` | 5 s | `Doctor()` (line 31) | `context.WithTimeout(context.Background(), 5s)`; `exec.CommandContext`; hard 5 s bound on the OS call. |
| `checkRuntimeOrchestration` (podman Quadlet / docker compose) | `doctor.go:86` | 5 s | `Doctor()` (line 34) | `context.WithTimeout(context.Background(), 5s)`; `exec.CommandContext` + `defer cancel()`. |
| `checkPostgres` (TLS + readiness query) | `doctor.go:101` | 3 s | `RuntimeChecksForFiles()` (line 59) | `context.WithTimeout(context.Background(), 3s)`; `pgx.Connect(ctx, ...)` + `SELECT 1`. |

Note: `checkOpenBao` at `doctor.go:131-165` does not accept a caller context. However, `NewHTTPClientForPolicy` returns an `http.Client` with a 10-second `Timeout` (`internal/serviceaccess/http_gateway.go:585` at the audited SHA), so the OpenBao request is bounded even though caller cancellation does not propagate. This was outside the cited line range but is relevant to the late-running check question.

## Effective command boundary

`internal/health/doctor.go` `func Doctor()` is the legacy probe entry. It is **dropped** in the
control-plane command path:

- `cmd/baha/control_plane_operations.go:151-180` (`collectControlPlaneDoctorChecks`) builds its own
  `[]health.Check` from the effective Target, calls `RuntimeChecksForFiles(files)` for the postgres/openbao
  probes, `PodmanRuntimeDoctorChecks` for podman, and a `Core Identity` probe with a **local**
  `context.WithTimeout(ctx, 10s)` at `control_plane_operations.go:238-243`.
- The `health.Doctor()` legacy default-local runtime probes are explicitly omitted by comment at
  `control_plane_operations.go:152-154` and `:170-178`.
- Command entry: `cmd/baha/doctor.go:35` `doctorCommand(ctx, ...)`, invoked from
  `cmd/baha/commands.go:129-135` (`Run: func(ctx, ...)`), whose root context is created in
  `cmd/baha/main.go:74`: `ctx, cancel := context.WithCancel(context.Background())`, and at
  `main.go:155` `rootCommand().Execute(ctx, ...)`.

## Cancellation analysis

1. **Each check's own bound.** The three cited `context.Background()` checks have hard bounds of
   5 s / 5 s / 3 s. `checkOpenBao` does not accept a caller context, but its `http.Client` is
   created by `NewHTTPClientForPolicy` with `Timeout: 10 * time.Second`
   (`internal/serviceaccess/http_gateway.go:585` at the audited SHA).

2. **Caller cancellation propagation.** `Doctor()` takes no `ctx`, so caller cancellation does not
   reach the legacy checks. The current CLI control-plane path also invokes `checkPostgres` and
   `checkOpenBao` through `RuntimeChecksForFiles`; both run synchronously in sequence. A cancellation
   during those checks does not abort them, but their network work is bounded to 3 s plus 10 s.

3. **Late-running behavior.** The current control-plane path does not call the legacy
   `checkContainerRuntime` or `checkRuntimeOrchestration` functions. Its Postgres and OpenBao probes
   run synchronously; there is no goroutine or fan-out, and no check continues in the background after
   the aggregation returns. The command can nevertheless keep executing after caller cancellation
   while those synchronous probes finish.

4. **Maximum time after caller cancellation.** In the current control-plane path, the relevant
   sequential probes can consume at most 13 seconds (Postgres 3 s + OpenBao HTTP client 10 s), plus
   synchronous local setup and aggregation overhead. If the legacy `Doctor()` function were called,
   its cited checks remain individually bounded at 5 s / 5 s / 3 s; its runtime readiness path also
   includes the 10-second OpenBao HTTP client bound. No unbounded HTTP request was found.

## Answer to the task question

Caller cancellation does not propagate to the legacy `Doctor()` checks or to the current
`RuntimeChecksForFiles` probes. The current CLI path can therefore continue synchronously for up to
13 seconds of Postgres/OpenBao probe time after cancellation, plus local setup overhead; no background
check survives the returned aggregation. Each cited command/database probe is bounded, and the OpenBao
request is bounded by the shared client's 10-second timeout.

## Disposition

**No product defect requiring implementation. No follow-up card.** The checks deliberately aggregate
health results synchronously, and the measured cancellation delay is bounded (up to 13 seconds for the
current Postgres/OpenBao path). The report found no leaked goroutine, unbounded request, or stale result
reported after the aggregation returns. The read-only contract does not authorize implementation.

## Regression shape (if a follow-up were ever approved)

If a maintenance follow-up later bounds `checkOpenBao` or threads a `ctx` into `Doctor()`, the regression
would assert: each check's deadline is honored (deadline exceeded → FAIL, not hang), caller cancellation
propagates to in-flight DB/HTTP/exec calls, and no goroutine outlives the `[]Check` aggregation. No test
was added (read-only scope).

## Evidence

- `internal/health/doctor.go:55-165` (committed 64a16557d2) — the three `context.Background()` contexts at
  lines 70, 86, 101; `Doctor()` signature at line 26 (no ctx); `checkOpenBao` at 131 (no deadline).
- `cmd/baha/control_plane_operations.go:116-253` — `inspectControlPlaneDoctor` /
  `collectControlPlaneDoctorChecks`; the dropped `health.Doctor()` legacy probes (comment at 152-154,
  170-178); `Core Identity` local `context.WithTimeout(ctx, 10s)` at 238-243.
- `cmd/baha/commands.go:125-135` — `doctor` command `Run(ctx, ...)`.
- `cmd/baha/main.go:74` — `ctx, cancel := context.WithCancel(context.Background())`; `:155`
  `rootCommand().Execute(ctx, ...)`.
- `internal/health/doctor.go:1` imports; no goroutine/`go func` fan-out in the health check path.
- `internal/serviceaccess/http_gateway.go:585` (`NewHTTPClientForPolicy`): shared HTTP client enforces a 10-second request timeout.
- No existing unit test for `internal/health` probe functions (`internal/health/` contains only
  `doctor.go` and `podman_doctor.go`).
