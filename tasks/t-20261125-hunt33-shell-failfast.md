---
id: t-20261125-hunt33-shell-failfast
card_number: "0428-301"
card_short_title: "hunt33-shell-failfast"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: Luna (PO disposition)
kanban_status: blocked
kanban_lane: blocked
kanban_summary: Trace the current zsh/fish validation-matrix path and determine the exact result when a required shell binary is unavailable.
kanban_title: 0428-301 · hunt33-shell-failfast
priority: "normal"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: "Maintainer disposition required: current develop/main lack the cited wrapper fail-fast test and shell setup; the read-only report corrects the prior disposition. Any test restoration and .github runner change require an explicit scoped task. Next trigger: Maintainer decision on whether to restore the test and authorize runner provisioning."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-301-shell-failfast.md", "https://github.com/mcpdev80/baseharbor/commit/2e445a14fa56f801a6a80ad9f80bc548035a3b12", "https://github.com/mcpdev80/baseharbor/actions/runs/46514227784", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-301-shell-failfast.md"]
---

- [ ] t-20261125-hunt33-shell-failfast · 0428 hunt H-V33: hunt33-shell-failfast #task #release/v0-4-28 #status/blocked #view/blocked #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** normal  
    **Blocker:** Maintainer disposition required: current develop/main lack the cited wrapper fail-fast test and shell setup; the read-only report corrects the prior disposition. Any test restoration and .github runner change require an explicit scoped tas…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-301-shell-failfast.md), [proof 2](https://github.com/mcpdev80/baseharbor/commit/2e445a14fa56f801a6a80ad9f80bc548035a3b12), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46514227784), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-301-shell-failfast.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO disposition)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal
Trace the current zsh/fish validation-matrix path and determine the exact result when a required shell binary is unavailable.

## Scope

- Execution: read-only
- Inspect the current develop workflow cell declarations and directly invoked validation/test fixture scripts.
- Cite the binary lookup, skip/fail branch, and caller/trigger with exact file:line references.
- Keep any .github/** correction as an Owner recommendation. No edits, tests, CI, or PR actions.

## Acceptance
- Exact develop SHA, job/cell names, trigger, and file:line evidence.
- State whether missing zsh/fish fails, skips, or remains unproven for each path.
- Recommend the narrowest test-only or Owner-side correction; do not implement it.

## Required checks
## Required checks

- Read-only diagnosis only. No local tests, Hosted CI, workflow dispatch, PR comments, or code edits.

## Dependencies and file ownership
## Dependencies and file ownership

- Owned files or areas: none; inspect immutable source and existing evidence only.
- Shared files: none; no checkout or changes.

## Handoff
Read-only zsh/fish validation-cell diagnosis. No local/Hosted tests, workflow edits, CI, or PR actions.

## Task

Hunt H-V33 fund: zsh/fish validation-matrix cells do not hard-fail when the shell binary is absent (silent skip risk). Test-only fixture guard in scope.

## PO disposition — 2026-11-30

The requested source-path comparison is complete. `context_terminal_test.go:460-467` uses the same `exec.LookPath`/`t.Fatalf` fail-fast branch for zsh and fish; `ci.yml:365-373` installs both in the owning `cli-3` CI cell. The behavior was introduced by commit `2e445a14fa56f801a6a80ad9f80bc548035a3b12` (0428-179). Hosted run 46514227784, job 142204218455, passed the `cli-3` cell with both binaries installed. This proves the live cell executes successfully; the absent-binary failure itself is established by the code path, not by that run. No implementation or extra CI run is warranted by this diagnostic. It overlaps the existing 0428-179 fix; Maintainer disposition is needed before closing this PR-less card.

- Evidence target: `evidence/2026-12-01/0428-301-shell-failfast.md`. Commit the read-only report on baseharbor-plan and hand off the measured SHA and file:line evidence.


## Luna-Disposition — 2026-12-01

The latest read-only evidence corrects the prior disposition: the fail-fast commit is on an unmerged feature branch and the test/setup are absent from current develop/main. Current mainline behavior is unproven. Hold for explicit Maintainer disposition; if restored, CI shell provisioning is a separately authorized `.github/**` change. No tests or implementation are authorized by this diagnostic. See [current-mainline report](../evidence/2026-12-01/0428-301-shell-failfast.md).

2026-12-01 refreshed evidence: fail-fast test exists only on unmerged branch; current mainline behavior is unproven. No implementation authorized by this diagnostic.

2026-12-01 refreshed evidence: fail-fast test exists only on unmerged branch; current mainline behavior is unproven. No implementation authorized by this diagnostic.
