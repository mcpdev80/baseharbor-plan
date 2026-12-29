---
id: t-20261229-r30-trusted-valkey-native-test-family
card_number: "0430-027"
card_short_title: "Trusted Valkey test family"
type: bug
areas: [testing, security, runtime]
release: v0.4.30
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_title: "0430-027 · Trusted Valkey test family"
priority: critical
depends_on: [t-20261229-r30-trusted-native-backend-telemetry-families]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2298"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2298", "https://github.com/mcpdev80/baseharbor/actions/runs/52443091475/job/162231628364", "https://github.com/mcpdev80/baseharbor/commit/163130f1a5af07c1c37dd7a109957e58024bd2e3"]
merge_heads: ["mcpdev80/baseharbor#2298@613182b602286898a55be11640d6388bff073a47"]
---

- [x] t-20261229-r30-trusted-valkey-native-test-family · Trusted Valkey test family #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2298](https://github.com/mcpdev80/baseharbor/pull/2298)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2298), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/52443091475/job/162231628364), [proof 3](https://github.com/mcpdev80/baseharbor/commit/163130f1a5af07c1c37dd7a109957e58024bd2e3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261229-r30-trusted-native-backend-telemetry-families](t-20261229-r30-trusted-native-backend-telemetry-families.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261224-r30-valkey-app-native-tls](t-20261224-r30-valkey-app-native-tls.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2298](https://github.com/mcpdev80/baseharbor/pull/2298)  
**Source:** 
<!-- /generated:links -->

## Goal

Correct the remaining independent protected application test classification defect discovered only after the accepted production family policy (#2297/0430-026). The existing ordinary additive test catalog can map the native Valkey E2E, but the trusted application lifecycle test catch-all does not recognize this exact native acceptance test family. Reusable protected rule, not a per-PR exemption or product workaround. The Owner approved the general CI correction. Existing 0430-008 remains in its original PR, with all original tests and acceptance unchanged.

## Scope

- Exact write paths: scripts/pr-gate-plan.py and scripts/test_pr_gate_plan.py. Retire only the existing application lifecycle unresolved reason for the exact Valkey family: internal/application/remote_runtime_projection_test.go, runtime_postgres_test.go, valkey_credential_rotation_helpers_test.go, valkey_ha_gateway_regression_test.go, valkey_native_tls_boundary_test.go, valkey_native_tls_runtime_test.go, valkey_native_tls_test.go. Require all four actual production companions (backend_tls.go, runtime_postgres.go, valkey_credential_rotation_helpers.go, valkey_ha.go) added/modified, regular Git blobs and actual protected inherited families where applicable; retain existing registered source ownership. Require both protected atomic data-capabilities/durable-key-value gates and both native data-capabilities checks via exact validated runtime-specific E2E row, exact required Go test name and both existing surfaces. Do not clear any unrelated reason.
- Require unchanged protected CI workflow and exact base/integration executor byte proof: previously present invocation unchanged, or exact unique insertion of BASEHARBOR_CI_RUNTIME_INTEGRATION=1 plus run_exact_test TestAppLocalValkeyNativeTLSEndToEnd 15m ./internal/application in the common both-engine data-capabilities block, retaining every original line and exact Go JSON PASS verifier. Require actual regular integration E2E source with unique declared named Go test. Mere candidate row metadata cannot authorize or skip a test. Actual hosted RUN/PASS remains required for product acceptance.
- No workflow, catalog, rule, variable, protected bypass, migration approval, product source or 008/015 branch changes. No candidate authority or arbitrary package/test whitelist. No second CI for existing product task. One normal product PR against develop; coordinate implementation outside dispatcher to avoid duplicate worker launch.

## Acceptance and required checks

- Focused protected planner and native selector tests: positive exact family; unknown test, missing/renamed/foreign companion, untrusted or missing family, symlink/missing blob, missing required route, invalid/duplicate E2E binding or name, altered or missing executor, missing function, changed workflow and duplicated anchor fail closed. Direct test execution must discover the exact new tests; existing full validator/planner/native suites pass.
- Reproduce full actual locally integrated diagnostic candidate of unchanged original #2291 against accepted develop, with only canonical catalog conflict reconciliation and obsolete product-owned minima removed, retaining exact validated E2E binding. Select all existing 20 runtime/integration and 7 native rows (including both coreless/data-capabilities, both runtime-smoke and original Docker Perses) without fallback. Unrelated #2283 remains resolved with ordinary metadata reconciliation (24 runtime/integration and 4 native); no dependency on this correction for 015. Exact diagnostic source objects and counts are not actual runtime acceptance.
- Normal protected policy CI on this PR: green exact-head Trusted Plan, Workflow Policy, Native Gate Plan, required PR Selected Checks and all selected existing tests; independent exact review and normal protected merge. No bypass or skipped mandatory check. Existing #2291 must then reconcile its own PR on the accepted policy, prove exact both-engine TestAppLocalValkeyNativeTLSEndToEnd RUN/PASS and all original required acceptance. The CI policy card does not qualify product runtime or release.

**Test binding** — Existing check pr-planner-tests:

- TrustedValkeyTLSAcceptanceTestFamilyTests.test_exact_native_valkey_test_family_and_fail_closed
- TrustedValkeyTLSAcceptanceTestFamilyTests.test_regular_candidate_blob_excludes_symlink_and_missing
- TrustedValkeyTLSAcceptanceTestFamilyTests.test_exact_native_executor_delta_preserves_entire_base
- TrustedValkeyTLSAcceptanceTestFamilyTests.test_exact_execution_proof_rejects_workflow_change_and_missing_test

## Evidence and dependencies

- Actual authenticated 008 policy hold after accepted #2297, original #2291 head 80e20cac41747fd4cd53b1e3874876fc6d9e5220, protected develop 2bc4be2fc5339f66202038ef2162afa5dd247004. Full integrated diagnostic candidate ccf075839d9f9aee86e9a27e474c15779a96e902, tree fe791f45e3191b4fd26128792f120e06ea02de66, reproduces seven application lifecycle/provider unresolved test reasons despite inherited production family. Current protected planner retires reasons for admitted production paths but not ordinary test mappings.
- Revised local prospective planner exact execution proof resolves full 008 diagnostic 20+7; ordinary 015 diagnostic full candidate 40b09e8b432ec617043bd72aea4c399034863b78 unchanged 24+4, no fallback. 470 full local regression tests and 4 direct focused tests passed. Re-run fresh canonical base and record exact hosted check/review/merge.
- Mandatory prerequisite of existing 0430-008 and release Prepare. 0430-015 remains with its existing accepted 0430-026 prerequisite only. No release promotion or publish authorization.


### Accepted on 2026-12-29

- Independent technical review approved exact Core PR #2298 head `613182b602286898a55be11640d6388bff073a47` (tree identical to reviewed prototype) against protected develop `2bc4be2fc5339f66202038ef2162afa5dd247004`. Both implementation and independent review passed 470 full local regression tests plus four directly executable focused tests. Ordinary hosted [CI run 52443091475](https://github.com/mcpdev80/baseharbor/actions/runs/52443091475) completed successfully, including Workflow Policy, Trusted Plan, Source format, Native Gate Plan, Focused Python, CI executor tests, PR planner tests, receipt execution tests and exact [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/52443091475/job/162231628364), required app 15368.
- The Owner authorized the generalized independent CI correction. Normal pinned-head protected merge completed 04:46:20 CET (03:46:20 UTC), canonical develop merge `163130f1a5af07c1c37dd7a109957e58024bd2e3`. Both exact reviewed parents and tree `55ec58f784bed306477fee51c2319ed18af73cd0` verified. No disabled check, exception, migration variable or bypass.
- Actual full integrated local diagnostic candidate #2291 resolved all 20 runtime/integration and 7 native rows with exact additive execution proof; untouched diagnostic #2283 resolves ordinary 24+4. Existing 0430-008 must now reconcile its original PR against the accepted baseline, preserve its original assertions and produce actual named both-engine runtime RUN/PASS. Existing 015 continues its original work. No product runtime or release acceptance inferred.
