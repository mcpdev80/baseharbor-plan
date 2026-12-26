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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Remove the demonstrated native rootless Podman Prometheus test harness's divergent storage environment so its raw metrics…"
kanban_title: "0429-059 · Prometheus Podman fixture"
priority: high
depends_on: [t-20261224-r29-shared-http-gateway-nonroot]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2241"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2241"]
merge_heads: ["mcpdev80/baseharbor#2241@abb71cdc413b7fa51f76d87e0da55a672883f947"]
---

- [x] t-20261224-r29-podman-prometheus-fixture-storage · Prometheus Podman fixture #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2241](https://github.com/mcpdev80/baseharbor/pull/2241)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2241)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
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

- The sole permitted fixture implementation path remains [internal/metrics/prometheus_integration_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/metrics/prometheus_integration_test.go): existing raw endpoint launch at lines 132–143 and scoped endpoint cleanup at lines 41–49. At exact observed Core ac352038, TestManagedPrometheusScrapesTwoIsolatedApplications on rootless Podman 5.7.0 provisions Prometheus and passes security assertions, then raw exec inherits application-scoped XDG_CONFIG_HOME/XDG_DATA_HOME and observes another rootless store; the actual provider network is reported missing. Separate isolated container image storage was observed. This is a deterministic fixture environment mismatch, not proof of failed product metrics ingestion or provider network creation.
- Use the existing native runtime adapter/helper if exposed for the required raw operation, or an exact test-local command environment helper in this file matching the existing [production Podman storage environment contract](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/providers/runtime/podman/command_env.go#L8-L27) and [existing container-security test helper precedent](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/testsupport/containersecurity/security.go#L250-L263). Remove only app-scoped XDG_CONFIG_HOME/XDG_DATA_HOME from the Podman raw command environment, preserve XDG_RUNTIME_DIR, HOME/user session, original BASEHARBOR_STATE_DIR and app-scoped test state, Docker environment unchanged. Apply the same engine-native environment to endpoint launch and ownership-scoped cleanup; no global env mutation/unset, no engine storage relocation, global config or discovery fallback.
- Narrow same-PR gate-routing ownership correction: the only additional permitted path is `scripts/pr-gate-coverage.json`. Add exactly one entry for the changed, previously uncataloged native integration test `internal/metrics/prometheus_integration_test.go`, ID `source.internal.metrics.prometheus.integration.test.go` (consistent with neighboring dotted IDs), `runtime_specific: true`, exclusively the existing trusted surfaces `source.gate.atomic.docker.observability` and `source.gate.atomic.podman.observability`, `required_test_names` exactly `TestManagedPrometheusScrapesTwoIsolatedApplications` and `TestMetricsFixtureCommandMatchesPodmanStorageContract`. Preserve all existing component, surface, gate, native-check, requirement and other catalog entries, formatting and final newline. The protected base validates additive exact changed test-source coverage without new production minima or approval variables; this is ordinary routing of the existing test, not a workflow, protected-policy, native-minima or gate weakening change. No other routing or CI changes.
- No changes to product runtime/provider/Prometheus behavior, network ownership/creation, mTLS/authentication, workload images, workflow/CI files (except the single explicit additive source routing entry above), other test fixtures, cleanup authority, or broad timeout. No privileged fallback, bypass of security assertions, arbitrary network creation, helper PR or separate replacement product scope.

## Acceptance and required checks

- Reproduce the original raw fixture mismatch or preserve the exact reproducible original-source native evidence. With nonempty isolated XDG_CONFIG_HOME and XDG_DATA_HOME, verify child Podman invocation resolves the same actual native host store/network as the existing provider while preserving XDG_RUNTIME_DIR and application state isolation. Test ordinary Docker environment unchanged, exact scoped cleanup uses same host storage, no mutation of global process/engine configuration. Add focused ordinary-Go test for the exact command environment contract in the existing file where helpful.
- Run the original real TestManagedPrometheusScrapesTwoIsolatedApplications at the exact corrected candidate on both actual supported rootless Podman and Docker engines with the nonempty XDG overrides and isolated BaseHarbor state. Verify both alpha/beta actual metrics endpoints start on their intended provider network, bind and real scrape/query sees each application's metric, two-app network/privacy isolation and required mTLS/anonymous denial/security assertions remain intact, cleanup removes only owned resources. Neither image pull success nor partial provision is a successful test. Preserve genuine failures before cleanup; no fake PASS/skip.
- **Test binding:** contract — preserve existing Go selected unit/source checks and the exact existing BASEHARBOR_METRICS_INTEGRATION=1 activation for TestManagedPrometheusScrapesTwoIsolatedApplications, [targeted-integration.yml:305–350](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/.github/workflows/targeted-integration.yml#L305-L350) and [608–609](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/.github/workflows/targeted-integration.yml#L608-L609). Derive actual affected trusted PR route on the exact final two-file candidate: the single additive source catalog entry must select both existing atomic observability gates while all ordinary Go/unit/source checks and existing protected required checks remain. Confirm exact selected gate inputs and candidate-added validation in the normal same-PR CI. Existing authorized exact native targeted route or exclusive disposable host must provide both engines' actual named RUN/PASS with XDG override; a normal aggregate/observability demo without the named test is not sufficient. Docker comparator not yet executed at intake; prove it now, do not claim earlier PASS. No separate helper PR, workflow or trusted planner/minima changes, historical release rerouting, gate weakening or broad unrelated duplication.
- Retain exact source SHA → test activation → selected check/gate or existing authorised native lease → actual outcome, including engine identity and sanitized host-environment evidence. Both native tests and normal protected selected CI required before accepted. No skips, inferred success or unrelated test evidence.

## Evidence and dependencies

See [Prometheus native fixture storage observation](../evidence/v0.4.29-prometheus-fixture-storage-2026-12-24.md). The fixture test source is disjoint from 045 and 050–058, including Loki 057, Podman workload 052 and capability observation 053. The one additive catalog row must preserve the current protected develop catalog and any intervening unrelated source additions. No artificial dependency. Exact native fixture testing requires an existing exclusive disposable-host lease after the current queues and verified clean resource state; never overlap broader QA or remove foreign resources. 014 release coordination requires accepted result; no back-edge. One owning product PR, ordinary protected review and merge.


### Final acceptance dependency on shared gateway identity

Independent real Docker counterpart at exact ac352038 now failed at the actual `prometheus-access` root identity (`Config.User=""`) before scrape. This is separate product renderer 0429-066, not fixture scope expansion. Preserve current 059 implementation/PR and scoped Podman XDG correction; it may be completed/prepared independently while Active, but final named TestManagedPrometheusScrapesTwoIsolatedApplications RUN/PASS on BOTH actual engines requires accepted 066 merged into develop and normal current-base refresh of this same PR, exact candidate and exclusive native leases. 066 independently qualifies its shared gateway native security/representative scrape without relying on 059 fixture; no reverse edge or cycle. No forced merge, no waiver, no helper PR. See [native shared HTTP gateway identity observation](../evidence/v0.4.29-shared-http-gateway-identity-2026-12-24.md).

### Exact same-PR routing correction (2026-12-26 CET)

Independent review of [#2241](https://github.com/mcpdev80/baseharbor/pull/2241) at `ba5d20bc1b603a3d855581ee3b3e0f4cd3c5bb68` accepted the Podman/Docker fixture environment correction's scope but requested changes for the then-unauthorized gate catalog row (inconsistent ID and missing final newline) and missing dual-engine named native witness. The normal protected [CI run 51869869908](https://github.com/mcpdev80/baseharbor/actions/runs/51869869908) had actual successful Trusted Plan, Affected Go packages, Candidate-added checks, pr-planner-tests and selected Docker and Podman atomic observability gates, not the required named native Prometheus evidence. After removing that row, exact candidate `5655c5b63155e0381597b43080852d8de63eaea7` on protected develop `53c07b6329a03bff05feaa3ed1c3adeeeb8e6fec` failed [Trusted Plan 160386968623](https://github.com/mcpdev80/baseharbor/actions/runs/51876938338/job/160386968623) and [PR Selected Checks 160387859492](https://github.com/mcpdev80/baseharbor/actions/runs/51876938338/job/160387859492): uncataloged source change, no declared runtime gate owner for the exact integration test. The trusted coverage validator treats native-suffixed tests as requiring explicit routing, but excludes all `_test.go` paths from the production-source minima rule and accepts exact additive candidate ownership only while retaining the protected catalog and trusted checks. Independent read-only replay on that exact trusted base rejected the unowned test without the row and validated the proposed single dotted-ID row with no errors, selecting exactly `atomic/docker/observability` and `atomic/podman/observability` (517 → 518 components; all other catalog content unchanged). The read-only trusted planner replay on the exact current integration-test diff plus the proposed in-memory source ownership row reports resolved coverage, `package_validation_required=true`, `broad_required=false` and those two selected runtime gates; the future real two-file PR must run its normal catalog-change validation as well. This amendment authorizes only the required catalog row within the EXISTING #2241; the actual final candidate must still pass normal protected CI and both actual named native engine tests with the original nonempty XDG overrides, network/security and clean ownership-scoped teardown. No acceptance or additional PR is inferred from this routing evidence.

### Native Podman named witness (2026-12-26 CET)

- Existing [PR #2241](https://github.com/mcpdev80/baseharbor/pull/2241), exact tested candidate [abb71cdc413b7fa51f76d87e0da55a672883f947](https://github.com/mcpdev80/baseharbor/commit/abb71cdc413b7fa51f76d87e0da55a672883f947), then-current develop `53c07b6329a03bff05feaa3ed1c3adeeeb8e6fec`, source tree `de9e6a90dcb9aa39901e46b127dd29495ef458a6`, Go 1.27.5. Real isolated rootless Podman 5.7.0 under exclusive clean native lease, `BASEHARBOR_METRICS_INTEGRATION=1 BASEHARBOR_TEST_RUNTIME=podman`, nonempty isolated XDG_CONFIG_HOME/XDG_DATA_HOME/XDG_CACHE_HOME, native XDG_RUNTIME_DIR retained and no Docker/Compose fallback, umask 022. Direct exact-source named Go test in `./internal/metrics`, existing 8-minute targeted integration budget.
- Actual `TestManagedPrometheusScrapesTwoIsolatedApplications` **RUN / PASS** (102.54s, exit 0). Gate 02:53:33–02:55:53 CET, verified isolated cleanup at 02:55:54 CET. Raw log reports preflight and Prometheus provision for both metrics-alpha and metrics-beta, then `verified two isolated application targets through one shared Prometheus provider`. The existing test's real target, scrape, network-isolation and security checks executed without skip. Both rootful/rootless container and volume inventories empty, only default network, lease released and runner inactive.
- Matching actual rootless Docker 29.10.1 named witness, same exact candidate/tree/base, Go 1.27.5, canonical XDG overrides nonempty with selected native runtime, umask 022: `TestManagedPrometheusScrapesTwoIsolatedApplications` **RUN / PASS** (75.60s, exit 0), gate 03:04:10–03:06:04 CET, verified cleanup 03:06:04 CET. Raw log verifies metrics-beta real scrape, actual isolated application gauge equals 1 through verified mTLS and receiver rejects missing client identity, and confirms both isolated application targets through one shared Prometheus provider. Rootful/rootless container and volume inventory empty, only default networks, exclusive lease released.
- Both mandatory named native engines now passed on this exact candidate. Not a hosted CI or acceptance decision: normal protected current-candidate CI/review and any head/base reconciliation remain mandatory. Historical failure and catalog routing evidence above remain intact.
