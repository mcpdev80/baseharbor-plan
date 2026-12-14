---
id: t-20261114-r28-cli2-wizard-env
card_number: 0428-066
card_short_title: Env setup wizards
type: task
areas: [cli, architecture]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Environment setup wizards. Follow the owner working brief, command mapping and code entry index; revalidate current develop and…"
kanban_title: 0428-066 · Env setup wizards
priority: high
depends_on: [t-20261114-r28-cli2-audit-events, t-20261114-r28-cli2-env-delete, t-20261114-r28-cli2-org-env, t-20261214-environment-wizard-native-admission, t-20261214-pre-admission-catalog-test-fixtures]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1999"]
merge_heads: ["mcpdev80/baseharbor#1999@b902e66791b83c845e97b2a7c1bd28596568f5fc"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442"]
kanban_scope: ["Environment wizard and app setup behavior in the existing Core PR", "Focused CLI and deployment tests", "Exact source binding to existing native checks"]
kanban_acceptance: ["Verify and complete the existing environment wizard and app setup candidate. Require authorization consistent with the configured target and environment before any mutation, independent audit policy, stable environment identity, safe cancellation, and explicit delete-data consent.", "Keep shared command registration, machine coverage, and generated CLI material under 0428-069 ownership.", "Use the existing required Go and Docker/rootless Podman routes with exact candidate evidence. Preserve independent review and protected same-PR admission."]
---

- [x] t-20261114-r28-cli2-wizard-env · CLI redesign: Environment setup wizards #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1999](https://github.com/mcpdev80/baseharbor/pull/1999)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-audit-events](t-20261114-r28-cli2-audit-events.md), [t-20261114-r28-cli2-env-delete](t-20261114-r28-cli2-env-delete.md), [t-20261114-r28-cli2-org-env](t-20261114-r28-cli2-org-env.md), [t-20261214-environment-wizard-native-admission](t-20261214-environment-wizard-native-admission.md), [t-20261214-pre-admission-catalog-test-fixtures](t-20261214-pre-admission-catalog-test-fixtures.md)  
**Required by:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1999](https://github.com/mcpdev80/baseharbor/pull/1999)  
**Source:** 
<!-- /generated:links -->

## Goal

Environment setup wizards. Follow the [owner working brief](../evidence/cli-redesign-20261114/brief.md), [command mapping](../evidence/cli-redesign-20261114/command-map.md) and [code entry index](../evidence/cli-redesign-20261114/code-entry-index.md); revalidate current `develop` and the owner-approved contract. This task is a bounded slice of existing umbrella `t-20261114-r28-cli-command-semantics`, not a second independent product.

## Scope

Implement baha env new/edit/delete and app setup env guided choices, context resolution, account optional local, protected auth and audit independently configurable, final impacts and safe no-input.

## Entry points and ownership

- Starting points: `new cmd/baha environment wizard files, with shared registration owned by integration card`. Verify exact current lines before changing files.
- Own only this slice and its dedicated tests; coordinate shared file writes and interface changes through the coordinator. `cmd/baha/commands.go`, shared parser/machine registry, `.github/**`, release notes and generated indexes are reserved for their respective integration/CI owners. Do not edit another worker's reserved files concurrently.
- One task/branch/PR per worker. Stop when dependency or safe behavior is undecided; do not guess or quietly weaken policy. No Console/Node Connector public repo implementation.

## Acceptance

TTY choice/cancel, existing organization env and auto UID, local no-user, protected auth, required policy, Keep data default, explicit delete confirmation and error remediation.

- Preserve authorization, ownership, consent, plan/preflight/apply/verify and semantic parity across supported interfaces. Unimplemented/unverified capabilities must be explicit; no secret values in Git, logs, audit or normal machine output.
- Use English CLI UX and actionable guided/noninteractive failures. Apply owner rule: as little as possible, as much as necessary.

## Required checks and handoff

- Before coding list exact test IDs/packages and fixture/runtime requirements for this slice; execute appropriate focused tests and record actual results at exact candidate SHA. If native Docker/Podman, real TLS or cross-repo proof is required by changed risk, unit fakes are not a substitute.
- Map every added/changed test to an existing CI check or native gate and its trigger. If routing is missing, coordinate with the CI owner and block acceptance until actual execution is proven. No parallel CI framework or indiscriminate full matrix.
- Handoff exact branch/PR/commit, tests → check/gate → trigger → actual result, remaining gaps, dependencies and shared-file conflicts. review worker/Owner-delegated Maintainer reviews and merges only after actual checks; never claim an independent review that did not occur. No release/tag authorized.

## Handoff

Historical read-only mapping was completed before implementation resumed. [Core develop `8141ea8f`](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442)

- `baha env` exposes only `show` and `destroy`. `envDestroyShow` resolves target and `BASEHARBOR_ENVIRONMENT` before reading the durable identity via `GetEnvironment`. The CLI has no focused `env show` test or `new`, `edit` and `delete` leaves. Go has environment creation, `RenameEnvironment` and association operations, with rename and association still unwired to this CLI. [env_destroy.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/env_destroy.go) · [environment.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/internal/environment/environment.go) · [environment_identity.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/internal/deployment/environment_identity.go) · [environment_association.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/internal/deployment/environment_association.go)
- App setup prompts for an environment with `dev` as the default. `resolveApplicationEnvironment` handles app context, and `noInput` reads the CLI input policy. Existing focused tests include `TestAppNewWizardEOFCancelsEarlyPromptsWithoutWriting`, `TestAppWizardControllerNonTTYNoInputAndInitiallyCancelled` and `TestRenamePreservesEnvironmentAssociations`. [app_init_selection.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_init_selection.go#L56) · [app_context.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_context.go#L99-L110) · [ux.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/ux.go#L51) · [app_new_eof_matrix_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_new_eof_matrix_test.go) · [app_wizard_controller_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_wizard_controller_test.go) · [environment_identity_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/internal/deployment/environment_identity_test.go)
- `TestCLIEnvDestroyPreviewWithoutYesStopsWithoutMutation`, `TestCLIEnvDestroyDeleteDataRequiresExplicitConsent` and `TestCLIEnvDestroyDeleteDataNoInputRequiresSeparateFlag` cover preview, consent and no-input behavior. `TestEnvironmentDestroyNativeLifecycle` requires `BASEHARBOR_ENV_DESTROY_ACCEPTANCE=1`, set by the Docker and Podman environment-destroy native gates. [env_destroy_integration_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/env_destroy_integration_test.go) · [native gate runner](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/ci-native-pr-gate.sh#L139-L142)
- On PRs to `develop`, changes to `env_destroy.go` map to Docker and Podman coreless-lifecycle. The planner also has an environment-destroy scope route, deployment and CLI package checks, and exact wizard component routes. `internal/environment` lacks planner routing and `app_context.go` falls to the unresolved CLI source rule. [CI workflow](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/.github/workflows/ci.yml) · [PR planner](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-plan.py) · [coverage catalog](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-coverage.json)


## Resumed candidate work

The Maintainer authorized work on the existing
[Core PR #1999](https://github.com/mcpdev80/baseharbor/pull/1999).
The previous implementation hold is lifted. The product review must
verify that create, rename and association changes use the configured
authorization boundary before writing. Audit policy is independent of
authorization. A missing authorization decision cannot be reported as
an allowed action.

## Authorization and integration order

PR #1999 owns the authorization identities and policy checks for creating or renaming an environment and attaching or detaching an application. Include the exact authorization registrations and focused tests needed to exercise these handlers in #1999. [0428-069](t-20261114-r28-cli2-cli-integration.md) follows acceptance of this card and owns the unified command tree, aliases, completion, generated help and machine-interface integration. The environment destroy alias continues to delegate to the existing destructive lifecycle. [BaseHarbor machine operation registry](https://github.com/mcpdev80/baseharbor/blob/49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49/internal/machine/contract.go)

Bind each write to the selected Target, environment and application identity where applicable. A rename must preserve the configured protection when the selector changes. Reuse verified host-local authority when explicit policy permits account-free operation. Exercise authenticated allow and denial, host-local allow and denial, and target and environment mismatches before mutation. Keep the existing independent source review, protected admission and native runtime checks.

## Verified integration

[Core #1999](https://github.com/mcpdev80/baseharbor/pull/1999) merged into Develop as [`c2685fef3ece40b99f0b004effa91f983ca39fa6`](https://github.com/mcpdev80/baseharbor/commit/c2685fef3ece40b99f0b004effa91f983ca39fa6). The merged tree matches integration `f62f77f8db3d788860049f627352c99d38c1bed3` on base `1b05df0af70efbdb9cd9faa05e220e2ce632dc8b`, qualified at head `b902e66791b83c845e97b2a7c1bd28596568f5fc`.

The [selected PR run](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512) passed [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151710842991), the source and public contract checks, and all four Go unit shards. [Shard 0](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697736730) verified attachment creates the environment. [Shard 1](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697736779) verified both-selector rename protection, independent audit policy and refusal of ambiguous mutation. [Shard 2](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697736819) verified terminal consent and agent discovery.

`TestEnvironmentWizardNativeRegistryAuthority` passed on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697884233) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697884297). `TestEnvironmentDestroyNativeLifecycle` passed on [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697884256) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697884268). These checks close the dedicated wizard and authorization work. The unified command tree, completions, generated help and machine-interface integration are tracked in [0428-069](t-20261114-r28-cli2-cli-integration.md).
