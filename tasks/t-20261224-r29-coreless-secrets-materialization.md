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

### Native Docker selective witness (2026-12-26 CET)

- Existing [PR #2239](https://github.com/mcpdev80/baseharbor/pull/2239), exact tested candidate [4dbe6e06054639d41de55ed33d67ee3a8bbc4aa0](https://github.com/mcpdev80/baseharbor/commit/4dbe6e06054639d41de55ed33d67ee3a8bbc4aa0), then-current develop `53c07b6329a03bff05feaa3ed1c3adeeeb8e6fec`, source tree `abcd51e8fcb281a27c6c70e4e9f6f026269a0efc`, source-stamped candidate binary SHA-256 `e75e8cb4bf0d6b7eb5fc81daee8bdfca7f134efa49e82bdf7776a77aeb90be0a`, test-only binary SHA-256 `d1769f79f04fe8ecab2999eaccc27fd3f3047d202c89dfba28c41ee99d4e19c9`, verified runtime image `sha256:d060dd48e552f8138cc6603c35e1ea3b2187e2acf841f62ac25b66b363683552`. Clean exclusive native rootless Docker, selected application PostgreSQL and Valkey, umask 022, activated `BASEHARBOR_SECRETS_LIFECYCLE_ACCEPTANCE=1 BASEHARBOR_TEST_RUNTIME=docker`.
- Actual `TestSelectiveSecretsRuntimeAddRemoveReAdd` **RUN / PASS** (428.10s, exit 0). Gate 02:53:58–03:02:04 CET, verified isolated cleanup 03:02:05 CET and lease released. Actual logs show add phase 7 provider containers/1 broker, remove phase 0 provider/broker with retained owned data volume, re-add phase 7 provider/1 broker. Stable system ID and verified deployment in all phases, runtime-retired owner and archived intent, actual selected provider containers absent with owned volume and protected ENV retained, same-owner reactivation and original generated secret unchanged without plaintext logging. The previously reproduced failure no longer occurred in this exact named test.
- One of four required native engine/test pairs passed, not acceptance. The matching Podman selective test failed below, and both shared named tests remain required. Normal protected [CI run 51879205089](https://github.com/mcpdev80/baseharbor/actions/runs/51879205089) on this exact head still has failures, including Go cli-2 `TestAppEditCommandCompleteProviderEditRunsRealLifecycle` and both Docker/Podman core-capability `TestApplicationCapabilityLifecycleExistingCore/sql` convergence failures, with fail-closed unverified shared SQL database/role cleanup refusal. The native selective witness does not waive those required checks. Preserve prior negative witness and all authorization/cleanup contracts; ordinary exact-head product review/rework required before any acceptance.

### Native Podman selective negative witness (same candidate, 2026-12-26 CET)

- Same exact PR #2239 candidate `4dbe6e06054639d41de55ed33d67ee3a8bbc4aa0`, tree `abcd51e8fcb281a27c6c70e4e9f6f026269a0efc`, then-current develop `53c07b6329a03bff05feaa3ed1c3adeeeb8e6fec`, same source-stamped candidate and test-only binary checksums above, matching local rootless Podman image ID `21210bab2eebbd36493647c5e366d1430a26fc3357e6a65e72b23e1f504eb489`. Independent clean exclusive rootless Podman 5.7.0 host, canonical application PostgreSQL and Valkey, umask 022, same Secrets activation and native provider, no Docker/Compose fallback.
- Actual `TestSelectiveSecretsRuntimeAddRemoveReAdd` **RUN / FAIL** (218.54s, exit 1), gate 03:04:46–03:09:33 CET, verified isolated cleanup 03:09:34 CET. Both rootful/rootless container and volume inventories empty, only default network, lease released.
- Primary failure before the first successful Secrets phase, [app_secrets_selective_runtime_test.go:148](https://github.com/mcpdev80/baseharbor/blob/4dbe6e06054639d41de55ed33d67ee3a8bbc4aa0/cmd/baha/app_secrets_selective_runtime_test.go#L148): managed PostgreSQL and OpenBao Quadlet services started (22.6s), OpenBao initialized and unsealed, then `Preparing application secret scope: OpenBao application secret namespace could not be initialized` (45.1s). Shared common union remained incomplete with OpenBao/PostgreSQL runtime ownership/state unverifiable. Secondary fixture cleanup line 116 reported incomplete provider consumer inventory. This differs from the previous Docker re-add/Identity ownership witness and does not establish a particular namespace-initialization defect without further diagnosis.
- Docker same exact head passed above; Podman did not. No additional shared named test was run after this failure. Preserve both outcomes and mandatory protected CI failures; normal same-PR technical rework must address the actual Podman namespace/materialization and fail-closed ownership issue while preserving authenticated security. Both named tests on both engines remain mandatory at the corrected exact candidate; no acceptance or additional broad exploratory test is authorized by this evidence.

### Current exact dual-engine selective acceptance failure (2026-12-26 UTC)

- Existing [PR #2239](https://github.com/mcpdev80/baseharbor/pull/2239) exact candidate `538f658385f250d6f55b07b5ec5fc7596f219ac7`, current develop `fd263f71dd257d8f1dbf8bf2871a7b73c8843490`, tree `606bbbe2214dbb04d0c4a458864ff3ae2cca7f69`, candidate binary SHA-256 `96af81817057b1c59ab1eb798473bf739f989cb6b8e470c0ce394802e67ce989`, test-only binary `6dd79a13039c268e998c27b88c01637754884d1ca81d47523a724f7c9df000e7`, source-stamped, per-engine runtime image and in-image binary checksum verified. Actual separate dedicated clean native QA VMs, exclusive leases, canonical application PostgreSQL and Valkey, umask 022, activated `BASEHARBOR_SECRETS_LIFECYCLE_ACCEPTANCE=1`. Podman used actual rootless Quadlet provider with no Docker/Compose fallback.
- Docker actual `TestSelectiveSecretsRuntimeAddRemoveReAdd` **RUN / FAIL 150.84s, exit 1**, gate 04:34:25–04:37:53Z, isolated cleanup verified 04:37:54Z, lease released. Phase 0 succeeded: 7 selected provider containers, 1 broker, stable system ID and verified deployment, retained owned volume. Phase 1 `need=false` expected provider/broker absence, but **7 provider containers / 0 broker** remained at `cmd/baha/app_secrets_selective_runtime_test.go:253`; secondary fixture cleanup line 112 failed with `isolated Secrets broker retirement: broker retirement requires its previously declared application intent`. Image `sha256:065e0a5eb48d67aebe586d4bc15f4aae472a1b72fd07ee8c926b1a91bdf19a47`. Native artifact `baseharbor-060-current-native.zvwWatjd/{source.txt,binary-sha256.txt,image-id.txt,run.log,results.tsv,artifacts/TestSelectiveSecretsRuntimeAddRemoveReAdd/gate.log}`.
- Podman actual same named test **RUN / FAIL 239.59s, exit 1**, gate 04:31:47–04:36:49Z, isolated cleanup verified 04:36:51Z, lease released. Phase 0 succeeded (6 provider containers / 1 broker, stable system ID and verified deployment, retained owned volume); phase 1 `need=false` retained **6 provider containers / 0 broker**, same primary line 253 and secondary line 112. Image `eb4a8e41fa47f6d3b3f195593715bdda673d84baf5fea16180cbec9be7b32333`. Native artifact `baseharbor-060-current-native.f8yAODX5/{source.txt,binary-sha256.txt,image-id.txt,run.log,results.tsv,artifacts/TestSelectiveSecretsRuntimeAddRemoveReAdd/gate.log}`.
- Relative to prior exact candidate `4dbe6e06`, Podman now gets past the old pre-phase-0 namespace initialization failure, but Docker regressed from actual phase-1 provider/broker zero and full re-add PASS; both engines now reproduce the same provider-retirement mismatch. Substantive change `39ba5fa20a119682012d36dcf7b6a83c97f2fe47` in `cmd/baha/application_management_dependency.go` and its tests restored conservative management-root retention when the connection inventory is unresolvable (tenantless included); this is the relevant code delta, not the unrelated subsequent 059 base merge. The owning technical correction must preserve genuinely active Core protection, authenticated ownership and fail-closed inventory semantics while distinguishing genuinely selective app-owned lifecycle and required last-consumer retirement; do not simply remove the new protection, weaken assertions, or bypass consent.
- This is a hard negative exact-head mandatory acceptance witness even though hosted [run 51894149618](https://github.com/mcpdev80/baseharbor/actions/runs/51894149618) succeeded. Both shared named tests intentionally not run after these selective failures; no further same-head repetition. All four engine/test pairs remain mandatory on corrected candidate. Preserve prior evidence and route normal same-PR rework; no acceptance or merge based on aggregate hosted green, and no card lane/resolution change by this evidence append.

### Gate-registration-only successor (2026-12-26 UTC)

- Public #2239 head `68e1857f3988a655cd6fd173fbf24b2e818d4968` is one commit ahead of the actual dual-engine negative witness head `538f658385f250d6f55b07b5ec5fc7596f219ac7` and contains exactly one changed path, `scripts/pre-release-integration.py` (+20/-2). The change registers both required Secrets lifecycle tests in the Docker and Podman coreless-lifecycle catalog and application shard with `BASEHARBOR_SECRETS_LIFECYCLE_ACCEPTANCE` and existing 25-minute test bounds. This is coverage/activation repair, not product retirement repair. At this read current develop is `a66bd5bc850879626614302663ac980660aea3d2`, while this product head remains one commit behind (`fd263f71dd257d8f1dbf8bf2871a7b73c8843490` merge base).
- Complete Git root trees are untruncated and every path except `scripts` has identical object identity; direct Git blobs for `cmd/baha/application_management_dependency.go` (`c64db30d56da06770799648dde8f8d3bb0ca3eab`), its regression test (`46dcc64f99425a32d3045bedf90b54d4664bbad7`) and `cmd/baha/app_secrets_selective_runtime_test.go` (`e73176192ed30feeb2a3649a4b0765647a9e5994`) are byte-identical across both heads. Therefore the previous actual native Docker 7/0 and Podman 6/0 provider/broker counts on selective phase 1 at `538f6583` remain an unresolved known failure; they are **historical exact-head results**, not a new native execution at `68e1857f`. No additional VM repetition was performed for this registration-only successor. A substantive same-PR correction with the complete four required engine/test pairs and normal protected checks remains necessary before acceptance; aggregate green alone cannot establish closure. This evidence append does not change the card lane or resolution.
