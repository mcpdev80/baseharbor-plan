# 0428-412 — Go development adapter diagnostic-context audit (H-V42, read-only)

- Task card: `t-20261202-goadapter-diagnostic-context-audit` (board 0428-412)
- Lane: `w606-0428-412-412audit`
- Execution: **read-only**. Owned files/areas: none. No source/test edits, no
  commits, no CI, no PR operations, no runtime launch, no subagents.
- Measured develop SHA: `df7b974c0a3c4dc67d7595465f27bc710509acb8`
  (`origin/develop`, 2026-12-02). Anchor `64a16557d2a1493a15acbb8dffb464866c2471ee`
  (the SHA the card evidence cites) is present locally and
  byte-identical for this file.
- File inspected: `internal/development/goadapter/adapter.go`
  (working-tree HEAD `491c2e47d17ad52c6fda9c9a72a3cf111c1b610a`; identical at
  `64a16557d2`).
- Report artifact only. This diagnosis does not authorize implementation,
  acceptance, or merge.

## Goal (restated from the card)

Determine whether the Go development adapter's five-second diagnostic call from
`context.Background()` after an apply failure delays cancellation or obscures the
original error, and whether detaching diagnostics is necessary in this
development-only path.

## Finding — the "5s Background diagnostic after apply failure" does not exist in this adapter

The anchor the card points to, `internal/development/goadapter/adapter.go:314`,
is **not a five-second `context.Background()` diagnostic probe** at the current
develop, at the referenced SHA `64a16557d2`, or in any reachable commit. It is
the string literal on line 314:

```go
b.WriteString("\tstartup, cancel := context.WithTimeout(context.Background(), 15*time.Second)\n\tdefer cancel()\n")
```

This is the **generated** `main.go` template for the *scaffolded application's*
`main()` startup, bounded to `15*time.Second` (the card's prose said `25*time.Second`;
the pinned anchor `64a16557d2` carries `15*time.Second`). It is **generated code**
materialized into a separate binary by `Bootstrap`; it is neither executed nor
reachable inside the BaseHarbor process.

Read-only verification performed (no source changes):

1. `grep` of `internal/development/goadapter/*.go` for `context.Background()`,
   `5 * time.Second`, `5*time.Second`, `diagnostic`, `WithTimeout`:
   - `context.Background()` appears only at `adapter.go:179`
     (`Validate()` → `repositoryinspect.Inspect`, an application-integrity step),
     and in generated template strings at `adapter.go:326` (`mongoClient.Disconnect`)
     and `adapter.go:348` (`traces.Shutdown`). No runtime `context.Background()`
     call in the adapter itself.
   - The only `5 * time.Second` literal is `adapter.go:356`, the
     `http.Server.ReadHeaderTimeout` in the generated template.
   - **No `context.WithTimeout(context.Background(), 5*time.Second)` diagnostic
     probe exists** in the adapter.
2. `git cat-file -t 64a16557d2` → `commit`;
   `git show 64a16557d2:internal/development/goadapter/adapter.go` is identical to
   the working tree. Line 314 at that SHA is the `15*time.Second` startup context.
3. `git grep -i diagnostic -- internal/development/goadapter/*.go` across all
   reachable commits matches only `validation.Diagnostics` construction
   (`adapter.go:202,205`) — a struct field name, not a probe.
4. `internal/development/goadapter/` at `64a16557d2` contains exactly
   `adapter.go`, `adapter_test.go`, `build_matrix_test.go`. No separate
   diagnostics routine.

Conclusion: **There is no five-second `context.Background()` diagnostic call in
the Go development adapter.** The card's premise (an apply-failure diagnostic
probe) does not match this repository state. Either the anchor was already
removed or never existed in the pinned base; the audit cannot find the exact
diagnostic probe it was asked to trace.

## What actually exists (for completeness)

- **`adapter.go:314`** — `context.WithTimeout(context.Background(), 15*time.Second)`
  in the generated `main()`. This is the *generated application's* process-lifetime
  startup context, bounded to `15s`, not a BaseHarbor-side diagnostic probe. It
  (a) runs inside a separately compiled binary, never returning control to
  BaseHarbor, (b) is created after `Bootstrap` returns, and (c) is therefore
  **not on any BaseHarbor apply/cancel path**.
- **Caller / error trace** — `Bootstrap` is called synchronously from
  `internal/development/newapp.go:352` (`bootstrapProfileFiles`) and
  `internal/development/project.go:101`, both plain Go calls with no `context`
  parameter and no background goroutine. On failure they return
  `fmt.Errorf("bootstrap component %q: %w", ...)`, which unwinds straight to the
  CLI `Run` handlers (`cmd/baha/app_new_wizard.go:89,371`). The generated
  `startup` context never leaks into BaseHarbor's cancellation or error reporting.
- **`build_matrix_test.go:62`** — `context.WithTimeout(context.Background(),
  3*time.Minute)` is a per-invocation guard for `go test` sharding; it is a test
  helper, returns immediately on success/failure, and is not a diagnostic.
- **`adapter.go:179`** — `Validate()` inspects a repo under `context.Background()`.
  This is an integrity check, not an apply-time diagnostic, and the Go adapter has
  no apply-failure diagnostic path (it is pure plan/bootstrap/validate; runtime
  apply lives elsewhere in the runtime providers).

## Answers to the posed questions

- **Does the 5s Background diagnostic delay cancellation or obscure the original
  error?** Not applicable. There is no such probe in the adapter. There is no
  apply-failure diagnostic path in the Go development adapter to cancel or mask.
- **Is detaching diagnostics necessary here?** Not applicable in this checkout —
  nothing to detach. The only `Background()`-derived context on the relevant path
  is generated code in a separate binary that returns no control to BaseHarbor.

## Disposition

**No product change for this development adapter; hold a dedicated 0428-412
follow-up and fold any `Background()` hardening into existing HV42 C4 work.**

- The H-V42 F5 finding (probes born from `context.Background()` ignore caller
  cancellation/deadline) is **systematic and real**, but fleet-wide
  (`internal/telemetry/otlp.go:726`, `internal/runtimeobservability/observer.go:250`,
  `internal/traces/tempo.go:360`, ~269 hardcoded `X * time.Second` literals across
  `internal/`), not a defect of the Go development adapter.
- Per the card's "one bounded follow-up" rule: the adapter has no user-visible
  issue to fix, so the F5/C4 remediation is best owned by the broader
  timeout/retry/cancel work (HV42 C4) rather than a new Go-adapter card.
- Exact write set *if* a reviewer still wants a standalone card: every
  `context.WithTimeout(context.Background(), …)` in non-test `internal/` code,
  with a regression asserting the caller's cancel propagates — explicitly *not*
  scoped to this development adapter.

## Required checks — status

Read-only source and existing-test inspection only. No tests, builds, CI runs,
PR operations, or runtime experiments were run. No source, test, or PR edits.
No subagents. No remote CI launched. Report artifact only.

## Evidence references

- Current file: `internal/development/goadapter/adapter.go` (HEAD `491c2e47`)
- Referenced SHA content: `64a16557d2:internal/development/goadapter/adapter.go`
  (identical)
- Caller path: `internal/development/newapp.go:352`,
  `internal/development/project.go:101`, `cmd/baha/app_new_wizard.go:89,371`
- CI: `.github/workflows/ci.yml:150` (`go test ./contracts/... ./internal/...`,
  covers `./internal/development/goadapter`)
- H-V42 origin: `evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md`
  (F5, C4)
