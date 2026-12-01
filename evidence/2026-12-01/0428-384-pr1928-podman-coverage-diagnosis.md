# 0428-384 — PR #1928 rootless-Podman coverage diagnosis (READ-ONLY)

**Card:** t-20261201-diagnose-1928-podman-native-coverage (0428-384, area ci, v0.4.28)
**Lane:** w529-0428-384-diag1928 · **Datum:** 2026-12-01 · **Status:** read-only evidence diagnosis, no CI trigger, no product/CI/plan edits.
**Isolation:** report written in isolated worktree `lane-0428-384-diag1928-w529` (base origin/main `ab662a6c6`); baseharbor-plan checkout untouched.

## Live state (exact)
- PR #1928 (0428-293, "explain retained provider ownership failures in destroy"), head `7bb10d043ff562e2f745d982f013f953241ac975`, state OPEN, branch `lane-0428-293-diag-w530`, base develop.
- Hosted run **46695403323** @ SHA `7bb10d043ff5`, event `pull_request`, conclusion **success** (2026-12-01T16:47:17Z).
- develop (baseharbor) head `64a16557d2a1493a15acbb8dffb464866c2471ee`.

## Run 46695403323 job outcomes
- Terminal SUCCESS. Required unit/validation gates green: PR · Go unit cli-0/1/2/3, PR · Affected Go packages, PR · Native gate plan, PR · Exact Candidate, PR · Validation (pr-planner-tests, source-contracts, cli-build, cli-vet, ci-executor-tests, cli-gofmt, receipt-execution-tests), PR · Demo Pin, PR · Candidate-added checks, PR · Focused Python.
- Skipped (null `conclusion_reason`): validate, Targeted HA · docker, Targeted HA · podman, PR · Native Keycloak/Core · `${{ matrix.runtime }}`, Targeted · Workstation onboarding · `${{ matrix.runtime }}`, PR · Draft source and routing, PR · Pre-Release qualification, Release Source Preflight, PR · Main/Maintenance release checks, Candidate gate · candidate_remote_consent_podman, Candidate gate · candidate_remote_consent_docker.
- No job in this run executed the podman runtime; no podman-path job exists.

## Why Podman was skipped (root cause, file:line)
The `Targeted HA · podman` job in `.github/workflows/ci.yml` (baseharbor/develop) is gated by an explicit condition:

```yaml
# lines 242-247
targeted_ha_podman:
  name: Targeted HA · podman
  if: github.event_name == 'push' && startsWith(github.ref_name, 'runtime-validation/ha/') && (contains(github.ref_name, '/podman/') || contains(github.ref_name, '/both/'))
```

It runs only on a `push` to a `runtime-validation/ha/…/podman/` (or `…/both/`) branch. PR #1928 is a `pull_request` off develop, so the condition is false and the job skips at the workflow level (`conclusion_reason=null`). The same `push`-gated `Targeted HA · docker` is also skipped — this is the normal, intended behaviour for PR events, not a #1928 defect. The parallel `PR · Native Keycloak/Core` job is gated by `pr_native_impact.outputs.required == 'true'` and also skipped here.

## Can existing qualification evidence prove the required rootless-Podman behavior for this PR?
- **Verdict: NONE on the same candidate.** Run 46695403323 (PR #1928 @ `7bb10d043ff5`) produced no podman execution; the podman runtime path is not selected on a PR off develop. Therefore no same-SHA run provides valid rootless-Podman evidence for this card.
- The card's criterion (rootless-Podman coverage) is only exercisable on the gated push branch `runtime-validation/ha/…/podman/` (or `…/both/`) via the `Targeted HA · podman` job, or on the release-qualification route. Neither has run against PR #1928's candidate.
- Docker result is partial: `PR · Selected Runtime … / Executed docker · data-capabilities` succeeded on the exact SHA, while `Targeted HA · docker` was skipped by its push-branch condition. This run therefore proves the selected docker data-capabilities path, not the broader native Docker lifecycle criterion.

## Recommended single next action + owner/file boundary
- **Action:** Trigger the existing gated podman native run against a `runtime-validation/ha/…/podman/` (or `…/both/`) push branch (or the release-qualification route) — the smallest step that actually exercises the rootless-Podman path.
- **Owner / file boundary:** Owner-only. Requires pushing a `runtime-validation/ha/…/podman/` branch and firing the CI job — an Owner/CI-owner action, outside this read-only card and outside AGENTS §4.8 (no subagents). Do not alter any required check to force it green.

## Owner / file boundary (limits)
- No product, test, catalog, workflow, branch, or Plan-card change. No local test/build. No CI trigger/rerun. No PR comment/review. No merge/acceptance. Independent Codex review of 0428-293 proceeds separately.


## Luna verification and correction

- Independently refreshed PR #1928, run 46695403323, its job list, and `develop` on 2026-12-01. PR remains OPEN at `7bb10d043ff562e2f745d982f013f953241ac975`; run completed SUCCESS at that SHA; `develop` was `64a16557d2a1493a15acbb8dffb464866c2471ee`.
- Corrected the worker draft: Docker data-capabilities did execute and pass; the separate `Targeted HA · docker` job skipped. Podman still had no executed job and no same-SHA evidence.
- Worker source draft: isolated worktree commit `206f02427` on `lane-0428-384-diag1928-w529`; no push or CI trigger.
