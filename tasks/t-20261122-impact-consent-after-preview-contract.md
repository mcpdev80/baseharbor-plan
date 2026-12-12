---
id: t-20261122-impact-consent-after-preview-contract
card_number: 0428-226
card_short_title: Stale consent on target change
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Prove that env destroy rejects preview consent when the resolved target changes before apply.
kanban_title: 0428-226 · Stale consent on target change
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2001", "mcpdev80/baseharbor#1627"]
merge_heads: ["mcpdev80/baseharbor#2001@516acb0ddfdbf111a0e6188d2ee4d883f716082e", "mcpdev80/baseharbor#1627@fe4027f7986502a825b2c701fb53725f39434435"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1627", "https://github.com/mcpdev80/baseharbor/pull/2001", "https://github.com/mcpdev80/baseharbor/commit/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3", "https://github.com/mcpdev80/baseharbor/actions/runs/48969254822"]
kanban_followup_needed: ""
kanban_scope: [cmd/baha/env_destroy_integration_test.go, cmd/baha/app_coreless_runtime_test.go]
kanban_acceptance: ["Add one deterministic target-rebinding stale-consent regression to the existing native lifecycle test.", "In TestCorelessFreshWorkloadRuntimeLifecycle, assert that the old digest is rejected as stale, the current digest is nonempty and differs from the old digest, and the exact emitted hint is ‘To proceed, re-run with --confirm-candidate <hash> to acknowledge this exact submission.’ with <hash> replaced by the current digest. Preserve the existing checks.", "Prove the assertions execute and pass on the exact candidate in both existing coreless-lifecycle gates."]
---

- [x] t-20261122-impact-consent-after-preview-contract · Env destroy: reject stale consent after target rebinding #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#2001](https://github.com/mcpdev80/baseharbor/pull/2001), [baseharbor#1627](https://github.com/mcpdev80/baseharbor/pull/1627)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1627), [proof 2](https://github.com/mcpdev80/baseharbor/pull/2001), [proof 3](https://github.com/mcpdev80/baseharbor/commit/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/48969254822)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#2001](https://github.com/mcpdev80/baseharbor/pull/2001), [baseharbor#1627](https://github.com/mcpdev80/baseharbor/pull/1627)  
**Source:** 
<!-- /generated:links -->

## Goal

Prove that `env destroy` rejects preview consent when the resolved target changes before apply.

## Scope

- The consent fix merged in [BaseHarbor #1627](https://github.com/mcpdev80/baseharbor/pull/1627), merged PR head `fe4027f7986502a825b2c701fb53725f39434435`, merge `acc343239681feb235a33cf00c8ea754c537291f`. Keeper #2 already expects a `runtime-retired` deployment owner and a reported `stopped` status. Production status behavior stays as merged.
- The complete write set is `cmd/baha/env_destroy_integration_test.go` and `cmd/baha/app_coreless_runtime_test.go`. Add one deterministic target-rebinding case under `TestEnvironmentDestroyNativeLifecycle` and update the confirmation hint assertion in `TestCorelessFreshWorkloadRuntimeLifecycle`. Preserve the production consent contract and merged PR.
- The slice has no dependency on 0428-064. The verified 0428-064, 0428-066 and 0428-430 file sets do not include either test file. [0428-430](t-20261211-impact-consent-gate-source-mapping.md) is required only for candidates that change `cmd/baha/application_provider_authorization.go` or `internal/application/provider_preferences.go`. Those files belong outside this slice. Changes to protected native source minima still require independent approval for the exact PR, base and head.

## Acceptance

- State which preview-consent bindings are re-resolved at apply time, including target, deployment UUID, stop plan/mode and retirement scope. Demonstrate that changing the resolved target after preview deterministically rejects the captured consent with `stale-impact-consent` before destructive effects.
- In `TestCorelessFreshWorkloadRuntimeLifecycle`, preserve all existing checks, including the check that the refusal leaves the configured deployment record unchanged. Assert that the old digest is still rejected as stale, that the current digest is nonempty and differs from the old digest, and that the emitted confirmation hint is exactly `To proceed, re-run with --confirm-candidate <hash> to acknowledge this exact submission.`, with `<hash>` replaced by the current digest.
- Record passing, non-skipped execution of the new case on the same exact product head in both Docker and rootless Podman. Include the integration SHA if distinct, gate trigger, run URLs and outcomes. Historical #1627 results do not qualify the new case.

## Required checks

- **Test binding (contract, native required tests).** Add the case inside `./cmd/baha` → `TestEnvironmentDestroyNativeLifecycle`, already named in the native catalog’s `required_test_names`. The existing test-file mapping from #1627 selects both `native/docker/environment-destroy` and `native/podman/environment-destroy` when this path changes, with the corresponding `integration/docker/coreless-lifecycle` and `integration/podman/coreless-lifecycle` runtime coverage. Prove selection and actual execution in both isolated runtimes with `BASEHARBOR_ENV_DESTROY_ACCEPTANCE=1`. For the `cmd/baha/app_coreless_runtime_test.go` change, prove selection and actual execution of `./cmd/baha` → `TestCorelessFreshWorkloadRuntimeLifecycle` through the existing Docker and rootless Podman coreless-lifecycle gates with `BASEHARBOR_CORELESS_ACCEPTANCE=1`. Record the assertion results and parent test PASS for each test per runtime on the same exact candidate. Missing, skipped, failing or head-mismatched execution blocks acceptance.

## Public status history and evidence

- Accepted and merged via [BaseHarbor #2001](https://github.com/mcpdev80/baseharbor/pull/2001) into `develop`: reviewed exact head `516acb0ddfdbf111a0e6188d2ee4d883f716082e`, merge commit [`f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3`](https://github.com/mcpdev80/baseharbor/commit/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3) (`2026-12-12T11:57:08Z`). Prior consent fix remains preserved in merged [BaseHarbor #1627](https://github.com/mcpdev80/baseharbor/pull/1627) (`fe4027f7986502a825b2c701fb53725f39434435`, merge [`acc343239681feb235a33cf00c8ea754c537291f`](https://github.com/mcpdev80/baseharbor/commit/acc343239681feb235a33cf00c8ea754c537291f)).
- Re-resolved preview-consent bindings at apply time (`cmd/baha/env_destroy.go`, `cmd/baha/app_runtime_retirement.go`, `cmd/baha/application_stop_impact.go`): target definition and protected config owner bytes (`configPath`), exact deployment UUID (`--uuid`), stop plan/mode (`applicationStopModeKey` / `authorizeApplicationStop`), and retirement scope (`buildApplicationRuntimeRetirementPlan` / `retirementPlanID`). Rebinding the target's `DeploymentPolicy` after preview deterministically rejects the captured preview consent with `stale-impact-consent` before destructive effects, leaving the environment identity and running workload intact; restoring the original config bytes allows the real KEEP destroy to succeed with the original preview consent.
- Exact-candidate CI evidence on head `516acb0ddfdbf111a0e6188d2ee4d883f716082e` (integration merge `3a6e5b96` against `develop` `5348f2b8977d5444d4caaba2c5547ff4340192b3`) in [CI · PR #2001 run 48969254822](https://github.com/mcpdev80/baseharbor/actions/runs/48969254822) (trigger: PR diff touching `cmd/baha/env_destroy_integration_test.go` and `cmd/baha/app_coreless_runtime_test.go`):
  - `PR Selected Checks`: [PASS](https://github.com/mcpdev80/baseharbor/actions/runs/48969254822/job/150620083311) (28 executed jobs `SUCCESS`; 78 unselected/candidate jobs `SKIPPED` and not counted as passed evidence).
  - `./cmd/baha` → `TestEnvironmentDestroyNativeLifecycle` (`BASEHARBOR_ENV_DESTROY_ACCEPTANCE=1`): non-skipped `PASS` in Docker [`native/docker/environment-destroy`](https://github.com/mcpdev80/baseharbor/actions/runs/48969254822/job/150616209773) (`17.56s`) and rootless Podman [`native/podman/environment-destroy`](https://github.com/mcpdev80/baseharbor/actions/runs/48969254822/job/150616209829) (`20.91s`).
  - `./cmd/baha` → `TestCorelessFreshWorkloadRuntimeLifecycle` (`BASEHARBOR_CORELESS_ACCEPTANCE=1`, exact confirmation sentence assertion preserved with stale refusal and unchanged record check): non-skipped `PASS` in Docker [`integration/docker/coreless-lifecycle · foundation`](https://github.com/mcpdev80/baseharbor/actions/runs/48969254822/job/150616216141) (`62.59s`) and rootless Podman [`integration/podman/coreless-lifecycle · foundation`](https://github.com/mcpdev80/baseharbor/actions/runs/48969254822/job/150616216171) (`75.89s`).

<details>
<summary>Interne Notiz</summary>

Auf `develop` `b5c6d05663071ff0b00d053d6fa5e98e801ca1dd` ist Keeper #2 seit #1627 im Test korrigiert. Für den PR-Head fand sich kein abrufbarer Check-Nachweis. Der frühere Lauf `44961334018` auf `b3b0c2c9efc` meldete in beiden Runtimes `stale-impact-consent`. [Merge](https://github.com/mcpdev80/baseharbor/commit/acc343239681feb235a33cf00c8ea754c537291f), [Keeper #2](https://github.com/mcpdev80/baseharbor/blob/fe4027f7986502a825b2c701fb53725f39434435/cmd/baha/env_destroy_integration_test.go#L134-L141), [spätere Diagnose](../evidence/r28-welle5-2026-11-22/impact-consent-contract/round-1-1627.md), [früherer CI-Befund](../evidence/r28-welle5-2026-11-22/impact-consent-contract/round-3-drift-report.md), [Bindungsanalyse](../evidence/r28-welle5-2026-11-22/env-destroy-gate/impact-consent-contract-placement.md), [Gate-Katalog](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/scripts/pr-gate-coverage.json#L2156), [Gate-Aufruf](https://github.com/mcpdev80/baseharbor/blob/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd/scripts/ci-native-pr-gate.sh#L139-L142).

Geprüfte PR-/Branch-Diffs gegen ihre Basis:

- **0428-064** (lokal `cfec9ee826c08b6d3c101ba08b2e2ac857c75269`) umfasst `cmd/baha/{app_secret.go,app_secret_test.go,app_secret_tls.go,app_secret_tls_test.go,machine_coverage.go,secret_operations.go,testdata/cli-help-golden.txt}`, `docs/{cli/command-index.md,de/cli/command-index.md,reference/cli-machine-coverage.md}` und `scripts/pr-gate-coverage.json`. [0428-064](t-20261114-r28-cli2-app-data.md)
- **0428-066** ([#1999](https://github.com/mcpdev80/baseharbor/pull/1999/files), Head `207685a88c211f2c991bcacb569e38ca8d33bdb8`) umfasst `cmd/baha/{app.go,app_setup_env.go,app_setup_env_test.go,commands.go,env_wizard.go,env_wizard_test.go,machine_coverage.go}`, `docs/internal/0428-066-plan.md`, `internal/deployment/{environment_lifecycle.go,environment_lifecycle_test.go}` und `scripts/{pr-gate-coverage.json,pr-native-source-minima.json}`.
- **0428-430** (lokal `a99d82fe7d5dd433265417988a486e3b415ef74a`) umfasst `cmd/baha/application_provider_authorization.go`, `internal/application/provider_preferences.go` und `scripts/{pr-gate-coverage.json,pr-gate-plan.py,pr-native-source-minima.json,test_pr_gate_coverage.py,test_pr_gate_plan.py}`. Der exakte Freigabevorbehalt für die geschützten Minima gilt weiter. [0428-430](t-20261211-impact-consent-gate-source-mapping.md)

</details>
