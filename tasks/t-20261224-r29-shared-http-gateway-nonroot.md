---
id: t-20261224-r29-shared-http-gateway-nonroot
card_number: "0429-066"
card_short_title: "Shared HTTP gateway nonroot"
type: bug
areas: [runtime, security, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Correct the demonstrated shared managed-provider HTTP gateway root identity defect once, in the existing renderer, with a…"
kanban_title: "0429-066 · Shared HTTP gateway nonroot"
priority: high
depends_on: [t-20261225-r29-trusted-atomic-native-family]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2247"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2247"]
merge_heads: ["mcpdev80/baseharbor#2247@9abcc3250fed75c2e0cb8bb6f230f01df88c44cb"]
---

- [x] t-20261224-r29-shared-http-gateway-nonroot · Shared HTTP gateway nonroot #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2247](https://github.com/mcpdev80/baseharbor/pull/2247)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2247)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261225-r29-trusted-atomic-native-family](t-20261225-r29-trusted-atomic-native-family.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-podman-prometheus-fixture-storage](t-20261224-r29-podman-prometheus-fixture-storage.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2247](https://github.com/mcpdev80/baseharbor/pull/2247)  
**Source:** 
<!-- /generated:links -->

## Goal

Correct the demonstrated shared managed-provider HTTP gateway root identity defect once, in the existing renderer, with a supported non-root execution identity and unchanged least-privilege, mTLS/authentication, material isolation and reload semantics across Docker and rootless Podman.

## Scope and ownership

- Initial write ownership: [internal/serviceaccess/http_gateway.go](https://github.com/mcpdev80/baseharbor/blob/585dc375fa2bc9eaecadcca4080751abee79987c/internal/serviceaccess/http_gateway.go), existing independent focused `internal/serviceaccess/http_gateway_test.go`, optional new narrowly scoped `internal/serviceaccess/http_gateway_native_test.go` only if a real native witness cannot fit the existing file. Exact Core ac352038, real Docker native TestManagedPrometheusScrapesTwoIsolatedApplications RUN/FAIL in 14.44s at prometheus_integration_test.go:106: actual `prometheus-access` runs as root (`Config.User=""`) after real provider provision. Shared HTTPGatewayComposeService at lines 378–419 omits `user:`; exact Caddy 2.11.4-alpine image digest sha256:6aeddd44c3078b0f9a35206472a11420648a79c184603ef95957d0a20044cb2b has absent Config.User; shell entrypoint copies and execs Caddy with no privilege drop. The current develop 585dc375 reproduces renderer absence. This is a genuine shared renderer defect, not 059's Podman fixture environment mismatch.
- Select explicit demonstrably supported non-zero UID/GID (fixed numeric or proven named image identity), verify both actual native engines and exact image; preserve existing sticky tmpfs, no-new-privileges, read-only rootfs and drop ALL; unprivileged ports add no capabilities, privileged port <1024 retains only the existing narrowly required NET_BIND_SERVICE if actually needed and compatible with nonroot execution. Do not blanket add capabilities, use privileged mode, switch to root, alter global host/engine/userns/sysctl or weaken security verifier. No image upgrade, broad renderer redirection or unrelated producer/auth refactor.
- Preserve source secrets owner-only and current intentionally projected container-runtime material access, TLS/auth token/basic/mTLS/upstream access, exact host exposure/network isolation, and atomic config/certificate replacement visible to Caddy reload. Derived projected key/cert/token files are already intentionally readable inside existing narrowly mounted runtime projection; protected source remains owner-only (0600). No chmod/chown broadening, leak to host/other service, relaxed certificate validation, anonymous access or fallback. Prove nonroot can read intended material, write only required existing tmpfs and actually start/use/reload the service. Fix once in shared renderer used by Prometheus, Loki, Tempo, Keycloak, SeaweedFS, Perses/provider UI/OTLP; adjacent producer code outside write scope unless Architect proves necessary and explicitly scopes it. No workflow/CI helper PR, one owning product PR.

### Bounded adjacent producer scope revision (existing PR #2247)

The actual Docker `TestManagedPrometheusScrapesTwoIsolatedApplications` at reviewed #2247 head `ce124e69f38ec2a11c2f4453468567afe376a8f0` passed the gateway security and both actual mTLS application scrapes, but failed at the final existing target-count assertion (line 201: three files instead of two). This is a genuine existing producer defect on protected develop `999258fd33b9bb782fa77d4a3f68077b49d852b9`, not a missing gateway identity witness or a permissible assertion relaxation. The exact native Reviewer returned BLOCKED (`msg_77aa0d9099fb`); the subsequent exact Architect decision (`msg_c3a4513d81cc`) confirmed the two writers and returned a protected-base wait pending a scope revision or a separate fix. This revision explicitly scopes the necessary adjacent fix to the same existing card and [PR #2247](https://github.com/mcpdev80/baseharbor/pull/2247), not a new product card, helper PR or reverse dependency.

- `internal/metrics/realization.go` RegisterTarget (line 167) and its filename helper write the legacy unprefixed target, while `internal/metrics/prometheus_files.go` appTargetFileName (lines 59–69) and syncProviderTargets project the same registered source into the prefixed application room. Own only the minimal consistent application target identity across these writers, `internal/metrics/prometheus_render.go` application target name/prefix and file-SD selector, and `internal/metrics/prometheus.go` exact owned target prune/desired-set reconciliation. `internal/metrics/prometheus_application_files.go` may be touched only if necessary to align its existing application writer. Use one canonical disjoint application target filename contract; registration, registry projection, desired set, reapply/prune/retirement and reader selector must agree. Keep provider/provider-secure and runtime-target discovery semantics, namespaces, existing ownership, and source class/labels, security/authentication and real scrape unchanged.
- For existing legacy data, reconcile only a proven owned legacy file of the same exact valid application/environment/source identity and expected target-file payload/labels, atomically project the canonical replacement, and remove only that proven legacy duplicate without erasing another application's/provider's file. Reject ambiguous, malformed, symlink/foreign or conflicting identities safely; no wildcard deletion or unrelated registry refactor. Do not mask a duplicate by changing only the glob or count assertion.
- Focused regression write scope: existing `internal/metrics/prometheus_test.go`, `internal/metrics/provider_observability_test.go`, `internal/metrics/regvisibility_regression_test.go`, or one narrowly named `internal/metrics/prometheus_target_identity_test.go` if needed. No edits to `internal/metrics/prometheus_integration_test.go`, which remains solely owned by 0429-059 for its native Podman storage fixture. No additional producer, workflow, CI policy relaxation, host configuration, feature or broad test matrix.

## Acceptance and required checks

- Extend existing `TestGatewayComposeRunsCaddyWithLeastPrivilege` with concrete nonroot user/GID and exact existing cap/drop/read-only/NNP, port cases and TMPFS assertions, preserve `TestHTTPGatewayKeepsPrivateStateSeparateFromReadableRuntimeConfig`, TLS material/projection/refresh/auth tests and ordinary Go/source checks. Negative regression for empty/root configured user and unintended extra capabilities or broader material permissions.
- Actual independent shared gateway native witness on exact corrected candidate on BOTH Docker and rootless Podman (existing isolated test runtime/ownership/accounting; existing engine-selection `BASEHARBOR_TEST_RUNTIME`, explicit direct native activation `BASEHARBOR_SERVICEACCESS_GATEWAY_ACCEPTANCE=1` for the focused new witness if needed). Verify actual `Config.User` nonempty and explicit nonzero resolved UID/GID, actual Caddy process real/effective UID/GID nonroot, read-only root filesystem, Drop ALL and exact effective capabilities (none on normal port, only justified NET_BIND_SERVICE on privileged port), no-new-privileges, intended material access without broader permission. Rootless Podman's existing generic Config.User exemption is not proof; direct real process and configured identity check required on both. Exercise actual gateway upstream metric scrape/TLS with valid auth and denied missing/invalid identity, token/basic and mTLS representative modes as applicable plus atomic certificate/config reload and no direct upstream host exposure; exact owned fixture cleanup only. No listener simulation or green aggregate as substitute. Real named RUN/PASS, exact engine + candidate + activation/lease evidence.
- Existing real representative `TestManagedLokiIngestsRealComposeWorkloadLogs` on both engines (`BASEHARBOR_LOGS_INTEGRATION=1`), actual Docker `TestManagedPrometheusScrapesTwoIsolatedApplications` (`BASEHARBOR_METRICS_INTEGRATION=1`), and affected actual gateway tests selected by trusted source impact (e.g. registered OTLP/Tempo where changed shared path calls). Verify existing [targeted-integration.yml:331–345](https://github.com/mcpdev80/baseharbor/blob/585dc375fa2bc9eaecadcca4080751abee79987c/.github/workflows/targeted-integration.yml#L331-L345) and exact real candidate native route/normal protected CI; if named direct witness is not selected, use authorized exclusive native disposable host after existing queues rather than add workflow or helper PR. Preserve real negative delegated/undelegated requirements from 057, no global host configuration changes. Record actual complete positive named results, no skip or hypothetical PASS. Full original Podman two-app Prometheus test is separately gated in 059 after this product fix; independent direct/representative actual Podman gateway scrape+security is mandatory here, no cycle or reliance on 059 fixture change.

- For this producer correction, prove both writer orders and repeated registration/projection converge on one canonical target per exact application/environment/source, exact desired/prune and retirement remove only the owned target, legacy duplicate migration is safe and idempotent, and unrelated provider/provider-secure/runtime target files and sibling application/environment are preserved. Cover ambiguous/unowned legacy files, reserved-looking valid application names (including provider, provider-secure, application), exact disjoint application/provider file-SD jobs and real target labels/address/path/scheme without weakening auth or mTLS. Keep the existing final two-target count and per-application file assertions unchanged; mandatory actual Docker named test must finish RUN/PASS, not only its earlier passing scrapes. The same normal exact candidate must retain the direct native gateway and Loki RUN/PASS on both engines and existing affected trusted checks. 059 subsequently proves the original complete both-engine named Prometheus test on accepted 066, with its own XDG fixture correction.
- **Test binding:** contract — preserve existing exact selected impact, package-discovered focused Go regressions and package-equivalent required contract checks, with the original named activated Docker Prometheus test and named gateway/Loki real native gates described above. Prove trusted existing routes and exact candidate evidence, no helper PR or automatic gate/catalog authorization by the candidate.

## Evidence and dependencies

See [native shared HTTP gateway identity observation](../evidence/v0.4.29-shared-http-gateway-identity-2026-12-24.md). This product source is distinct from 059's `internal/metrics/prometheus_integration_test.go` raw command storage fixture; no overlapping open initial source path. 0430-019 future shared request-bounds work remains planned outside 0.4.29 and is not activated or included. 066 implementation remains separately owned; its final acceptance depends on accepted 069 due the verified protected native-family routing limitation in PR #2247 (same existing PR, no helper or candidate-authorized minimum), after ordinary current-base refresh and exact selected native tests. 059's final full original both-engine Prometheus acceptance follows this accepted product fix (not a barrier to continuing the 059 fixture preparation); no reverse dependency from 066. Actual native leases exclusive after existing queues/clean ownership, no duplicate product PR. Both cards must be accepted before 014/011 and final 013 qualification.

### Current exact native gateway and target identity witnesses (2026-12-25)

- Exact product PR [#2247](https://github.com/mcpdev80/baseharbor/pull/2247), candidate `5b1029c2e791ad2e2c94b44052b38ca025a228e3`, current base `e8083c4b278d76347de164168dc211d9bafc2693`: actual activated real Docker `TestManagedPrometheusScrapesTwoIsolatedApplications` RUN / PASS (39.76s) on this candidate. Both authenticated application scrapes succeeded, and the final independently observed target set contained exactly the canonical application--metrics-alpha--test--application.json and application--metrics-beta--test--application.json files (two, not three).
- Actual activated `TestServiceAccessHTTPGatewayAcceptance` RUN / PASS on real Docker (10.10s) and rootless Podman (6.46s), each with 11/11 named subtests including actual nonroot 65534:65534 identity, read-only filesystem, capabilities, no-new-privileges, loopback isolation, denied missing mTLS identity and atomic reload. Actual `TestManagedLokiIngestsRealComposeWorkloadLogs` RUN / PASS on Docker (81.83s) and rootless Podman (44.91s), with verified mTLS workload ingestion and missing identity denied. Existing focused least-privilege checks passed at the exact candidate; all five named native runs were genuine RUN/PASS, no skip or failure.
- Exact hosted selected [run 51848773941](https://github.com/mcpdev80/baseharbor/actions/runs/51848773941) succeeded, including required selected check [160304347380](https://github.com/mcpdev80/baseharbor/actions/runs/51848773941/job/160304347380) and selected Docker/Podman observability and Loki native jobs. These are candidate-specific witnesses, not an acceptance decision. Existing scope, focused identity/migration regressions, normal protected CI and fresh independent review remain mandatory; the original full both-engine Prometheus fixture test remains 0429-059 after accepted 066, unchanged.
