---
id: t-20261214-app-secret-native-qualification
card_number: "0428-438"
card_short_title: "qualify app secret backup"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: The Trusted Plan resolves the approved application-secret sources in 0428-064 while retaining all existing authorization and…
kanban_title: "0428-438 · qualify app secret backup"
priority: high
depends_on: [t-20261214-native-minima-candidate-replay]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2023]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2023@bb051d5ad1d7caca9993cb711c44a1abb3c11f0b"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49276194851", "https://github.com/mcpdev80/baseharbor/commit/b5b13ff943702d5aeebde50f2cf00f624a1a8bc7"]
---

- [x] t-20261214-app-secret-native-qualification · CI qualifies admitted app secret sources and the OpenBao backup regression #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2023](https://github.com/mcpdev80/baseharbor/pull/2023)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49276194851), [proof 2](https://github.com/mcpdev80/baseharbor/commit/b5b13ff943702d5aeebde50f2cf00f624a1a8bc7)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-native-minima-candidate-replay](t-20261214-native-minima-candidate-replay.md)  
**Required by:** [t-20261114-r28-cli2-app-data](t-20261114-r28-cli2-app-data.md), [t-20261214-pre-admission-catalog-test-fixtures](t-20261214-pre-admission-catalog-test-fixtures.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2023](https://github.com/mcpdev80/baseharbor/pull/2023)  
**Source:** 
<!-- /generated:links -->

## Goal

The Trusted Plan resolves the approved application-secret sources in [0428-064](t-20261114-r28-cli2-app-data.md) while retaining all existing authorization and runtime gates. The existing focused OpenBao backup job supplies the separate exact-candidate backup witness.

## Scope

- Keep the existing protected exact-PR/base/head admission rule. Bind only the scoped application-secret CLI, HTTP and MCP handlers, OpenBao sources and their paired tests.
- Use the existing `Targeted · Integration` workflow with `gate=openbao-backup` and the exact product integration SHA as `ref`. This job runs `TestApplicationSecretBackupRestoreRealOpenBao` against rootless Docker. Keep both data-capabilities jobs and every existing required check.
- Limit the CI correction to the Trusted Plan and its focused tests. The product implementation and candidate catalog stay together under 0428-064.

## Acceptance

- Without exact admission, or when either native engine binding is missing, the Trusted Plan rejects the scoped production change.
- The supplemental OpenBao backup job checks out the same integration SHA as the required product PR checks. Acceptance requires a successful terminal job with an explicit pass for the named test. An absent, skipped, failed or mismatched run leaves the backup witness outstanding.
- Record hosted validation for the exact CI correction. The named OpenBao witness and all independently required product checks must pass on the final product candidate before accepting 0428-064.

## Required checks

- **Test binding** — Existing required planner suite. `ApprovedNativeMinimaLifecycleResolutionTests.test_application_secret_routes_require_exact_admission_and_both_data_checks` executes in `PR · Validation · pr-planner-tests` on the ready CI correction.
- Verify workflow policy, `PR · Trusted Plan`, the existing candidate checks and `PR Selected Checks` for the exact CI correction. Verify the named backup witness in the existing `Targeted · Integration · openbao-backup` job on the exact product integration alongside its selected PR checks.

## Integration evidence

[BaseHarbor #2023](https://github.com/mcpdev80/baseharbor/pull/2023) passed [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49276194851/job/151608060426) at exact head `bb051d5ad1d7caca9993cb711c44a1abb3c11f0b`. The delegated Maintainer merged it as [Develop commit b5b13ff9](https://github.com/mcpdev80/baseharbor/commit/b5b13ff943702d5aeebde50f2cf00f624a1a8bc7), with the tested integration tree. The protected product admission and named backup evidence remain on the separate product card.
