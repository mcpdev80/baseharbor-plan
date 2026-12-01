---
id: t-20261201-diagnose-1922-company-dev-provisioning
card_number: "0428-369"
card_short_title: "trace company-dev fixture"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: Luna (PO handoff)
kanban_status: review
kanban_lane: review
kanban_summary: "Identify why the workflow-dispatch validation tests fail because target company-dev is absent, and determine whether the cause…"
kanban_title: "0428-369 · trace company-dev fixture"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1922]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46547655450", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md"]
  - https://github.com/mcpdev80/baseharbor/actions/runs/46547655450
  - https://github.com/mcpdev80/baseharbor/actions/runs/46545814431
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md
---

- [ ] t-20261201-diagnose-1922-company-dev-provisioning · CI: trace company-dev fixture setup #task #release/v0-4-28 #status/review #view/review #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Luna (PO handoff) · **Priority:** high  
    **PR:** [baseharbor#1922](https://github.com/mcpdev80/baseharbor/pull/1922)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46545814431), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-368-pr1922-context.md)  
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

Identify why the workflow-dispatch validation tests fail because target `company-dev` is absent, and determine whether the cause is test fixture setup/order or an external CI provisioning requirement. Give Luna a source-backed, ownership-scoped next action.

## Scope

- Execution: read-only.
- Refresh PR #1922 head, `develop`, and the cited run metadata first. Trace the setup and execution path for `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases` and `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed` in `cmd/baha/app_perses_cli_test.go`, including the helper/fixture that should provide target `company-dev`.
- Compare the workflow_dispatch profile in run 46547655450 / job 142309321802 with the pull_request profile in run 46545814431 / job 142313944834. Keep the separate missing-zsh result and the reveal-audit warning distinct.
- Determine whether the probe target is configured by a test-local fixture, earlier test/setup order, environment input, or workflow provisioning. Mark the cause UNKNOWN if source evidence cannot establish it.
- Out of scope: edits to product, tests, fixtures, CI or workflow files; local tests; CI triggers/reruns; PR comments/reviews/acceptance/merge. Do not modify task 0428-368, 0428-327, or PR #1922.

## Acceptance

- Record exact live PR head, `develop` SHA, event/run/job IDs and terminal states.
- Cite exact source files/lines showing how the tests are expected to obtain `company-dev`, and the first missing/incorrect setup step if established.
- State whether the fix belongs in a test-only fixture or an Owner-controlled CI/workflow boundary; if unresolved, say UNKNOWN and give one narrow next probe.
- Save the report at `evidence/2026-12-01/0428-369-company-dev-provisioning.md` in baseharbor-plan.

## Required checks

- None. Read-only source/log diagnosis only; do not run tests, CI or PR actions.

## Dependencies and file ownership

- Owned files or areas: none; inspect only GitHub metadata/logs and existing source/fixture/workflow declarations.
- Evidence output: one report at `evidence/2026-12-01/0428-369-company-dev-provisioning.md` in baseharbor-plan.

## Handoff

Dispatch after this card is published and Flash verifies the unique claim. Include the evidence path and one-line scope recommendation. No implementation or CI action.

Flash END w487 verified and lane released. Both failing Perses tests omit configureTestTarget(t), so they inherit the runner default; classification is test-only target isolation. Follow-up fix 0428-370 is ready. PR #1922 changes app_exec.go and the English/German CLI docs, not the Perses test file.
