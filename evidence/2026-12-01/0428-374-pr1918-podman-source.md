# w504-0428-374-1918podman · END_DONE 2026-12-01 (read-only diagnosis)

Lane w504-0428-374-1918podman / read-only. No edits, no worktree, no CI trigger, no PR action.
Report path handed to Luna: evidence/2026-12-01/0428-374-pr1918-podman-source.md.
Witnesses verified at task start:

- PR #1918 head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199` (refs/heads/codex/m2-consent-on-m1) — ls-remote.
- develop `64a16557d2a1493a15acbb8dffb464866c2471ee` — ls-remote.
- Exact-head run = **46492820308** (CI · Source & Quality, createdAt 2026-11-30T19:13:18Z, updatedAt 2026-11-30T19:20:43Z, conclusion failure). No later run at the head.
- Podman candidate gate job = **142110751702** (`Candidate gate · candidate_remote_consent_podman`, conclusion failure). Docker candidate gate job = 142110751609 (success).
- Connector source checkout in the podman job = 365094890c091fbf627c9d71c94e44751018e6e9.
- Podman 5.7.0+ds2-3build1, rootless (`podman info --format {{.Host.Security.Rootless}}` == true) on the Azure dedicated runner.

## (1) The two competing hypotheses, each with artifact+file:line witness

### These A — test fixture / Quadlet timing
- Witness A1 (log, run 46492820308, podman job 142110751702, step "Run candidate gate"):
  - `app_remote_candidate_consent_linux_test.go:342: remote apply with the client's accepted digest failed: remote Application readiness failed: context deadline exceeded`
  - `published remote service observations: []`
  - `--- FAIL: TestRemoteApplyCandidateConsentConnectorRuntime (105.67s)`
- Witness A2 (cleanup cascade, same job, line 200 of the test):
  - `app_remote_candidate_consent_linux_test.go:200: remove empty test-created Quadlet directory /run/user/1001/containers/systemd: directory not empty; remaining entries: [bh-remote-remote-consent-20c0fceda53ae931-dev-api.container.d bh-unit-9768e59fa12c2784f6422c648cb6267bc8db1781002e6e45.network.d]`
  - The leftover `.container.d`/`.network.d` are systemd's per-unit runtime state for the test's own `remote` project (`bh-remote-remote-consent-*` = sanitizeQuadletName of the test's project id). They are produced by the failing run's cleanup, not pre-existing.
- Supporting source (exact head bb65fbb4c9):
  - `internal/application/remote_application_lifecycle.go` `waitRemoteApplication`: `context.WithTimeout(ctx, 90*time.Second)` polls `VerifyApplication`; on `bounded.Done()` returns `remote Application readiness failed: %w` joined with the deadline. The test's bounded context is `time.Minute` (test file line 51), so the outer deadline is 60s.
  - `remote_application_lifecycle.go` `verifyServices`: reads `r.Observe(ctx)` → `ObserveProject` → transport Dispatch `runtime.resource.list`. An empty `services==[]` is a *return-value* observation, not an error; `verifyServices` then fails each required service with `remote Application service %s is not ready`. So the readiness loop never saw the workload container as running/healthy.

### These B — production readiness/observation path (services=[])
- Witness B1 (log): the diagnostic printed `published remote service observations: []` — the transport returned zero containers for the project.
- Supporting source (exact head):
  - `cmd/baha/app_remote_lifecycle.go` `executeRemoteApplicationApply`: `runtime.Publish(...)` then `runtime.ApplyApplication(ctx, ...)`.
  - `internal/application/remote_managed_runtime.go` `Observe` → `r.runtime.ObserveProject(ctx, r.name)`; `Publish`/`ApplyApplication` route through the Connector-bound transport (`app_remote_binding.go` `applicationRemoteTransport.Dispatch`, which validates the Connector scope and delegates to `t.base`).
  - `internal/targetsession/project_observe.go` `ObserveProject`: `runtime.resource.list`, then `runtime.resource.inspect` per container; it returns observations only for containers whose `com.docker.compose.project/service` labels match the project. Zero matching containers → empty observations → the readiness poll never passes.
  - `internal/providers/runtime/podman/quadlet_runtime.go` `quadletWaitServiceUnitsActive` (timeout 120s) + `quadletServiceStartError`/`quadletServiceDiagnostic` read the systemd journal for unit diagnostics.

## (2) Which line in the log decides it

The deciding line is `published remote service observations: []` (test file line 342). It is the *observed* value at the production observation boundary. `ObserveProject` returned zero containers, so `verifyServices` could not confirm the workload and the readiness poll hit the 60s context deadline (`context deadline exceeded`, 105.67s).

The `.d`-directory leftover (line 200) and the `##[error]... exit code 1` at cleanup are a **downstream cascade**: the Podman cleanup (`scripts/ci-runtime-reset.sh podman`, line 545) did `rmdir /run/user/1001/containers/systemd` (rmdir ignores non-empty) while two per-unit state dirs remained, so the cleanup step exited 1 — a separate terminal failure on the same job, but not the cause of the apply failure. It does not distinguish A from B.

## (3) Distinguishing A vs B from the existing evidence

**Not distinguishable from the existing artifacts.** Both A and B predict the identical observable signature here — `services=[]` + `context deadline exceeded` + the 105.67s duration — because the failure is reported at the single production observation boundary (`ObserveProject` returning zero containers) regardless of *why* the containers are absent:

- Under A (Quadlet timing / podman-5.7.0 rootless), the workload container did not reach systemd `active` + healthy before the 60s deadline, so `resource.list`/`resource.inspect` see nothing → empty observations.
- Under B (production observation path defect), the container is present but the transport label/inspection contract rejects it, again yielding empty observations.

The decisive witness for A — the Connector/log for this exact run's podman unit journal (`quadletServiceDiagnostic`) showing why `bh-remote-remote-consent-...-dev-api` never went active — is **not** captured in the run. The job log shows `connector log:` immediately followed by the line-200 cleanup error; the test's own connector-file read did not surface a journal reason. The `pr-exact-candidate-bb65fbb4c9...` artifact (id 15412109037, ~59 MB) was not retrievable in this constrained workspace (large-artifact download truncated), so the per-unit journal/Quadlet state inside it could not be read. The Docker sibling gate (job 142110751609) passed the identical test in 13.27s with a clean cleanup (`containers: none`), which proves the test *can* observe the workload, but does not isolate whether the podman shortfall is timing (A) or the observation path (B) — it only shows the podman path is runtime-sensitive.

STOP per task: the evidence is not discriminating. This is a question for Luna, not a guess.

## (4) One bounded next-action recommendation

Smallest next step (test-only scope, Owner-free, no CI trigger): reproduce the podman run in an environment where the per-unit journal is captured, then read the single witness — why `bh-remote-remote-consent-…-dev-api` did not become systemd-active within the 60s deadline. Concretely: (a) re-run `TestRemoteApplyCandidateConsentConnectorRuntime` under `podman` with `XDG_RUNTIME_DIR=/run/user/1001` rootless, (b) after a `context deadline exceeded`, dump `podman system generator`/`systemctl --user is-active` for the `bh-remote-remote-consent-*` unit and the connector log to a durable artifact, and (c) classify as A (journal shows not-yet-active / quadlet-rendered-but-stalled → timing) or B (journal shows the unit active/healthy but `ObserveProject` returned zero → observation-path defect). Stop condition: if the connector log or journal cannot be produced for this exact head, return UNKNOWN and hold; do not trigger CI to manufacture the witness. Ownership boundary: any fix that changes `ObserveProject`/transport label handling or the podman readiness/observation path is a product change; the reproduce-and-read step is a test-only diagnostic and stays inside this card's read-only spirit.

## Witnesses (reproducible)
- Run 46492820308 detail: `gh run view 46492820308 --repo mcpdev80/baseharbor --json headSha,createdAt,updatedAt,conclusion,status`
- Podman job 142110751702: `gh api repos/mcpdev80/baseharbor/actions/jobs/142110751702`
- Job log: `curl .../actions/jobs/142110751702/logs` → full podman step + `##[error]` cleanup line.
- Docker job 142110751609 (success, 13.27s PASS): `gh api repos/mcpdev80/baseharbor/actions/jobs/142110751609`
- Source at bb65fbb4c9: `git show origin/main:cmd/baha/app_remote_lifecycle.md` (plan card) + exact-head checkout of `internal/application/remote_application_lifecycle.go`, `internal/application/remote_managed_runtime.go`, `internal/targetsession/project_observe.go`, `cmd/baha/app_remote_binding.go`, `internal/providers/runtime/podman/quadlet_runtime.go`.
