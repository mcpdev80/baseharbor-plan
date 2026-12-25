---
id: t-20261224-r29-coreless-secrets-materialization
card_number: "0429-060"
card_short_title: "Coreless Secrets startup"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: active
kanban_lane: active
kanban_summary: "Permit first application repository app up requesting Secrets on a genuinely absent, verified owned selected core runtime to…"
kanban_title: "0429-060 · Coreless Secrets startup"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2239"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r29-coreless-secrets-materialization · Coreless Secrets startup #task #release/v0-4-29 #status/active #view/active #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2239](https://github.com/mcpdev80/baseharbor/pull/2239)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2239](https://github.com/mcpdev80/baseharbor/pull/2239)  
**Source:** 
<!-- /generated:links -->

## Goal

Permit first application repository `app up` requesting Secrets on a genuinely absent, verified owned selected core runtime to enter the existing authorized selective provider materialization lifecycle, rather than fail its premature OpenBao readiness probe before the materialization can happen. Existing runtime readiness and access controls remain intact.

## Scope and ownership

- Initial write ownership: [cmd/baha/repository_up.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/repository_up.go), and focused existing `cmd/baha/repository_up_init_test.go` / `cmd/baha/runtime_repository_up_test.go` only where appropriate for the bounded regression. At observed exact Core ac352038, the ordinary repository route invokes `ensureRepositoryOpenBaoReady` before `executeApplicationApplyLifecycle` (lines 76–86), then `openBaoRuntime` requires an already existing compose runtime. Both activated real coreless selective/shared Secrets tests on rootless Podman 5.7.0 fail immediately before convergence on the missing composition path. Consequential fixture cleanup error is not an independent root.
- Recognize only the positively verified first materialization case: fresh authorized selected target, owned installation, legitimate absence of the required runtime, no conflicting ownership/realization evidence. Use the existing ordinary acknowledged mutation lifecycle and its exact candidate consent, ownership checks, selective SQL/OpenBao materialization, recovery and readiness (`app_apply.go:235–259`, `app_core_requirement.go:269–280`), not a new provisioning or authorization path. Do not equate any stat error, incomplete metadata, unknown target, stale or absent ownership/consent, damaged or foreign runtime, or a sealed/unauthenticated existing runtime with fresh absence.
- Preserve existing stopped/runtime reconciliation, fast workload-only route, manager auth/TLS and recovery/unseal requirements. Existing readiness checks must still fail closed when appropriate. No blanket bypass, privilege/state escalation, implicit Identity bootstrap, broad provider work, timeout adjustment, workflow/CI files, global configuration, or changes to shared lifecycle helpers under another card. Coordinate any truly required ownership-boundary expansion with the Architect first. One owning product PR; no CI-helper PR.

## Acceptance and required checks

- Focused regression covers fresh owned selected absence reaching existing consent-checked lifecycle before readiness with exact authorized case, and absent/stale consent produces no materialization or side effects. Existing/damaged/foreign/sealed/unverifiable or unauthenticated runtime continues to fail closed under the existing contract; workload-only and stopped/existing route unchanged. Verify exact selected target, no fallback to another runtime, no additional Identity or unauthorized provider ownership/changes. Preserve existing source/Go checks and runtime security assertions.
- With exact corrected candidate, run BOTH actual `TestSelectiveSecretsRuntimeAddRemoveReAdd` and `TestSharedSecretsRuntimePreservesSiblingAndRetiresLastConsumer` from `cmd/baha/app_secrets_selective_runtime_test.go` on each supported actual Docker and rootless Podman engine, using `BASEHARBOR_SECRETS_LIFECYCLE_ACCEPTANCE=1` and existing supported engine-selection contract. Observe real RUN/PASS for all four engine/test pairs: fresh selective materialization, add/remove/re-add and sibling preservation/last-consumer retirement, exactly owned cleanup and existing provider authorization/manager readiness. No skips, inferred success or only aggregate green; Docker comparator not executed at intake. Record exact candidate SHA, engine, activation, trusted CI route or exclusive disposable-host evidence and actual named outcomes.
- **Test binding:** existing affected Go unit/source checks plus existing `targeted-integration.yml:540–544` coreless shared Secrets route (the `[coreless-shared-secrets]` marker selects named tests); verify actual trusted planner selection on current base and use existing authorized exact native route or exclusive clean native QA lease if a named test is not selected. Both actual native tests and normal protected selected CI required before accepted. No new workflow or gate weakening, no release relabel, no fake PASS, no duplicate product or helper PR.

## Evidence and dependencies

See [native coreless Secrets materialization observation](../evidence/v0.4.29-coreless-secrets-materialization-2026-12-24.md). This is separate product route ordering, not 056 HA restart or 055 fixture cleanup, and initially disjoint from remaining 045/050–059 write scopes. No artificial dependency; native QA lease must be exclusive, after current queues end and clean ownership state is verified. Mandatory accepted result for 014 before 011 candidate preparation; no reverse edge.

### Current native acceptance result (2026-12-25, 22:21 CET)

- Exact product PR [#2239](https://github.com/mcpdev80/baseharbor/pull/2239), candidate `bbad1abfa458be0555dbdc092998ba545197b1fa`, base `e8083c4b278d76347de164168dc211d9bafc2693`: exclusive real Docker QA, activated `BASEHARBOR_SECRETS_LIFECYCLE_ACCEPTANCE=1`, actual `TestSelectiveSecretsRuntimeAddRemoveReAdd` **RUN / FAIL** (189.83s, exit 1), isolated cleanup verified. Initial selective materialization succeeded; subsequent shared Identity common union was incomplete because shared Keycloak runtime ownership was not verifiable, with `Provider consumer inventory is incomplete or damaged` at line 148. Broker retirement then also failed at line 112 because prior application intent was missing.
- This is a negative acceptance witness, not a PASS or evidence of any alternate root. The remaining named Docker test and both rootless Podman tests were not run on this candidate after the failure. The existing required four engine/test pairs and protected selected CI remain unchanged. Resolve the reproduced failure within the same owning product PR through normal technical rework; no acceptance or merge on this head on aggregate green alone.
