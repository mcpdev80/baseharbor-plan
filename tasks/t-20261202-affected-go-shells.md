---
id: t-20261202-affected-go-shells
card_number: "0428-420"
card_short_title: "affected Go shell setup"
type: task
areas: [ci, testing]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: The PR · Affected Go packages job provides zsh and fish before it runs changed Go packages. Keep…
kanban_title: 0428-420 · affected Go shell setup
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1939]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/actions/runs/46533406090/job/142265413767
  - https://github.com/mcpdev80/baseharbor/actions/runs/46534740754/job/142257720813
  - https://github.com/mcpdev80/baseharbor/actions/runs/46850830228
  - https://github.com/mcpdev80/baseharbor/actions/runs/47231245530
  - https://github.com/mcpdev80/baseharbor/actions/runs/47231766053/job/144700501909
  - https://github.com/mcpdev80/baseharbor/actions/runs/47231776794/job/144700574391
  - https://github.com/mcpdev80/baseharbor/actions/runs/47231766053
  - https://github.com/mcpdev80/baseharbor/actions/runs/47231776794
merge_heads: ["mcpdev80/baseharbor#1939@20e3e043cea1ba94333271eabdacb39cea485b3b"]
kanban_followup_needed: ""
---

- [x] t-20261202-affected-go-shells · Install wrapper shells in PR affected Go test cell #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/testing #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1939](https://github.com/mcpdev80/baseharbor/pull/1939)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46533406090/job/142265413767), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46534740754/job/142257720813), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46850830228), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47231245530), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47231766053/job/144700501909), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47231776794/job/144700574391), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47231766053), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47231776794)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261124-r28-perses-backend-status-real-probe](t-20261124-r28-perses-backend-status-real-probe.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1939](https://github.com/mcpdev80/baseharbor/pull/1939)  
**Source:** 
<!-- /generated:links -->

## Goal

The `PR · Affected Go packages` job provides `zsh` and `fish` before it runs changed Go packages. Keep `TestEndToEndInstalledZshAndFishWrappers` fail-loud and executed; do not skip, fake, or weaken it.

## Scope

- In scope: the `pr_affected_go` job in `mcpdev80/baseharbor/.github/workflows/ci.yml`; install `zsh` and `fish` before `bash scripts/pr-unit-database.sh affected ...`.
- Out of scope: Go test changes, product files, other workflow jobs, gate selection, broad matrix changes, and any CI execution during preparation.

## Acceptance

- The affected-Go job installs both shells unconditionally for this non-matrix job, or uses an equivalent condition proven true for this job.
- On current successor heads for PRs #1890 and #1891, `TestEndToEndInstalledZshAndFishWrappers` runs instead of failing with `exec: "zsh": executable file not found`.
- The change preserves the test's fail-loud behavior and does not alter required checks or skip unrelated test coverage.
- Record the workflow-change PR and exact-head results for `PR · Affected Go packages` and required `PR Selected Checks`; do not launch the Config Matrix or another full CI matrix as part of this task.

## Required checks

- Existing check: `PR · Affected Go packages`, which invokes `scripts/pr-unit-database.sh affected` for changed Go packages.
- The Owner approved the targeted workflow-change qualification and the existing affected-Go checks for #1890 and #1891.

## Dependencies and file ownership

- Owned files or areas: `.github/workflows/ci.yml` — Owner-only; this card is not worker-dispatchable.
- Existing accepted card 0428-229 installs shells in `pr_unit_shards` for `cli-3`; this follow-up is the distinct non-matrix `pr_affected_go` cell and does not overlap that job's scope.
- The failures are independently recorded on #1890 head `6a0f494ce9d805244122c3915aa8daad91fb916e` (Run 46533406090, job 142265413767) and #1891 head `6ec80beeb521cc568ee1319021e7d68145a0ccfc` (Run 46534740754, job 142257720813). Both logs fail at `cmd/baha/context_terminal_test.go:467` because `zsh` is absent.

## Handoff

The Owner released this workflow change. The exact current-base candidate `20e3e043cea1ba94333271eabdacb39cea485b3b` passed its existing required checks and merged to `develop` as `653b909a4141a8923caa966bf6ef3b8853330c03`. The two successor PRs are now based on that change and still need their own checks. [Core #1939](https://github.com/mcpdev80/baseharbor/pull/1939), [run 47231245530](https://github.com/mcpdev80/baseharbor/actions/runs/47231245530).


## PO-Disposition nach Korrektur des #1935-Joblogs — 2026-12-02

Der konkrete Hosted-Fehler in PR #1935 Run 46850830228 ist `TestEndToEndInstalledZshAndFishWrappers`: `exec: "zsh": executable file not found in $PATH`. Die `engine inventory unavailable`-/`permission denied`-Zeilen sind erwartete fail-closed Negativtests. Das bestätigt denselben Owner-only `.github/workflows/ci.yml`-Scope wie diese Karte und erzeugt keinen unabhängigen zweiten Auftrag. Karte bleibt `blocked`; keine Worker-Änderung, kein CI-Rerun und keine Scope-Erweiterung.

## Exact successor results

Both updated PRs included Core `develop` `653b909a4141a8923caa966bf6ef3b8853330c03`. The affected-Go job installed `zsh` and `fish` on each runner and completed the unfiltered `cmd/baha` package successfully with `-count=1`. The existing wrapper regression fails if either shell is missing.

- #1890 head `0a92f68b5de2ddd693b70c923b286a2e0599d0e0` passed the affected-Go job and PR Selected Checks. [Run 47231766053](https://github.com/mcpdev80/baseharbor/actions/runs/47231766053), [affected-Go job](https://github.com/mcpdev80/baseharbor/actions/runs/47231766053/job/144700501909).
- #1891 head `29001caa4367d7a14e6a23ab9385766100101a0d` passed the affected-Go job. PR Selected Checks failed because Candidate-added checks found no executable declaration for `atomic/docker/data-capabilities`. The separate routing correction remains under 0428-422. [Run 47231776794](https://github.com/mcpdev80/baseharbor/actions/runs/47231776794), [affected-Go job](https://github.com/mcpdev80/baseharbor/actions/runs/47231776794/job/144700574391).

## Stage A — exact evidence bound for acceptance review

The only delivery PR is #1939 at reviewed head `20e3e043cea1ba94333271eabdacb39cea485b3b`, merged to `develop` as `653b909a4141a8923caa966bf6ef3b8853330c03`; its exact PR run 47231245530 completed successfully. Successor PRs are retained here as run evidence, not delivery PRs. Runs 47231766053 (#1890 head `0a92f68b5de2ddd693b70c923b286a2e0599d0e0`) and 47231776794 (#1891 head `29001caa4367d7a14e6a23ab9385766100101a0d`) each ran `PR · Affected Go packages` with unfiltered `scripts/pr-unit-database.sh affected` and completed the `cmd/baha` package successfully; the unchanged `TestEndToEndInstalledZshAndFishWrappers` is discovered in that package, and the run no longer fails on missing `zsh`. #1890's run and selected checks succeeded. #1891's affected-Go job succeeded, while its separate Candidate-added/native route failed for missing executable declaration `atomic/docker/data-capabilities`; that routing issue is assigned to 0428-422 and is not caused by this shell-install change. Both exact-head results and the required-check outcomes are recorded for review.

## Stage B — acceptance

Accepted after exact delivery witness #1939 head `20e3e043cea1ba94333271eabdacb39cea485b3b` → merge `653b909a4141a8923caa966bf6ef3b8853330c03` and exact successor runs. The required shell-wrapper regression ran via the unfiltered `cmd/baha` package on both successor heads. #1890's `PR Selected Checks` passed; #1891's failed native/candidate route remains explicitly open under 0428-422 and is not a failure of this card's runner acceptance. No result is represented as green where it failed.
