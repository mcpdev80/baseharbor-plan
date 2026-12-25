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
kanban_status: active
kanban_lane: active
kanban_summary: "Correct the demonstrated shared managed-provider HTTP gateway root identity defect once, in the existing renderer, with a…"
kanban_title: "0429-066 · Shared HTTP gateway nonroot"
priority: high
depends_on: [t-20261225-r29-trusted-atomic-native-family]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2247"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r29-shared-http-gateway-nonroot · Shared HTTP gateway nonroot #task #release/v0-4-29 #status/active #view/active #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2247](https://github.com/mcpdev80/baseharbor/pull/2247)  
    **Needs:** [t-20261225-r29-trusted-atomic-native-family](t-20261225-r29-trusted-atomic-native-family.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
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

## Acceptance and required checks

- Extend existing `TestGatewayComposeRunsCaddyWithLeastPrivilege` with concrete nonroot user/GID and exact existing cap/drop/read-only/NNP, port cases and TMPFS assertions, preserve `TestHTTPGatewayKeepsPrivateStateSeparateFromReadableRuntimeConfig`, TLS material/projection/refresh/auth tests and ordinary Go/source checks. Negative regression for empty/root configured user and unintended extra capabilities or broader material permissions.
- Actual independent shared gateway native witness on exact corrected candidate on BOTH Docker and rootless Podman (existing isolated test runtime/ownership/accounting; existing engine-selection `BASEHARBOR_TEST_RUNTIME`, explicit direct native activation `BASEHARBOR_SERVICEACCESS_GATEWAY_ACCEPTANCE=1` for the focused new witness if needed). Verify actual `Config.User` nonempty and explicit nonzero resolved UID/GID, actual Caddy process real/effective UID/GID nonroot, read-only root filesystem, Drop ALL and exact effective capabilities (none on normal port, only justified NET_BIND_SERVICE on privileged port), no-new-privileges, intended material access without broader permission. Rootless Podman's existing generic Config.User exemption is not proof; direct real process and configured identity check required on both. Exercise actual gateway upstream metric scrape/TLS with valid auth and denied missing/invalid identity, token/basic and mTLS representative modes as applicable plus atomic certificate/config reload and no direct upstream host exposure; exact owned fixture cleanup only. No listener simulation or green aggregate as substitute. Real named RUN/PASS, exact engine + candidate + activation/lease evidence.
- Existing real representative `TestManagedLokiIngestsRealComposeWorkloadLogs` on both engines (`BASEHARBOR_LOGS_INTEGRATION=1`), actual Docker `TestManagedPrometheusScrapesTwoIsolatedApplications` (`BASEHARBOR_METRICS_INTEGRATION=1`), and affected actual gateway tests selected by trusted source impact (e.g. registered OTLP/Tempo where changed shared path calls). Verify existing [targeted-integration.yml:331–345](https://github.com/mcpdev80/baseharbor/blob/585dc375fa2bc9eaecadcca4080751abee79987c/.github/workflows/targeted-integration.yml#L331-L345) and exact real candidate native route/normal protected CI; if named direct witness is not selected, use authorized exclusive native disposable host after existing queues rather than add workflow or helper PR. Preserve real negative delegated/undelegated requirements from 057, no global host configuration changes. Record actual complete positive named results, no skip or hypothetical PASS. Full original Podman two-app Prometheus test is separately gated in 059 after this product fix; independent direct/representative actual Podman gateway scrape+security is mandatory here, no cycle or reliance on 059 fixture change.

## Evidence and dependencies

See [native shared HTTP gateway identity observation](../evidence/v0.4.29-shared-http-gateway-identity-2026-12-24.md). This product source is distinct from 059's `internal/metrics/prometheus_integration_test.go` raw command storage fixture; no overlapping open initial source path. 0430-019 future shared request-bounds work remains planned outside 0.4.29 and is not activated or included. 066 implementation remains separately owned; its final acceptance depends on accepted 069 due the verified protected native-family routing limitation in PR #2247 (same existing PR, no helper or candidate-authorized minimum), after ordinary current-base refresh and exact selected native tests. 059's final full original both-engine Prometheus acceptance follows this accepted product fix (not a barrier to continuing the 059 fixture preparation); no reverse dependency from 066. Actual native leases exclusive after existing queues/clean ownership, no duplicate product PR. Both cards must be accepted before 014/011 and final 013 qualification.
