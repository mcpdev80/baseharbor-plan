# 0428-400 · Environment retry audit — read-only diagnosis

- **Card:** `t-20261202-hunt42-environment-retry-audit` (0428-400), type `review`, release v0.4.28
- **Task SHA (baseharbor-plan):** board `cbf074aae4d`; develop reference `64a16557d2a1493a15acbb8dffb464866c2471ee`
- **Develop SHA inspected (baseharbor):** `64a16557d2` (HEAD of `origin/develop`)
- **Execution:** read-only. No source/test/PR/CI edits, no builds, no tests, no runtime launches.
- **Report SHA (baseharbor-plan):** to be recorded at publish time.

## Goal

Determine whether the fixed lock-retry loops of the Environment Registry (4096 attempts, 1 ms `time.Sleep` yield, at environment creation and association register/deregister) produce a user-visible **cancellation** or **liveness** defect — before an implementation task is opened.

## Findings (file:line)

### Loop 1 — `internal/deployment/environment_identity.go`
`GetEnvironment` retry budget:
- `internal/deployment/environment_identity.go:241` — `for attempt := 0; attempt < 4096; attempt++`
- `internal/deployment/environment_identity.go:254` — `time.Sleep(time.Millisecond)` on `ErrRegistryConcurrentWrite`
- `internal/deployment/environment_identity.go:259` — `ErrEnvironmentAlreadyExists` → reads and returns the converged record (early return)
- `internal/deployment/environment_identity.go:267` — **exhaustion fallback** reads the record a concurrent writer must have persisted; no error is returned.

### Loop 2 — `internal/deployment/environment_association.go`
`registerUnderLock` retry budget:
- `internal/deployment/environment_association.go:247` — `for attempt := 0; attempt < 4096; attempt++`
- `internal/deployment/environment_association.go:273` — `time.Sleep(time.Millisecond)` on `ErrRegistryConcurrentWrite`
- `internal/deployment/environment_association.go:261` — `ErrAssociationAlreadyExists` → converges/returns early.
- `internal/deployment/environment_association.go:281` — exhaustion fallback converges on the existing binding, or returns `ErrCouldNotAcquireRegistryWriteLock` (a *returned error*, not a hang).

### Loop 3 — `internal/deployment/environment_association.go`
`DeregistrationEnvironmentAssociation` retry budget:
- `internal/deployment/environment_association.go:335` — `for attempt := 0; attempt < 4096; attempt++`
- `internal/deployment/environment_association.go:341` — `time.Sleep(time.Millisecond)` on `ErrRegistryConcurrentWrite`.
- `internal/deployment/environment_association.go:342` — exhaustion returns a returned error.

### Lock is genuinely non-blocking (root cause the retry exists)
- `internal/deployment/registry_lock.go:51` — `stableid.AcquireRegistryLock(root, registryLockFile)`
- `internal/stableid/lock_unix.go:273` — `unix.Flock(fd, unix.LOCK_EX|unix.LOCK_NB)` — the `LOCK_NB` flag makes a contended acquire return `EWOULDBLOCK` immediately.
- `internal/deployment/registry_lock.go:44-46` — if the Target root does not exist, `fn` runs directly (no lock, no wait).
- `WithDeploymentRegistryWriteLock` therefore never blocks on a held lock; it returns `ErrRegistryConcurrentWrite` instantly.

### Caller context availability
- `GetEnvironment` is called from `cmd/baha/env_destroy.go:76` and `environment_association.go:211` (`RegisterEnvironmentAssociation`). Neither path carries an ambient `context.Context` into the retry loop; the loop is not `select`-able on a Done channel.
- The loops are therefore **not** cancelable from a CLI command's context. However cancellation is irrelevant to the defect question below because the loops are *bounded* (see below).

## Maximum retry wait (measured bound)

- 4096 attempts × 1 ms sleep = **4,096 ms ≈ 4.1 s** worst case per loop.
- `RegisterEnvironmentAssociation` nests `GetEnvironment` inside itself, so an association claim can see up to ~8.2 s of accumulated sleep across both nested loops under sustained write contention.
- These are hard ceilings. Each `ErrRegistryConcurrentWrite` is a fast, non-blocking miss (flock `LOCK_NB`), so the 4 s is the true upper bound, not an unbounded wait.

## Cancellation / liveness verdict

**NO defect — bounded, acceptable retry.**

- **Not a liveness defect.** Every loop has a finite, closed bound (4096 × 1 ms ≈ 4.1 s). The loops terminate; they never spin forever. The exhaustion paths do not panic or block — they either read the converged record and succeed, or return an explicit error. This is a *bounded* retry, exactly the documented rationale (`registry_lock.go:23-25`, `environment_association.go:276-278`).
- **Not a user-visible cancellation defect.** Cancellation is not reachable because (a) the CLI entry points do not thread a `context.Context` into these functions, and (b) even if the process is killed, the underlying `flock` on `.registry.lock` is released by the kernel on exit, and the retry budget is only ~4 s. A user interrupting the process will not be stuck in this loop for more than ~4 s, and nothing holds a lock across the loop.
- The one returned error at exhaustion (`ErrCouldNotAcquireRegistryWriteLock`) is surfaced to the caller, never swallowed. It is reachable only under *sustained* concurrent first-writer pressure that is not a normal path (first registration is a rare, cheap command).

## Disposition

**No product change. Retain the bounded retry.**

The H-V42 F3 observation (4096-attempt fixed budgets) is a real, deliberate design choice, not a demonstrated defect: the retries guard a genuinely non-blocking `flock` (`LOCK_NB`) over an extremely rare operation (first registration), the total latency is bounded to ~4 s, and no loop can hang or leak. Opening an implementation task now would be scope creep with no demonstrated regression.

## Folgekarte (conditional follow-up) — only if a real defect is later demonstrated

If a future scenario shows sustained write contention pushing real commands near the ~4 s ceiling (e.g. a bulk/looped first-registration path), a *bounded* follow-up is warranted — but as a tunable, not a rewrite:

- **APIs:** `GetEnvironment` (`environment_identity.go:241`), `registerUnderLock` (`environment_association.go:247`), `DeregistrationEnvironmentAssociation` (`environment_association.go:335`).
- **Proposed write set:** extract the budget and sleep into package-level vars (e.g. `registryMaxRetryAttempts`, `registryRetrySleep`) in `environment_identity.go` / `environment_association.go`; optionally make them configurable via env var for lab/CI; add a focused test in `environment_association_test.go` / `environment_identity_test.go` asserting the total bounded latency stays under a threshold under a contended mock lock holder.
- **Regression:** a new test asserting a held lock is retried up to the budget and then returns `ErrCouldNotAcquireRegistryWriteLock`, plus a timing test bounding cumulative sleep ≤ budget × 1 ms + slack. No change to convergence semantics.

If sustained-contention is never demonstrated, the correct disposition remains **no change**; do not open the follow-up.

## References

- `internal/deployment/environment_identity.go:241,254,259,267`
- `internal/deployment/environment_association.go:247,261,273,281,335,341`
- `internal/deployment/registry_lock.go:23-60`
- `internal/stableid/lock_unix.go:273`
- `cmd/baha/env_destroy.go:76` (sole non-internal caller of `GetEnvironment`)
- Existing: `internal/deployment/environment_association_test.go`, `internal/deployment/environment_identity_test.go`
- H-V42 evidence: `evidence/r28-welle6-2026-11-27/bughunt-hv42-timeout-retry/hv42-findings.md`
