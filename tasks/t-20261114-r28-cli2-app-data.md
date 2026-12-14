---
id: t-20261114-r28-cli2-app-data
card_number: 0428-064
card_short_title: Unify app data and TLS
type: task
areas: [cli, architecture]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Unify app data and TLS. Follow the owner working brief, command mapping and code entry index; revalidate current develop and the…"
kanban_title: 0428-064 · Unify app data and TLS
priority: high
depends_on: [t-20261114-r28-cli2-audit-events, t-20261114-r28-cli2-identity-secrets, t-20261214-app-secret-native-qualification, t-20261214-pre-admission-catalog-test-fixtures]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2024]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2024@3336a29ae5593e6d64ce65274a05a15cc0aa6faf"]
evidence: ["https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442", "https://github.com/mcpdev80/baseharbor/actions/runs/49283310108/job/151645682187", "https://github.com/mcpdev80/baseharbor/actions/runs/49283316740/job/151631458865", "https://github.com/mcpdev80/baseharbor/commit/1491aabd45c4336e396576c2109c78074858ef3c"]
kanban_scope: ["Existing app-data and TLS handlers and focused regression tests", "Scoped managed-secret metadata and authorization paths required by the app-data contract"]
kanban_acceptance: ["Reconcile the existing candidate with the approved app-data contract. Persist optional arbitrary secret types in managed storage and verify their actual readback. Keep selection and default masking compatible, and require the existing human reveal authorization for value output.", "Verify invalid TLS inputs fail before writes and a failed private-key write restores the previous pair.", "Preserve the shared CLI registration and generated inventory under 0428-069. Route changed behavior and focused regressions through existing checks."]
---

- [x] t-20261114-r28-cli2-app-data · CLI redesign: Unify app data and TLS #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2024](https://github.com/mcpdev80/baseharbor/pull/2024)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49283310108/job/151645682187), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49283316740/job/151631458865), [proof 4](https://github.com/mcpdev80/baseharbor/commit/1491aabd45c4336e396576c2109c78074858ef3c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-audit-events](t-20261114-r28-cli2-audit-events.md), [t-20261114-r28-cli2-identity-secrets](t-20261114-r28-cli2-identity-secrets.md), [t-20261214-app-secret-native-qualification](t-20261214-app-secret-native-qualification.md), [t-20261214-pre-admission-catalog-test-fixtures](t-20261214-pre-admission-catalog-test-fixtures.md)  
**Required by:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2024](https://github.com/mcpdev80/baseharbor/pull/2024)  
**Source:** 
<!-- /generated:links -->

## Goal

Unify app data and TLS. Follow the [owner working brief](../evidence/cli-redesign-20261114/brief.md), [command mapping](../evidence/cli-redesign-20261114/command-map.md) and [code entry index](../evidence/cli-redesign-20261114/code-entry-index.md); revalidate current `develop` and the owner-approved contract. This task is a bounded slice of existing umbrella `t-20261114-r28-cli-command-semantics`, not a second independent product.

## Scope

Implement app data env/secrets/services/tls UX, optional free secret types, masked lists and controlled --reveal; preserve TLS certificate/key pair verification and deterministic machine behavior.

## Entry points and ownership

- Starting points: `cmd/baha/app_secret.go; app_secret_tls.go; app_tls.go; app_env.go; app_access.go`. Verify exact current lines before changing files.
- Own only this slice and its dedicated tests; coordinate shared file writes and interface changes through the coordinator. `cmd/baha/commands.go`, shared parser/machine registry, `.github/**`, release notes and generated indexes are reserved for their respective integration/CI owners. Do not edit another worker's reserved files concurrently.
- One task/branch/PR per worker. Stop when dependency or safe behavior is undecided; do not guess or quietly weaken policy. No Console/Node Connector public repo implementation.

## Acceptance

Secret single/all selection, categories optional, invalid TLS denial, protected/unprotected contexts, no leaked values to logs or machine output, API parity.

- Preserve authorization, ownership, consent, plan/preflight/apply/verify and semantic parity across supported interfaces. Unimplemented/unverified capabilities must be explicit; no secret values in Git, logs, audit or normal machine output.
- Use English CLI UX and actionable guided/noninteractive failures. Apply owner rule: as little as possible, as much as necessary.

## Generated help for the existing secret commands

PR #2024 updates the existing `baha app secret list` and `baha app secret set` rows in the generated English and German command indexes. It also refreshes the same two commands and their parent command list in the CLI help snapshot. The [hosted CLI shard](https://github.com/mcpdev80/baseharbor/actions/runs/49281690295/job/151626016619) and [help snapshot check](https://github.com/mcpdev80/baseharbor/actions/runs/49281690295/job/151626016649) identified the mismatch. Shared registration, new command entries, completions and the remaining generated CLI material belong to [0428-069](t-20261114-r28-cli2-cli-integration.md).

## Required checks and handoff

- Before coding list exact test IDs/packages and fixture/runtime requirements for this slice; execute appropriate focused tests and record actual results at exact candidate SHA. If native Docker/Podman, real TLS or cross-repo proof is required by changed risk, unit fakes are not a substitute.
- Map every added/changed test to an existing CI check or native gate and its trigger. If routing is missing, coordinate with the CI owner and block acceptance until actual execution is proven. No parallel CI framework or indiscriminate full matrix.
- Handoff exact branch/PR/commit, tests → check/gate → trigger → actual result, remaining gaps, dependencies and shared-file conflicts. review worker/Owner-delegated Maintainer reviews and merges only after actual checks; never claim an independent review that did not occur. No release/tag authorized.

## Handoff

Historical read-only mapping established the original source and test baseline. [Core develop `8141ea8f`](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442)

- `appSecretCommand` owns secret set/list/delete and registers `tls-set`. `secret list` returns key names without values and has no `--reveal` or categories. Reveal authorization and value-free audit are in `secret_operations.go`, with default masking in `app_env.go`. [app_secret.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret.go#L21-L177) · [secret_operations.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/secret_operations.go) · [app_env.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_env.go#L108)
- `setApplicationTLSMaterialWithKeyReader` normalizes PEM/DER and checks the certificate/key pair and leaf validity. Pair and validity checks are inline and need extraction for direct unit coverage. `storeTLSMaterial` restores previous values on a failed private-key write, with no focused rollback test. `appTLSCommand` is the TLS observation entry point. [app_secret_tls.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret_tls.go) · [app_tls.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_tls.go#L103)
- Existing CLI tests include `TestReadSecretSetValueInteractiveUsesHiddenPromptWithoutPrintingValue`, `TestAppEnvMasksSecretsByDefaultAndRevealsExplicitly`, `TestAuthorizeHumanRevealDeniedRecordsRevealAudit`, `TestParseTLSSetArgs`, `TestNormalizeCertificateInputSupportsPEMAndDER` and the fixture-level `TestTLSMaterialPairMatchesAndValidityIsInspectable`. [app_secret_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret_test.go) · [app_env_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_env_test.go) · [secret_audit_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/secret_audit_test.go) · [app_secret_tls_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret_tls_test.go)
- On PRs to `develop`, **CI · Source & Quality** runs `BASEHARBOR_LOGS_ENABLED=false go test ./cmd/baha` in **Run release-source tests**. The catalog routes changes to `secret_operations.go`, `app_tls.go` and the help golden guard to Docker and Podman data-capabilities gates. `app_secret.go` and `app_secret_tls.go` lack source coverage rows, so the trusted planner fails closed on changes to those files. [CI workflow](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/.github/workflows/ci.yml) · [coverage catalog](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-coverage.json) · [PR planner](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-plan.py)


## Resumed candidate work

The Maintainer authorized inspection and scoped correction of the existing
candidate. The historical proposal restricted secret categories to a fixed
list and echoed them without persistent readback. The approved contract calls
for optional arbitrary types in the managed secret store. A CLI annotation
does not satisfy that requirement. Reuse managed TLS validation and the
existing reveal authorization and audit paths. Preserve shared registration
and generated inventories for 0428-069 and keep ongoing work on one
product PR when the reconciled candidate is ready.

The [first OpenBao backup and restore run](https://github.com/mcpdev80/baseharbor/actions/runs/49276822261) passed on integration `a0f63ea5558122005fab248837fc5fb13fe870cd`. The [next OpenBao run](https://github.com/mcpdev80/baseharbor/actions/runs/49281720845/job/151625997266) passed on integration `23e7400e7e9f83ddfd897b7c5b0042cfab4aa46a`. Its accompanying PR run found the help snapshot, authorization fixture and documentation build failures.

[BaseHarbor #2026](https://github.com/mcpdev80/baseharbor/pull/2026) integrated the trusted documentation dependency route as `d4e7a9ee24c5f6b1fd4c2e590d70984908dd1966`. The corrected [BaseHarbor #2024](https://github.com/mcpdev80/baseharbor/pull/2024) head `3336a29ae5593e6d64ce65274a05a15cc0aa6faf` includes the generated help, isolated authorization fixtures and compatible documentation dependencies.

The ready pull request passed [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49283310108/job/151645682187) on integration `e5acc2c07136202152f0f673a395b5fbbb1ff08c`. Both [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49283310108/job/151631733214) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49283310108/job/151631733551) ran `TestApplicationCapabilityLifecycleExistingCore/secrets`. The test verified typed CLI, MCP and HTTP writes to OpenBao, masked reads and validation of TLS material. The [focused OpenBao job](https://github.com/mcpdev80/baseharbor/actions/runs/49283316740/job/151631458865) ran and passed `TestApplicationSecretBackupRestoreRealOpenBao` on that same integration. Develop merge [`1491aabd45c4336e396576c2109c78074858ef3c`](https://github.com/mcpdev80/baseharbor/commit/1491aabd45c4336e396576c2109c78074858ef3c) preserves the tested tree `c16726f83189e5b0682d6eb5e2c564fdd3f9a9f9`.
