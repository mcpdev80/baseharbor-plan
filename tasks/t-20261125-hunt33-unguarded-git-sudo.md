---
id: t-20261125-hunt33-unguarded-git-sudo
card_number: "0428-294"
card_short_title: "hunt33-unguarded-git-sudo"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w426-0428-294-gitguards
kanban_status: wait
kanban_lane: wait
kanban_summary: "Guard the remaining direct host-side Git and sudo executions so missing prerequisites produce clear, actionable errors before…"
kanban_title: 0428-294 · hunt33-unguarded-git-sudo
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: "Paused after the CLAIM_READY/GO sequence discrepancy. Preserve the two uncommitted in-scope changes; resume only after a fresh live CLAIM_READY and renewed GO."
resolution: ""
evidence: []
---

- [ ] t-20261125-hunt33-unguarded-git-sudo · 0428 hunt H-V33: hunt33-unguarded-git-sudo #task #release/v0-4-28 #status/wait #view/wait #kind/task
    <!-- generated:card -->
    **Owner:** w426-0428-294-gitguards  
    **Waiting:** Paused after the CLAIM\_READY/GO sequence discrepancy. Preserve the two uncommitted in-scope changes; resume only after a fresh live CLAIM\_READY and renewed GO.  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w426-0428-294-gitguards  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Guard the remaining direct host-side Git and sudo executions so missing prerequisites produce clear, actionable errors before launch, while preserving existing security checks and successful behavior.

## Scope

- In scope: `internal/development/pinned_git_archive.go` direct `git archive` execution and its focused tests in `internal/development/pinned_git_archive_test.go`; `cmd/baha/dev_hosts.go` unprivileged `sudo` execution and its focused tests in `cmd/baha/dev_hosts_test.go`.
- Out of scope: `.github/**`, `internal/openbao/bootstrap_auth.go` (the cited lines are HCL policy text, not host `sudo` executions), and `psql`/`pg_isready` calls made inside provider containers in `runtime_credential_rotation.go` or `shared_backends_runtime.go`.
- Keep the write set to these four files unless a same-PR existing package test inventory requires a narrowly documented update; do not change host authorization, consent, or archive extraction policy.

## Acceptance

- Missing `git` produces a stable, actionable prerequisite error before starting the archive command; the existing pinned-commit archive and extraction protections remain unchanged.
- When the process is unprivileged and `sudo` is unavailable, workstation-host changes fail with a stable, actionable prerequisite error before any system-host write; root execution does not acquire an unnecessary `sudo` dependency.
- Add focused regressions for both missing-tool paths and preserve the existing successful/error-path behavior.
- Bind tests to normal Go package discovery: `internal/development` and `cmd/baha`; Hosted CI must run the affected Go-package gate and `PR Selected Checks` on the exact candidate. No `.github/**` change is in scope.

**Test binding:** normal (auto-discovered). The worker records exact changed test names and maps each to its package and Hosted check in the handoff.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas:
- Shared files: coordinate through the owning task.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from H-V33-01 in `evidence/r28-welle6-2026-11-26/bughunt-hv33-runner-census/akte.md`. Fresh verification on develop `5d7386ffed4531afe264a4195271cd19f9c5cb73` confirms only the direct host-side `git archive` and workstation-host `sudo` sites listed in Scope. The census entries pointing at OpenBao policy lines and provider-container PostgreSQL tools are not host executable gaps and are excluded.

## Lane pause receipt — 2026-11-30

Flash reported that session 6d7767e4 had already changed only `internal/development/pinned_git_archive.go` and `cmd/baha/dev_hosts.go` before the protocol hold, with no tests, commit, or push. Luna verified the isolated worktree `/home/marcel/dev/baseharbor-ecosystem/w426-0428-294-gitguards`: branch `lane-0428-294-gitguards`, HEAD and merge base both `5d7386ffed4531afe264a4195271cd19f9c5cb73`, lane-local Git identity `w426-0428-294-gitguards`, exactly those two modified paths. The session is currently idle. Changes are preserved; no cleanup or reset was performed. Resume only after the lane is live, sends a fresh CLAIM_READY and receives renewed GO.
