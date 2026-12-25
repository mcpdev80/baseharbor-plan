---
id: t-20261224-r29-podman-prometheus-fixture-storage
card_number: "0429-059"
card_short_title: "Prometheus Podman fixture"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: active
kanban_lane: active
kanban_summary: "Remove the demonstrated native rootless Podman Prometheus test harness's divergent storage environment so its raw metrics…"
kanban_title: "0429-059 · Prometheus Podman fixture"
priority: high
depends_on: [t-20261224-r29-shared-http-gateway-nonroot]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2241"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r29-podman-prometheus-fixture-storage · Prometheus Podman fixture #task #release/v0-4-29 #status/active #view/active #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2241](https://github.com/mcpdev80/baseharbor/pull/2241)  
    **Needs:** [t-20261224-r29-shared-http-gateway-nonroot](t-20261224-r29-shared-http-gateway-nonroot.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261224-r29-shared-http-gateway-nonroot](t-20261224-r29-shared-http-gateway-nonroot.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2241](https://github.com/mcpdev80/baseharbor/pull/2241)  
**Source:** 
<!-- /generated:links -->

## Goal

Remove the demonstrated native rootless Podman Prometheus test harness's divergent storage environment so its raw metrics endpoint fixture joins the actual provider-owned network, preserving application state isolation and all current two-application scrape/security assertions.

## Scope and ownership

- The sole permitted initial write path is [internal/metrics/prometheus_integration_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/metrics/prometheus_integration_test.go): existing raw endpoint launch at lines 132–143 and scoped endpoint cleanup at lines 41–49. At exact observed Core ac352038, TestManagedPrometheusScrapesTwoIsolatedApplications on rootless Podman 5.7.0 provisions Prometheus and passes security assertions, then raw exec inherits application-scoped XDG_CONFIG_HOME/XDG_DATA_HOME and observes another rootless store; the actual provider network is reported missing. Separate isolated container image storage was observed. This is a deterministic fixture environment mismatch, not proof of failed product metrics ingestion or provider network creation.
- Use the existing native runtime adapter/helper if exposed for the required raw operation, or an exact test-local command environment helper in this file matching the existing [production Podman storage environment contract](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/providers/runtime/podman/command_env.go#L8-L27) and [existing container-security test helper precedent](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/testsupport/containersecurity/security.go#L250-L263). Remove only app-scoped XDG_CONFIG_HOME/XDG_DATA_HOME from the Podman raw command environment, preserve XDG_RUNTIME_DIR, HOME/user session, original BASEHARBOR_STATE_DIR and app-scoped test state, Docker environment unchanged. Apply the same engine-native environment to endpoint launch and ownership-scoped cleanup; no global env mutation/unset, no engine storage relocation, global config or discovery fallback.
- No changes to product runtime/provider/Prometheus behavior, network ownership/creation, mTLS/authentication, workload images, workflow/CI files, other test fixtures, cleanup authority, or broad timeout. No privileged fallback, bypass of security assertions, arbitrary network creation, helper PR or separate replacement product scope.

## Acceptance and required checks

- Reproduce the original raw fixture mismatch or preserve the exact reproducible original-source native evidence. With nonempty isolated XDG_CONFIG_HOME and XDG_DATA_HOME, verify child Podman invocation resolves the same actual native host store/network as the existing provider while preserving XDG_RUNTIME_DIR and application state isolation. Test ordinary Docker environment unchanged, exact scoped cleanup uses same host storage, no mutation of global process/engine configuration. Add focused ordinary-Go test for the exact command environment contract in the existing file where helpful.
- Run the original real TestManagedPrometheusScrapesTwoIsolatedApplications at the exact corrected candidate on both actual supported rootless Podman and Docker engines with the nonempty XDG overrides and isolated BaseHarbor state. Verify both alpha/beta actual metrics endpoints start on their intended provider network, bind and real scrape/query sees each application's metric, two-app network/privacy isolation and required mTLS/anonymous denial/security assertions remain intact, cleanup removes only owned resources. Neither image pull success nor partial provision is a successful test. Preserve genuine failures before cleanup; no fake PASS/skip.
- **Test binding:** contract — preserve existing Go selected unit/source checks and the exact existing BASEHARBOR_METRICS_INTEGRATION=1 activation for TestManagedPrometheusScrapesTwoIsolatedApplications, [targeted-integration.yml:305–350](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/.github/workflows/targeted-integration.yml#L305-L350) and [608–609](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/.github/workflows/targeted-integration.yml#L608-L609). Derive actual affected trusted PR route on exact final changed file. Existing authorized exact native targeted route or exclusive disposable host must provide both engines' actual named RUN/PASS with XDG override; a normal aggregate/observability demo without the named test is not sufficient. Docker comparator not yet executed at intake; prove it now, do not claim earlier PASS. No separate helper PR, workflow changes, historical release rerouting, gate weakening or broad unrelated duplication.
- Retain exact source SHA → test activation → selected check/gate or existing authorised native lease → actual outcome, including engine identity and sanitized host-environment evidence. Both native tests and normal protected selected CI required before accepted. No skips, inferred success or unrelated test evidence.

## Evidence and dependencies

See [Prometheus native fixture storage observation](../evidence/v0.4.29-prometheus-fixture-storage-2026-12-24.md). This single test source is disjoint from 045 and 050–058, including Loki 057, Podman workload 052 and capability observation 053. No artificial dependency. Exact native fixture testing requires an existing exclusive disposable-host lease after the current queues and verified clean resource state; never overlap broader QA or remove foreign resources. 014 release coordination requires accepted result; no back-edge. One owning product PR, ordinary protected review and merge.


### Final acceptance dependency on shared gateway identity

Independent real Docker counterpart at exact ac352038 now failed at the actual `prometheus-access` root identity (`Config.User=""`) before scrape. This is separate product renderer 0429-066, not fixture scope expansion. Preserve current 059 implementation/PR and scoped Podman XDG correction; it may be completed/prepared independently while Active, but final named TestManagedPrometheusScrapesTwoIsolatedApplications RUN/PASS on BOTH actual engines requires accepted 066 merged into develop and normal current-base refresh of this same PR, exact candidate and exclusive native leases. 066 independently qualifies its shared gateway native security/representative scrape without relying on 059 fixture; no reverse edge or cycle. No forced merge, no waiver, no helper PR. See [native shared HTTP gateway identity observation](../evidence/v0.4.29-shared-http-gateway-identity-2026-12-24.md).
