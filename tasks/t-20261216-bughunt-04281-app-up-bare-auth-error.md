---
id: t-20261216-bughunt-04281-app-up-bare-auth-error
type: bug
areas: [cli, access]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-no-input-exit-code-flip]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2109"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990237", "https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c"]
---

- [x] t-20261216-bughunt-04281-app-up-bare-auth-error · HF-13 · Structured app up authentication denial #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2109](https://github.com/mcpdev80/baseharbor/pull/2109)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990237), [proof 2](https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-no-input-exit-code-flip](t-20261215-bughunt-0428-no-input-exit-code-flip.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2109](https://github.com/mcpdev80/baseharbor/pull/2109)  
**Source:** 
<!-- /generated:links -->

## Goal

Bug Hunt #13: after Core READY but before first tenant initialization, repository-local app up --yes --plain returns bare operator OIDC configuration error (exit 1), whereas app list reports the structured denial and remediation (exit 2). The same authorization state must have the canonical error contract, without permitting deployment.

## Scope and implementation entry points

- [`cmd/baha/app_apply.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/app_apply.go): appApplyCommand propagates errors from routeRepositoryRuntimeUp and executeApplicationApplyLifecycle unchanged.
- [`cmd/baha/runtime_repository_up.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/runtime_repository_up.go): routeRepositoryRuntimeUp calls resolveApplication; [`cmd/baha/app_context.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/app_context.go#L180-L236) returns ensureOperatorAuthForBoundary errors directly on repository and named paths. Confirm precise failing route on current HF-01 candidate.
- [`cmd/baha/operator_auth_boundary.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/operator_auth_boundary.go#L55-L137) returns ErrConfigurationRequired when noninteractive/assumeYes; [`cmd/baha/error_surface.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/error_surface.go#L120-L129) already registers canonical sentinel classification. [`cmd/baha/main.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/main.go#L237-L284) human formatting only recognizes an existing machine.Error and otherwise prints raw error; JSON uses classifyMachineCLIError. Reuse shared classification from HF-07, not a second mapper.
- HF-07 owns generic class/exit mapping and remediation. HF-13 owns app up path parity (repository, named, compatibility entry point if supported) and command-level regression; if HF-07 fixes the source globally, do not implement it again: prove app up coverage and integrate only the missing regression. HF-01 owns authorization policy.
- No permission changes, no implicit tenant creation, no mutation or login triggered by --yes/--no-input; no disclosure of credentials, unauthorized tenant identity or raw sensitive details.

## Acceptance

- Managed Core READY without tenant/operator: app up produces a single canonical Error/Affected/Resolution/What to do envelope; real next step reflects first-tenant setup or login as applicable. Plain and JSON share semantic error/cause and the documented exit classification from HF-07; genuine invalid flags remain usage errors.
- Denial occurs before application/provider mutation, registry writes or workload start; authorized app up remains functional; Core-less legitimate adoption from HF-01 remains functional.
- Cover repository and registered-name routes, PTY/non-TTY, --yes/--no-input, plain/JSON/verbose, missing config vs expired session vs policy denial. Assert unchanged state and no duplicate presentation; no synthetic operator for actual denied journey.

## Required checks

- **Test binding:** contract — add the exact new CLI acceptance test to scripts/pr-go-unit-shard.py REQUIRED_CLIENT_TESTS (or extend an already-required equivalent).
- Proposed TestCLIAppUpAuthenticationErrorParity in cmd/baha; extend TestAssumeYesDoesNotBootstrapMissingOperatorAuth only as needed (currently tests sentinel, not command output). Exercise runWithIO and actual process error/exit path, including real valid manifest; compare app list/plan using HF-07 contract.
- Existing cli-package-tests / CLI shards, atomic/docker/data/capabilities and atomic/podman/data/capabilities (app_apply.go and operator_auth_boundary.go already map there). Reuse actual guided/managed fixture where needed to exercise READY/no-tenant and legitimate authenticated deployment. app_context.go/runtime_repository_up.go lack explicit matching entries in the inspected catalog: bind only actual touched sources in same PR; ensure existing native tests execute the new scenario, rather than claiming the catalog alone proves it.
- One card, one product PR, one selected CI flow; use existing checks, no blanket matrix or new framework. Record red baseline and green candidate SHA, exact test ID, check/gate, trigger and run URL/outcome. Prove relevant selection and unrelated non-selection; unresolved or skipped mandatory coverage blocks acceptance. Forward-port the applicable fix to develop through the established hotfix policy.

## Dependencies and scope

- Hotfix base: published v0.4.28; reproduce independently on the released line where reachable. If HF-01 masks the path, isolate the regression on the release source and demonstrate the real failure on the unpatched HF-01 candidate, rather than misclassifying a newly reachable path as absent.
- Do not duplicate or amend the currently running HF-01 implementation PRs [#2080](https://github.com/mcpdev80/baseharbor/pull/2080) (hotfix) and [#2076](https://github.com/mcpdev80/baseharbor/pull/2076) (develop). Reconcile their exact current state before starting. Coordinate any catalog changes with the active CI work, including [#2083](https://github.com/mcpdev80/baseharbor/pull/2083) and [#2085](https://github.com/mcpdev80/baseharbor/pull/2085).
- No release authorization or implementation claim.

## Public status history and evidence

- 2026-12-16: Baha-Bug-13-app-up-bare-auth-error.md, PR #2076 cbd5b9d97ff896bad76eb4797d1b20519b3982f6 with unrelated diagnostic probe patch. Source mechanism corroborated on hotfix base 4b0a2f4a7da3ba69880b83e2ccb31311548dde7a. Related HF-07 is not a duplicate implementation assignment; acceptance is command-specific and must be reconciled after its fix.

- 2026-12-16: Native rootless Podman reproduced the reported error on Core `279899d795ec4b9ed6393deb8ac92010f70ff0b4` after READY and before first-tenant setup. Repository `app up --yes --plain` exited 1 without remediation. JSON exited 1 with a null cause. The manifest checksum and running container list were unchanged.

- On 2026-12-16, TestCLIAppUpAuthenticationErrorParity and TestCLIAppUpDoesNotStartLoginInAutomation passed in CLI shard 1. The structured authentication cause and remediation agree in human and JSON modes, and automation remains noninteractive. The isolated source c6afe7a6 is an ancestor of the protected merge. The [exact shared CI](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457) checked `8e725dccca1b4bd4d05d11812a1b6ab220e17e29`. Technical self-review confirmed the accepted [merge tree](https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c) equals the tested tree and preserves the original product heads.
