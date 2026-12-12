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
kanban_status: planned
kanban_followup_needed: "Further inspection or implementation awaits separate Plan authorization to resolve the candidate deviation."
kanban_lane: planned
kanban_summary: "Unify app data and TLS. Follow the owner working brief, command mapping and code entry index; revalidate current develop and the…"
kanban_title: 0428-064 · Unify app data and TLS
priority: high
depends_on: [t-20261114-r28-cli2-audit-events, t-20261114-r28-cli2-identity-secrets]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442"]
kanban_scope: ["@read-only"]
kanban_acceptance: ["On the current develop commit, map app-data and TLS source entry points and focused existing tests, including secret masking and TLS validation seams.", "Record exact file paths, test names, and the existing CI route/trigger; identify gaps without running CI or changing code.", "Return a concise read-only handoff. Preserve all prerequisites, including 0428-058, for implementation and acceptance."]
---

- [ ] t-20261114-r28-cli2-app-data · CLI redesign: Unify app data and TLS #task #release/v0-4-28 #status/planned #view/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-audit-events](t-20261114-r28-cli2-audit-events.md), [t-20261114-r28-cli2-identity-secrets](t-20261114-r28-cli2-identity-secrets.md)  
**Required by:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md)  
**Priority:** high  
**PRs:** none  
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

## Required checks and handoff

- Before coding list exact test IDs/packages and fixture/runtime requirements for this slice; execute appropriate focused tests and record actual results at exact candidate SHA. If native Docker/Podman, real TLS or cross-repo proof is required by changed risk, unit fakes are not a substitute.
- Map every added/changed test to an existing CI check or native gate and its trigger. If routing is missing, coordinate with the CI owner and block acceptance until actual execution is proven. No parallel CI framework or indiscriminate full matrix.
- Handoff exact branch/PR/commit, tests → check/gate → trigger → actual result, remaining gaps, dependencies and shared-file conflicts. review worker/Owner-delegated Maintainer reviews and merges only after actual checks; never claim an independent review that did not occur. No release/tag authorized.

## Handoff

Read-only mapping is complete. Following a candidate deviation, any further inspection or implementation requires separate Plan authorization. [Core develop `8141ea8f`](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442)

- `appSecretCommand` owns secret set/list/delete and registers `tls-set`. `secret list` returns key names without values and has no `--reveal` or categories. Reveal authorization and value-free audit are in `secret_operations.go`, with default masking in `app_env.go`. [app_secret.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret.go#L21-L177) · [secret_operations.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/secret_operations.go) · [app_env.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_env.go#L108)
- `setApplicationTLSMaterialWithKeyReader` normalizes PEM/DER and checks the certificate/key pair and leaf validity. Pair and validity checks are inline and need extraction for direct unit coverage. `storeTLSMaterial` restores previous values on a failed private-key write, with no focused rollback test. `appTLSCommand` is the TLS observation entry point. [app_secret_tls.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret_tls.go) · [app_tls.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_tls.go#L103)
- Existing CLI tests include `TestReadSecretSetValueInteractiveUsesHiddenPromptWithoutPrintingValue`, `TestAppEnvMasksSecretsByDefaultAndRevealsExplicitly`, `TestAuthorizeHumanRevealDeniedRecordsRevealAudit`, `TestParseTLSSetArgs`, `TestNormalizeCertificateInputSupportsPEMAndDER` and the fixture-level `TestTLSMaterialPairMatchesAndValidityIsInspectable`. [app_secret_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret_test.go) · [app_env_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_env_test.go) · [secret_audit_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/secret_audit_test.go) · [app_secret_tls_test.go](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/cmd/baha/app_secret_tls_test.go)
- On PRs to `develop`, **CI · Source & Quality** runs `BASEHARBOR_LOGS_ENABLED=false go test ./cmd/baha` in **Run release-source tests**. The catalog routes changes to `secret_operations.go`, `app_tls.go` and the help golden guard to Docker and Podman data-capabilities gates. `app_secret.go` and `app_secret_tls.go` lack source coverage rows, so the trusted planner fails closed on changes to those files. [CI workflow](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/.github/workflows/ci.yml) · [coverage catalog](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-coverage.json) · [PR planner](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/scripts/pr-gate-plan.py)
