---
id: t-20261229-r30-trusted-native-backend-telemetry-families
card_number: "0430-026"
card_short_title: "Trusted backend OTLP gates"
type: bug
areas: [testing, security, runtime]
release: v0.4.30
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Correct a distinct reusable defect in protected CI policy: exact existing and new backend TLS, Valkey, runtime resource…"
kanban_title: "0430-026 · Trusted backend OTLP gates"
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2297"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2297", "https://github.com/mcpdev80/baseharbor/actions/runs/52438418826/job/162216274416", "https://github.com/mcpdev80/baseharbor/commit/2bc4be2fc5339f66202038ef2162afa5dd247004"]
merge_heads: ["mcpdev80/baseharbor#2297@d7c1152359739f8c6369da68a5267b1b7d52570f"]
---

- [x] t-20261229-r30-trusted-native-backend-telemetry-families · Trusted native backend and OTLP families #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2297](https://github.com/mcpdev80/baseharbor/pull/2297)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2297), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/52438418826/job/162216274416), [proof 3](https://github.com/mcpdev80/baseharbor/commit/2bc4be2fc5339f66202038ef2162afa5dd247004)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261224-r30-otlp-native-tls](t-20261224-r30-otlp-native-tls.md), [t-20261224-r30-valkey-app-native-tls](t-20261224-r30-valkey-app-native-tls.md), [t-20261229-r30-trusted-valkey-native-test-family](t-20261229-r30-trusted-valkey-native-test-family.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2297](https://github.com/mcpdev80/baseharbor/pull/2297)  
**Source:** 
<!-- /generated:links -->

## Goal

Correct a distinct reusable defect in protected CI policy: exact existing and new backend TLS, Valkey, runtime resource reconciliation and OTLP semantic production splits need the protected base to select their existing dedicated Docker and rootless Podman gates. Preserve strict unknown-source rejection and existing registered ownership precedence. The Owner approved this independent general CI correction on 2026-12-29; the existing 008 and 015 product fixes remain on their original cards and PRs without an exception.

## Scope

- Exact four write paths: scripts/validate-pr-gate-coverage.py, scripts/test_pr_gate_coverage.py, scripts/test_pr_gate_plan.py, scripts/test_pr_native_gate_plan.py. Extend the existing trusted family and surface map only for anchored exact production names: internal/application/valkey_ha.go, valkey_credential_rotation.go and its helpers/runtime splits; backend_tls.go, provider_pki_rotation_runtime.go, runtime_backend_probe.go, runtime_lifecycle.go; internal/telemetry/otlp.go, otlp_identity.go, realization.go and runtime_retirement.go. Enumerated linux/darwin/windows suffix variants only; no generic package authority, arbitrary suffix, test path or unrelated production path.
- Family selection must preserve previous gates and require both engines' durable-key-value, RabbitMQ and MongoDB existing dedicated provider checks where the shared production seams operate on those providers; SQL/data and existing lifecycle/connectivity/observability/policy/recovery where applicable. OTLP must select both observability/Tempo and native/integration coreless-lifecycle, with existing registered native consumer handoff. Runtime resource reconciliation must retain both native selective backend cleanup and data-capability gates. Existing registered entries, native selector and protected surfaces remain authoritative.
- No workflow, release catalog, variable, protected rules, migration override, product source, 008/015 branch changes or candidate-owned authority. No helper PR for either product task. One normal product PR against develop; coordinate implementation outside dispatcher to avoid duplicate worker launch.

## Acceptance and required checks

- Existing focused validator, trusted planner and native selector suites: per-file exact gate selection, both engines, unknown or malicious suffix/test path rejected, missing/duplicate/wrong runtime/surface/scope protected definitions rejected, candidate cannot self-authorize or weaken minima, missing trusted selected gate rejected; retain previous production routes.
- Valkey HA/ACL route requires existing TestDurableKeyValueRuntimeUsesPersistentValkeyAndWriteReadVerification, TestDurableValkeyManagementUIRuntimeAcceptanceInCI, TestValkeyHARuntimeFailoverAcceptanceInCI on both engines. Shared TLS/PKI/reconciliation requires existing RabbitMQ semantic/UI/HA and MongoDB semantic/UI provider suites on both engines. Registered OTLP consumer handoff requires TestManagedRegisteredOTLPNativeConsumerHandoff via existing integration/native coreless-lifecycle on each engine, in addition to Tempo reception/HA/component/PKI and observability.
- Exact ordinary protected self-landing through current Trusted Plan, Workflow Policy, Native Gate Plan, CI policy/executor/planner/receipt checks and green exact-head PR Selected Checks. No migration variable, bypass, helper or skipped required job. Review the exact product diff and normal protected merge.
- Diagnostic real Git source projection of existing PR #2291 and #2283 must resolve all applicable existing gates, including original exact registered paths, with no fallback or reduced coverage. Record exact base/head, selected runtime and native gates. Do not represent routing tests as actual runtime acceptance. Both existing cards retain all mandatory real Docker and Podman security/lifecycle tests on their own exact PRs after the prospective policy is canonical.

**Test binding** — Existing check pr-planner-tests:

- TrustedNativeFamilyTests.test_native_backend_and_otlp_family_prototype
- TrustedFamilyReplayTests.test_native_backend_and_otlp_production_projection
- NativeGatePlanTests.test_native_backend_otlp_family_requires_all_protected_routes

## Evidence and dependencies

- Actual structural baseline rejection: #2291 head 80e20cac41747fd4cd53b1e3874876fc6d9e5220, #2283 head 5baf0e0abae7f707bc4b8587124098e45abc657f, protected develop e39caa6b92fe95b01fb684ddf6a8a2f91c692a2a. Local prospective corrected validator/planner/native selector actual source-path replay: #2291 nine production paths resolve 20 runtime/integration gates and five native rows; #2283 five production paths resolve ten runtime/integration gates and four native rows. No product implementation/qualification inferred. Re-run on current canonical base and record exact pr, review, hosted gate results and merge.
- Mandatory prerequisite of existing 0430-008 and 0430-015 and release Prepare. Preserve the existing release gate and all product acceptance. Owner authorization covers this independent generalized defect; no release promotion or publish authorization.


### Accepted on 2026-12-29

- Independent technical review approved exact Core PR #2297 head `d7c1152359739f8c6369da68a5267b1b7d52570f` (aggregate unchanged from reviewed local semantics), integrated against develop `7bf2470556ba2b1974a6b36cd11aa1bdb3c9eea3`. Both implementation and independent review ran the full 466-test validator/planner/native suite successfully, including nested 112-test coverage run. The ordinary hosted [CI run 52438418826](https://github.com/mcpdev80/baseharbor/actions/runs/52438418826) finished successful, including Workflow Policy, Trusted Plan, Source format, Native Gate Plan, Focused Python, CI executor tests, PR planner tests, receipt execution tests, and exact [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/52438418826/job/162216274416), app 15368.
- The Owner expressly authorized the independent durable CI-policy correction. Normal pinned-head merge completed at 04:10:45 CET (03:10:45 UTC), canonical develop merge `2bc4be2fc5339f66202038ef2162afa5dd247004`. Both exact reviewed parents and tree `956351fee04ba68ef978be56a43719df4acb29b2` verified. No disabled check or migration bypass.
- Actual read-only production-source replay of #2291 and #2283 with the current catalog produced the expected 20+5 and 10+4 runtime/integration and native selections respectively, no fallback. This accepts the CI policy correction only. Existing 0430-008 and 0430-015 product security and native Docker/rootless Podman acceptance remain outstanding on their original PRs, and obsolete candidate-only mappings must be reconciled by their own existing owners on the now-accepted baseline.
