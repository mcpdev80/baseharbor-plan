---
id: t-20261201-diagnose-1922-pr-context
card_number: "0428-368"
card_short_title: "diagnose PR 1922 Perses probe"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: "Determine why the Perses dashboard tests require probe target company-dev on PR #1922 and fail in its PR-context validation…"
kanban_title: 0428-368 · diagnose PR 1922 Perses probe
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1922]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: [https://github.com/mcpdev80/baseharbor/actions/runs/46547655450, https://github.com/mcpdev80/baseharbor/actions/runs/46545814431, https://github.com/mcpdev80/baseharbor/actions/runs/46537026927, https://github.com/mcpdev80/baseharbor/actions/runs/46537027021]
---

- [ ] t-20261201-diagnose-1922-pr-context · CI: diagnose PR 1922 Perses probe target #task #release/v0-4-28 #status/planned #view/ready #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
    **Ready to assign** · prerequisites accepted  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46545814431), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46537026927), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46537027021)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine why the Perses dashboard tests require probe target `company-dev` on PR #1922 and fail in its PR-context validation while comparable develop-push runs pass. Recommend whether the cause belongs in the existing task, a test fixture, or an Owner-scope runner/CI correction.

## Scope

- Execution: read-only.
- In scope: PR #1922 at `9c0c78297c5b264502736997b1f1b1f4fd43bc71`, current `develop` at `96f18baafd6cf25705a6c6c13324ca5de06324a9`, Hosted runs 46547655450 and 46545814431, and develop-push runs 46537026927 and 46537027021. Inspect logs, event context, existing workflow/fixture setup, and the exact affected test source.
- First verify Run 46545814431 pull_request attempt 2 and job 142313944834 reach a terminal result on the named SHA; if it is still running, observe it to terminal before concluding.
- Explain whether `company-dev` is absent due to PR-event setup, a test-fixture contract, an isolation/tmp collision, or another measured cause. Keep the zsh/fish runner-cell failure separate and identify its existing Owner-queue tracking; do not fold that issue into this diagnosis.
- Out of scope: edits to product, tests, fixtures, CI/workflows, or runner configuration; local tests; CI triggers/reruns; PR comments/reviews/acceptance/merge; changing task 0428-322.

## Acceptance

- Record exact live PR head, develop SHA, and terminal state/head of every cited run. Mark any still-running or stale evidence explicitly.
- Name the failing test IDs, job IDs, and relevant log lines from each terminal PR-context run; compare their fixture/setup with the successful develop-push evidence.
- Distinguish the `company-dev` probe-target failure from `/tmp` reveal-audit collision and zsh/fish prerequisite failures; do not attribute an issue without a witness.
- Give one narrow recommendation with owner/scope classification and identify any required Owner-queue decision; otherwise mark the unresolved cause UNKNOWN.
- Save the report at `evidence/2026-12-01/0428-368-pr1922-context.md` in baseharbor-plan.

## Required checks

- None. This is a read-only CI/evidence diagnosis; do not run tests or CI.

## Dependencies and file ownership

- Owned files or areas: none; GitHub metadata/logs and existing source/runner configuration only.
- Shared files: none. Do not edit task 0428-322 or its PR.
- Evidence output: one report at `evidence/2026-12-01/0428-368-pr1922-context.md` in baseharbor-plan.

## Handoff

Dispatch after this card is published and Flash verifies the unique claim. A live run may be observed while it completes; no wait for unrelated PRs. Record the evidence path and one-line recommendation; no implementation or CI action.
