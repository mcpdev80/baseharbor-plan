# 0428-403 — Hunt42 Log Probe Context Audit (Read-Only Diagnosis)

- **Card:** 0428-403 · `t-20261202-hunt42-log-probe-context-audit` (release v0.4.28)
- **Lane:** w569-0428-403-logprobe
- **Author:** Worker (read-only)
- **Date:** 2026-12-02
- **Method:** read-only — `git show`, `git grep`, `git log`. No source/test/PR/CI edits, no builds, no runtime runs, no subagents.
- **Measured develop SHA:** `64a16557d2a1493a15acbb8dffb464866c2471ee` (`origin/develop`, 2026-12-02)

## Verdict

**H-V42's claim is stale / already handled — no defect in current code.** The alleged
"20s probe context overwritten by a 3s context in the same execution path" does **not**
exist. The 20s context lives in `waitForStream`; the 3s context lives in
`waitForSeries` and `waitForQuery`. They are **distinct functions**, each with its own
`deadline`/`cancel`. No caller deadline is lost and no probe cancel is leaked.

## Context creation → function → cancel trace

Source: `internal/logs/query.go` (develop SHA `64a16557d2`).

| Line (query.go) | Context creation | Timeout | Own `deadline` | Cancel | Function |
|---|---|---|---|---|---|
| 159 | `deadline, cancel := context.WithTimeout(ctx, 45*time.Second)` | 45s | yes (deferred) | `defer cancel()` | `waitForStream` |
| 163 | `probeCtx, probeCancel := context.WithTimeout(deadline, 20*time.Second)` | 20s | child of 45s deadline | `probeCancel()` after each `queryStream` call | `waitForStream` |
| 171 | `probeCtx, probeCancel = context.WithTimeout(deadline, 20*time.Second)` | 20s | child of 45s deadline | `probeCancel()` after each `querySeries` call | `waitForStream` |
| 199 | `deadline, cancel := context.WithTimeout(ctx, 45*time.Second)` | 45s | yes (deferred) | `defer cancel()` | `waitForSeries` |
| 202 | `probeCtx, probeCancel := context.WithTimeout(deadline, 3*time.Second)` | 3s | child of 45s deadline | `probeCancel()` after each `querySeries` call | `waitForSeries` |
| 255 | `deadline, cancel := context.WithTimeout(ctx, 45*time.Second)` | 45s | yes (deferred) | `defer cancel()` | `waitForQuery` |
| 258 | `probeCtx, probeCancel := context.WithTimeout(deadline, 3*time.Second)` | 3s | child of 45s deadline | `probeCancel()` after each `queryStream` call | `waitForQuery` |

Function boundaries (awk over the file): `waitForStream` 156–196, `waitForSeries` 197–222,
`waitForQuery` 253–278.

## Does the 20s context get overwritten by a 3s context in the same path?

**No.** Resolution of the specific question:

1. The **20s probe** appears **only** in `waitForStream` (lines 163, 171), which polls
   both Loki `query_range` and `series` endpoints.
2. The **3s probe** appears **only** in `waitForSeries` (line 202) and `waitForQuery`
   (line 258).
3. `waitForStream`'s 20s context is created **from its own 45s `deadline`** (`ctx →
   45s deadline → 20s probeCtx`). `waitForSeries`/`waitForQuery` create their 3s context
   from their **own separate 45s deadline** (`ctx → 45s deadline → 3s probeCtx`).
4. There is **no single function** that first binds a 20s probe and then rebinds the same
   `probeCtx` variable to 3s. The H-V42 finding conflates two unrelated functions.
5. The parent `ctx` (caller deadline) bounds each 45s deadline via nested `WithTimeout`,
   so the caller deadline is never lost — probes can never outlast the caller's own deadline.
6. Each `probeCancel` is called immediately after its query; the parent `cancel` is
   deferred. No leak, no lost cancel.

## File:line evidence

- `internal/logs/query.go:159` — `waitForStream` own 45s `deadline` + `defer cancel()`.
- `internal/logs/query.go:163` — 20s probe for `queryStream`.
- `internal/logs/query.go:171` — 20s probe for `querySeries`.
- `internal/logs/query.go:199,202` — `waitForSeries`: own 45s deadline + 3s probe.
- `internal/logs/query.go:255,258` — `waitForQuery`: own 45s deadline + 3s probe.
- Callers: `query.go:71` (`waitForStream` in `verifyProviderStreams`),
  `query.go:130` (`waitForSeries` in `verifyProviderSources`),
  `realization.go:193` (`waitForStream`).

## Existing-test coverage (read-only note)

`internal/logs/loki_test.go` (develop) exercises `queryStream` via a
`recordingLokiProbe` fake (e.g. multi-source health contract, one `queryStream` call per
source), but there is **no direct unit test** pinning the 20s vs 3s probe timeouts. This
is a test-gap observation, not a product defect; pinning timeouts would belong to the
follow-up write set if Luna's team opts in.

## Disposition

**No product change.** H-V42's F2 claim (20s `probeCtx` replaced by a 3s context in
`internal/logs/query.go`) is **wider by the current code**: the two timeouts live in
separate functions with separate deadlines and cancel handling. No caller deadline or probe
cancel is lost.

If a follow-up is desired despite no current defect (belt-and-suspenders against future
refactors that might merge the polling paths): narrow write set = `internal/logs/query.go`
only; regression = unit test asserting, per function, that the probe timeout equals the
expected value (20s for `waitForStream`, 3s for `waitForSeries`/`waitForQuery`) and that
`cancel` fires on success/error/retry. This is **out of scope** for this read-only card and
requires a follow-up card.

## Handoff

- Report: `coordinator/evidence/handoff-2026-12-02/0428-403-hunt42-log-probe-diagnosis.md`
- Develop SHA: `64a16557d2a1493a15acbb8dffb464866c2471ee`
- Disposition: no defect / claim wider — no product change, no implementation, no merge.
