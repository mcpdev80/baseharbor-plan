---
id: t-20261201-perses-companydev-test-isolation
card_number: "0428-370"
card_short_title: "isolate Perses dashboard"
type: bug
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: Make both Perses dashboard status tests independent of runner-level default-target configuration so the workflow-dispatch…
kanban_title: 0428-370 · isolate Perses dashboard
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence:
  - https://github.com/mcpdev80/baseharbor/actions/runs/46547655450
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md
---

- [ ] t-20261201-perses-companydev-test-isolation · CI: isolate Perses dashboard target tests #task #release/v0-4-28 #status/planned #view/ready #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Ready to assign** · prerequisites accepted  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Make both Perses dashboard status tests independent of runner-level `default-target` configuration so the workflow-dispatch validation exercises application behavior with a known test target.

## Scope

- Refresh `develop` and active claims before starting. Use an isolated branch and PR; do not extend PR #1922 or the existing 0428-322 PRs.
- Owned file: `cmd/baha/app_perses_cli_test.go`.
- Call `configureTestTarget(t)` before target resolution in `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases` and `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed`, following the existing Perses test pattern. Preserve the tests' assertions and application behavior.
- Do not change production code, `.github/**`, runner configuration, authorization/consent behavior, or any unrelated test.
- Execution: implementation; tests run only in Hosted CI, never locally.

## Acceptance

- Both named tests use the isolated temporary `docker-dev` target before invoking target resolution; neither reads ambient `$HOME/.config/baseharbor/config.yaml`.
- Existing test IDs remain discoverable and are executed successfully in a Hosted `workflow_dispatch` validation run on the exact candidate SHA.
- The exact candidate PR run records the affected Go package result and `PR Selected Checks` success from GitHub Actions integration 15368. If a separate existing runner failure (including missing `zsh`, tracked on 0428-327) keeps required checks red, leave this card in review and do not accept or merge.
- Handoff records the exact source SHA, PR, test IDs, run/job IDs, event and terminal outcomes. No local test result counts as evidence.

## Required checks

Use the existing Hosted `workflow_dispatch` validation path that ran these two test IDs in run 46547655450, plus the exact-candidate PR CI path and `PR Selected Checks`. Do not add a workflow or trigger rule unless the existing path demonstrably stops selecting the tests; any `.github/**` gap is reported to Luna as an Owner-scope finding.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/app_perses_cli_test.go`.
- Shared files: none.
- Evidence: [0428-369 source diagnosis](../evidence/2026-12-01/0428-369-company-dev-provisioning.md).

## Handoff

Refresh all sources and claims, implement the fixture isolation in the two functions only, push a normal PR branch, and observe every Hosted run you trigger through terminal completion. Keep the missing-zsh issue separate from this fixture correction.
