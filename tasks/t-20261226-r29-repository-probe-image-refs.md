---
id: t-20261226-r29-repository-probe-image-refs
card_number: "0429-072"
card_short_title: "Repository probe image refs"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Correct the proven noninteractive Podman image preparation failure in the already-required repository backend readiness fixture.…
kanban_title: "0429-072 · Repository probe image refs"
priority: critical
depends_on: [t-20261224-r29-native-candidate-image-receipt, t-20261224-r29-podman-backend-workload-start]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2255"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2255"]
merge_heads: ["mcpdev80/baseharbor#2255@e567cea1cbff35f3b5895375e4a46d1218452f0f"]
---

- [x] t-20261226-r29-repository-probe-image-refs · Repository probe image refs #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2255](https://github.com/mcpdev80/baseharbor/pull/2255)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2255)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261224-r29-native-candidate-image-receipt](t-20261224-r29-native-candidate-image-receipt.md), [t-20261224-r29-podman-backend-workload-start](t-20261224-r29-podman-backend-workload-start.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2255](https://github.com/mcpdev80/baseharbor/pull/2255)  
**Source:** 
<!-- /generated:links -->

## Goal

Correct the proven noninteractive Podman image preparation failure in the already-required repository backend readiness fixture. Preserve the actual authenticated SQL and TLS Valkey probe, application owner, native runtime and cleanup contract. The diagnostic improvements merged by 0429-052 now expose this precise separate fixture root; the earlier merged change remains historical and is not reverted.

## Scope and ownership

- Exact initial write set: `cmd/baha/app_workload_integration_test.go` (`repositoryBackendProbeCompose`) and `cmd/baha/repository_runtime_fixture_test.go` (existing `TestRepositoryBackendProbeFixtureChecksAuthenticatedReadiness`, registered in `TestGuidedRepositoryRuntimeFixtureRegressionSuite`). Qualify the two existing tags as `docker.io/library/postgres:18-alpine` and `docker.io/valkey/valkey:9.1.2-alpine`; these match existing canonical references and preserve tags. The separately pinned managed Valkey image and provider catalog are not modified. Assert both exact fully qualified fixture refs alongside every existing healthcheck assertion.
- No product runtime behavior, registry alias/search configuration, short-name enforcement, pre-pull workaround, provider placement, image version, authentication, TLS, scope, cleanup, timeout, workflow or other test change. No second CI/helper PR. If a truly distinct product failure remains after exact correction, record the actual evidence for technical scope disposition; do not broaden or waive this card's gate. 0429-058 addressed a different Renovate Valkey 8 digest fixture and is not duplicated.

## Acceptance and required checks

- **Test binding:** contract — extend the existing `TestRepositoryBackendProbeFixtureChecksAuthenticatedReadiness` already called by `TestGuidedRepositoryRuntimeFixtureRegressionSuite` on the existing `cli-guided-tests` gate (`go test ./cmd/baha -run '^TestGuided' -count=1`) and retain its ordinary package discovery. Prove regression fails against both old short names and passes with same qualified tags, all existing authenticated success, wrong/empty output and command-error cases remain.
- Exact candidate native `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI` mandatory actual RUN/PASS on rootless Podman and corresponding Docker because fixture is shared; `BASEHARBOR_CI_RUNTIME_INTEGRATION=1`, `BASEHARBOR_TEST_RUNTIME=docker|podman`, canonical application PostgreSQL and Valkey scope, umask 022, verified exact candidate runtime image/binary/source and clean leased host, no Docker/Compose fallback for Podman. Existing native data-capabilities/runtime workflow and exact approved targeted native lane only. If normal selection omits the required test, obtain actual exact-head approved native witness through the existing route; do not count echoed commands, aggregate green or skipped tests.
- Real repository workload starts, authenticated PostgreSQL SELECT 1 and Valkey semantic readiness, application probe commands against actual backends, ordinary retirement preserves canonical identity/data and unrelated installation, clean owned teardown. Record source/candidate SHA, named route, actual result and cleanup. No release on a failed or missing named test. Final integrated release acceptance remains separate and unchanged.

## Evidence and dependencies

See [merged-candidate image resolution evidence](../evidence/v0.4.29-repository-probe-image-resolution-2026-12-26.md). Previous 0429-052 accepted diagnostic implementation and 0429-050 exact candidate image receipt are prerequisites; neither acceptance substitutes for this demonstrated failed native gate. 0429-014 release coordination must wait for this narrow independently verified fix; do not create a dependency back to 014. Independent remaining work is not serialized. Use one normal product PR and ordinary protected review, no new feature or v0.4.30 activation.

### Native qualification witness (2026-12-26 CET)

- Product [PR #2255](https://github.com/mcpdev80/baseharbor/pull/2255), exact tested head [e567cea1cbff35f3b5895375e4a46d1218452f0f](https://github.com/mcpdev80/baseharbor/commit/e567cea1cbff35f3b5895375e4a46d1218452f0f), exact then-current develop `c48450b7a48a704eb7713844cb6b592c28b1ed73`, tree `40c75cb8ca06b54554ae78321c431744ffbad163`. Both isolated native instances used exact source-stamped candidate binary SHA-256 `e28d20f08aa7e4bd660351562b0538f3b868c5a949b2b82e4192cfa7c3978c60`, same test-only binary SHA-256 `4173bcc0ccf3aefb148a6c9b207ff4d6a44982735d2bc28635850edbcd8753c3`, confirmed in per-runtime candidate images. Existing exact named route with `BASEHARBOR_CI_RUNTIME_INTEGRATION=1` and selected `BASEHARBOR_TEST_RUNTIME`, application PostgreSQL and Valkey, umask 022 and clean exclusive test host; no Podman Docker/Compose fallback.
- Rootless Docker image `sha256:d737821d80e9beffaae3a67bd682b2b70e6c253ee82393c358fa396e7fc8b272`: actual `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI` **RUN / PASS** (304.29s, exit 0), gate 01:42:23–01:48:43 CET, cleanup verified at 01:48:43 CET.
- Rootless Podman image ID `bd3fbd736783324b05becfa7c1c34aef2476ee6610fe68eabce976ec43607ed0`: actual same named test **RUN / PASS** (376.70s, exit 0), gate 01:42:16–01:49:42 CET, cleanup verified at 01:49:44 CET.
- Both real test logs explicitly report ordinary retirement verified: owned runtime absent, canonical identity/data/material retained, unrelated shared installation unchanged. Both exclusive leases released, runner inactive, rootful and rootless container/volume inventories empty and only default networks. The previously reproduced short-name failure no longer occurred in these actual runs; existing authenticated readiness and backend probe assertions executed fully.
- This is an exact native witness for the stated head/base only, not a hosted CI result or an acceptance/merge decision. Reconcile any subsequent candidate/base change under ordinary review; mandatory protected CI and final integrated release qualification remain separate. Historical negative witness above is retained.
