---
id: t-20261201-diagnose-1922-pr-context
card_number: "0428-368"
card_short_title: "diagnose 1922 event split"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: Luna (PO handoff)
kanban_status: review
kanban_lane: review
kanban_summary: "Diagnose the distinct failures observed on PR #1922 at one source SHA: the pullrequest attempt fails the zsh wrapper test, while…"
kanban_title: 0428-368 · diagnose 1922 event split
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1922]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46547655450", "https://github.com/mcpdev80/baseharbor/actions/runs/46545814431", "https://github.com/mcpdev80/baseharbor/actions/runs/46537026927", "https://github.com/mcpdev80/baseharbor/actions/runs/46537027021", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md"]
---


- [ ] t-20261201-diagnose-1922-pr-context · CI: diagnose PR 1922 event-specific failures #task #release/v0-4-28 #status/review #view/review #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Luna (PO handoff) · **Priority:** high  
    **PR:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46545814431), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46537026927), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46537027021), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO handoff)  
**Priority:** high  
**PRs:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
**Source:** 
<!-- /generated:links -->

## Goal

Diagnose the distinct failures observed on PR #1922 at one source SHA: the `pull_request` attempt fails the zsh wrapper test, while the separate `workflow_dispatch` validation fails a Perses test because `company-dev` is not configured. Determine the responsible event-specific setup or runner prerequisites and give one scoped recommendation.

## Scope

- Execution: read-only.
- In scope: PR #1922 at `9c0c78297c5b264502736997b1f1b1f4fd43bc71`, develop at `96f18baafd6cf25705a6c6c13324ca5de06324a9`, PR run 46545814431 attempt 2 / job 142313944834, workflow_dispatch run 46547655450 / job 142309321802, and develop-push runs 46537026927 and 46537027021. Inspect logs, event context, existing workflow/fixture setup, and the exact affected test source.
- Measured PR run 46545814431 is terminal failure on the named SHA; its `PR · Affected Go packages` log fails `TestEndToEndInstalledZshAndFishWrappers` and contains an audit-directory `mkdir` warning. It has no observed `company-dev` failure line. Measured workflow_dispatch run 46547655450 is terminal failure on the same SHA; its `validate` job fails `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases` at `app_perses_cli_test.go:506/:563` because target `company-dev` is unconfigured, with a related audit-directory warning.
- Compare event profiles and fixture/probe-target setup with the successful develop-push evidence. Determine whether `/tmp` audit warnings are causal failures or separate output; cite the logs.
- Keep the zsh/fish prerequisite issue separate; it is already tracked as Owner-scope blocker on 0428-327/#1890. Identify but do not modify that task.
- Out of scope: edits to product, tests, fixtures, CI/workflows, or runner configuration; local tests; CI triggers/reruns; PR comments/reviews/acceptance/merge; changing task 0428-322.

## Acceptance

- Record exact live PR head, develop SHA, and terminal state/head of every cited run. Mark any stale evidence explicitly.
- Name each failing test, job ID, and relevant log lines by run/event; do not describe the two event runs as one repeated failure.
- Compare the PR `pull_request` run and the `workflow_dispatch` run with develop-push runs; distinguish missing `company-dev`, missing shell prerequisite, and the audit-directory warning.
- Give one narrow recommendation with owner/scope classification and identify any required Owner-queue decision; otherwise mark the unresolved cause UNKNOWN.
- Save the report at `evidence/2026-12-01/0428-368-pr1922-context.md` in baseharbor-plan.

## Required checks

- None. This is a read-only CI/evidence diagnosis; do not run tests or CI.

## Dependencies and file ownership

- Owned files or areas: none; GitHub metadata/logs and existing source/runner configuration only.
- Shared files: none. Do not edit task 0428-322 or 0428-327.
- Evidence output: one report at `evidence/2026-12-01/0428-368-pr1922-context.md` in baseharbor-plan.

## Handoff

Dispatch after this card is published and Flash verifies the unique claim. Record the evidence path and one-line recommendation; no implementation or CI action.

2026-12-01 PO review: exact PR/event logs independently refreshed; distinct failure profiles and non-equivalent push evidence recorded in the Plan report. The company-dev fixture/provisioning cause remains UNKNOWN; no implementation or CI action authorized by this diagnostic.

Follow-up 0428-369 resolves the earlier UNKNOWN: both Perses cells omit test target isolation. The separate corrective card is 0428-370. Clarified that PR #1922 changes app_exec.go plus EN/DE docs; it does not touch the Perses test file.
