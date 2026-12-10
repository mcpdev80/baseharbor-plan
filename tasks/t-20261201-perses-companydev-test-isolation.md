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
kanban_status: closed
kanban_lane: closed
kanban_summary: Make both Perses dashboard status tests independent of runner-level default-target configuration so the workflow-dispatch…
kanban_title: 0428-370 · isolate Perses dashboard
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1925]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46547655450", "https://github.com/mcpdev80/baseharbor/actions/runs/46561544081", "https://github.com/mcpdev80/baseharbor/actions/runs/46562987687", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-370-pr1925-handoff.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-370-codex-review-r1.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-370-codex-merge-gate.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46561544081", "https://github.com/mcpdev80/baseharbor/actions/runs/46562987687"]
  - https://github.com/mcpdev80/baseharbor/actions/runs/46547655450
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md
---

- [x] t-20261201-perses-companydev-test-isolation · CI: isolate Perses dashboard target tests #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1925](https://github.com/mcpdev80/baseharbor/pull/1925)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46561544081), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46562987687), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-370-pr1925-handoff.md), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-370-codex-review-r1.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-370-codex-merge-gate.md), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/46561544081), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46562987687), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/46547655450), [proof 10](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-369-company-dev-provisioning.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1925](https://github.com/mcpdev80/baseharbor/pull/1925)  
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

Use the existing Hosted `workflow_dispatch` validation path that ran these two test IDs in run 46547655450, plus the exact-candidate PR CI path and `PR Selected Checks`. Do not add a workflow or trigger rule unless the existing path demonstrably stops selecting the tests; any `.github/**` gap is reported to Coordinator as an Owner-scope finding.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/app_perses_cli_test.go`.
- Shared files: none.
- Evidence: [0428-369 source diagnosis](../evidence/2026-12-01/0428-369-company-dev-provisioning.md).

## Handoff

Refresh all sources and claims, implement the fixture isolation in the two functions only, push a normal PR branch, and observe every Hosted run you trigger through terminal completion. Keep the missing-zsh issue separate from this fixture correction.

2026-12-01 exact candidate PR #1925 head a775ac601a6b98658299af1c7358a5722fc2ef10; Run 46561544081 pull_request is still in progress. Affected Go packages job 142350088061 succeeded; Docker/Podman observability gates remain running; no acceptance. Lane must observe its own run to terminal and then run the card-required workflow_dispatch validation on this same head.


## Coordinator-Disposition (2026-12-01)

Coordinator END receipt verified and lane released. Both required Hosted runs are terminal success at exact head `a775ac601a6b98658299af1c7358a5722fc2ef10`; see [handoff evidence](../evidence/2026-12-01/0428-370-pr1925-handoff.md). PR Selected Checks succeeded on pull_request run 46561544081 via integration 15368. Move to Review; commission independent review of this exact SHA. No acceptance or merge.


## Independent review r1 — 2026-12-01

APPROVE on exact PR #1925 head `a775ac601a6b98658299af1c7358a5722fc2ef10`; verdict and witness recorded in [review evidence](../evidence/2026-12-01/0428-370-codex-review-r1.md). Coordinator confirms current PR head and one-file scope; pull_request run 46561544081 has Affected Go packages job 142350088061 and PR Selected Checks job 142354023046 successful, integration 15368. Workflow-dispatch run 46562987687 succeeded for unit/package, runtime integration and CLI smoke validation. Candidate is technically review-approved; task remains in Review until the authorized merge gate and remote merge are confirmed. No merge or acceptance recorded here.


## Merge and acceptance — 2026-12-01

PR #1925 was merged normally at `2026-12-01T03:36:37Z`; merge commit `64a16557d2a1493a15acbb8dffb464866c2471ee` is the current `develop` tip. The independent review approved exact candidate `a775ac601a6b98658299af1c7358a5722fc2ef10`; final MERGE gate evidence is [published here](../evidence/2026-12-01/0428-370-codex-merge-gate.md). Required `PR Selected Checks` succeeded on the exact candidate from run 46561544081, job 142354023046, GitHub Actions integration 15368; workflow-dispatch validation run 46562987687 also succeeded. All card criteria are met; accepted and closed after remote merge confirmation.

2026-12-01: independent review worker APPROVE, exact-head Hosted checks, and normal merge 64a16557d2a1493a15acbb8dffb464866c2471ee verified; card accepted and closed.
