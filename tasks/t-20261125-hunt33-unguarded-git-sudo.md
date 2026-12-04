---
id: t-20261125-hunt33-unguarded-git-sudo
card_number: "0428-294"
card_short_title: "hunt33-unguarded-git-sudo"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Guard the remaining direct host-side Git and sudo executions so missing prerequisites produce clear, actionable errors before…"
kanban_title: 0428-294 · hunt33-unguarded-git-sudo
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1908, mcpdev80/baseharbor#1947]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/actions/runs/46328195859
  - https://github.com/mcpdev80/baseharbor/actions/runs/47254259089
  - https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777560931
  - https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561081
  - https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561020
  - https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561051
  - https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144779290912
  - https://github.com/mcpdev80/baseharbor/pull/1947
  - https://github.com/mcpdev80/baseharbor/actions/runs/47258951385
  - https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420084
  - https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420109
  - https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420115
  - https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420116
  - https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144795142310
kanban_owner_hold: false
merge_heads: ["mcpdev80/baseharbor#1908@e31f76d53d53b0404384e1f6686d32dfbb8d3151", "mcpdev80/baseharbor#1947@e83a185324c672ce450aec5f5ff2aa3666d33892"]
---

- [x] t-20261125-hunt33-unguarded-git-sudo · 0428 hunt H-V33: hunt33-unguarded-git-sudo #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1908](https://github.com/mcpdev80/baseharbor/pull/1908), [baseharbor#1947](https://github.com/mcpdev80/baseharbor/pull/1947)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46328195859), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777560931), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561081), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561020), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561051), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144779290912), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1947), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420084), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420109), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420115), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420116), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144795142310)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1908](https://github.com/mcpdev80/baseharbor/pull/1908), [baseharbor#1947](https://github.com/mcpdev80/baseharbor/pull/1947)  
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

2026-11-30: fresh CLAIM_READY v3 independently checked. Worktree-only user.name/email both identify w426; HEAD equals origin/develop 5d7386ff; exactly the two scoped guard files remain modified; no remote ref. Flash may issue GO.

Luna disposition h569, 2026-11-30: choose path (c) shared with 0428-323. Do not let w426 edit reserved coverage/classifier rows before #1901 lands or explicit Owner reassignment. Flash reported local gofmt/vet and focused suites; local test results are not acceptance evidence under Hosted-only test policy. Clarify whether tests were run locally, preserve the factual record, and do not rerun local tests.

## Test-policy disclosure — 2026-11-30

Worker w426 later confirmed in V2 handoff 574 that local `go test` commands were run, including four focused commands and three `cmd/baha` full-suite attempts. Reported outcomes and exact command families are preserved at `evidence/handoff-2026-11-30/0428-294-local-tests.md`. These reports are not acceptance evidence and violate the Hosted-only test rule in AGENTS.md §4.5. No further local runs or reruns are authorized. The card remains waiting on the separate pre-existing coverage ownership blocker; exact-head Hosted run 46328195859 failed.

2026-12-02 Flash-Triage 2937 verifiziert: aktueller PR #1908 Head a0c3608fb94f52c7d472bb962f62c5e1098ca27f, Fail-Run 46328195859 vom 2026-11-30 nach dem develop-Landing. Anders als bei #1869/#1874/#1877 sind die benoetigten zwei Coverage-Zeilen im PR-Kandidaten selbst nicht vorhanden. Die benoetigte Datei ist Owner-reserviert und nicht im Owned Set dieser Karte. Keine Worker-Aenderung bis zu einer Owner-Disposition.

## Verified integration and outstanding regression

Core #1908 merged to `develop` at `c84345c08f3077f2d9d574aaee8effecb3736e96` from independently reviewed head `e31f76d53d53b0404384e1f6686d32dfbb8d3151`. The diff stayed within the four authorized Go files and used the existing package and CLI routes. The former hold concerned the separate shared catalog. [Core #1908](https://github.com/mcpdev80/baseharbor/pull/1908)

The affected Go packages job ran `internal/development` and its adapters. Package-wide discovery includes `TestEnsureGitAvailableFailsWithoutGitOnPath` and `TestStagePinnedGitTreeReportsGitMissingBeforeRunning`. CLI-0 recorded PASS for `TestWriteSystemHostsFailsBeforeRunWhenSudoMissing` and CLI-1 recorded PASS for `TestEnsureUnprivilegedSudoAvailableFailsWithoutSudo`. The required aggregate passed on the same head. [Affected Go packages](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777560931), [CLI-0](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561081), [CLI-1](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561020), [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144779290912)

CLI-2 skipped the original root-only case because it ran unprivileged. Core #1947 exercises both prerequisite branches with explicit effective UIDs in the tests. Production takes its UID from the operating system. The exact follow-up head `f463a103961ac245d99166868b8d3cca3cb37a76` passed the root case in CLI-3, the missing-`sudo` guard in CLI-1, and the production-path refusal in CLI-0. The required aggregate passed. The card remained in Review pending integration of the qualified follow-up. [Original CLI-2 result](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561051), [Core #1947](https://github.com/mcpdev80/baseharbor/pull/1947), [CLI-3](https://github.com/mcpdev80/baseharbor/actions/runs/47256112302/job/144783766565), [CLI-1](https://github.com/mcpdev80/baseharbor/actions/runs/47256112302/job/144783766632), [CLI-0](https://github.com/mcpdev80/baseharbor/actions/runs/47256112302/job/144783766575), [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47256112302/job/144786225839)


## Stage A — exact evidence bound for acceptance review

The delivery chain is bound to the exact reviewed heads: Core #1908 `e31f76d53d53b0404384e1f6686d32dfbb8d3151` merged to `develop` as `c84345c08f3077f2d9d574aaee8effecb3736e96`; its Hosted run [47254259089](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089) passed the affected-package gate and the CLI-0/CLI-1 regressions. The normal `internal/development` package-discovery run covers `TestEnsureGitAvailableFailsWithoutGitOnPath` and `TestStagePinnedGitTreeReportsGitMissingBeforeRunning`; CLI-0 passed `TestWriteSystemHostsFailsBeforeRunWhenSudoMissing`, and CLI-1 passed `TestEnsureUnprivilegedSudoAvailableFailsWithoutSudo`. The [affected-Go job](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777560931), [CLI-0](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561081), [CLI-1](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561020), and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144779290912) were successful. The earlier CLI-2 job [144777561051](https://github.com/mcpdev80/baseharbor/actions/runs/47254259089/job/144777561051) passed overall but explicitly skipped the actual-runner root-only test because its runner was unprivileged; that skip is retained as historical evidence, not counted as a root pass.

Follow-up Core #1947 was reviewed at exact head `e83a185324c672ce450aec5f5ff2aa3666d33892`, based on `15258fe30889ce92cbc3d174dfeb30a24cdf8b2c`, and merged to `develop` as `06e3d41513251cbb8614a4f57c678c0fe047c65e`. Hosted run [47258951385](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385) succeeded. Its exact named regressions passed: `TestEnsureUnprivilegedSudoAvailableAllowsRootWithoutSudo` in [CLI-3 job 144793420116](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420116), `TestEnsureUnprivilegedSudoAvailableFailsWithoutSudo` in [CLI-1 job 144793420109](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420109), and `TestWriteSystemHostsFailsBeforeRunWhenSudoMissing` in [CLI-0 job 144793420115](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144793420115). The [strict required-check job 144795142310](https://github.com/mcpdev80/baseharbor/actions/runs/47258951385/job/144795142310) passed. The root branch is tested deterministically with effective UID 0 while the production runner remains unprivileged; no actual root host write is claimed. The no-sudo production-path refusal remains independently exercised.

Canonical PR references and `merge_heads` now contain exactly #1908 at its reviewed head and #1947 at its reviewed head. Stage A left the card in Review with an empty resolution pending generated merge witnesses; Stage B below records their verification and acceptance.


## Stage B — witnessed acceptance

The generated merge witnesses confirm the exact reviewed heads and integrations: #1908 head `e31f76d53d53b0404384e1f6686d32dfbb8d3151` merged as `c84345c08f3077f2d9d574aaee8effecb3736e96`; #1947 head `e83a185324c672ce450aec5f5ff2aa3666d33892` merged as `06e3d41513251cbb8614a4f57c678c0fe047c65e`. The latter witness also matches the supplied merge receipt.

The exact-head Hosted evidence recorded above satisfies the remaining root-branch regression: the deterministic effective-UID root test passed, while the independent unprivileged missing-`sudo` rejection and production-path write refusal also passed. The earlier #1908 CLI-2 skip remains recorded as a skip and is not counted as a pass. No actual root host write is claimed. With both exact merge witnesses and required checks verified, this card is accepted and closed.
