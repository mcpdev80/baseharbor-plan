---
id: t-20261224-r29-native-core-stop-operator-fixture
card_number: "0429-063"
card_short_title: "Core stop operator fixture"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Preserve explicitly verified test operator identity across native Core stop/destroy acceptance and bounded cleanup.
kanban_title: "0429-063 · Core stop operator fixture"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2242"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2242"]
merge_heads: ["mcpdev80/baseharbor#2242@9d4e5be903174fd202b896868dd9384b8874aa78"]
---

- [x] t-20261224-r29-native-core-stop-operator-fixture · Core stop operator fixture #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2242](https://github.com/mcpdev80/baseharbor/pull/2242)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2242)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2242](https://github.com/mcpdev80/baseharbor/pull/2242)  
**Source:** 
<!-- /generated:links -->

## Goal

Preserve explicitly verified test operator identity across native Core stop/destroy acceptance and bounded cleanup.

## Scope and ownership

- Exact initial write path [cmd/baha/control_plane_stop_native_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/control_plane_stop_native_test.go). At exact Core ac352038, Docker TestCoreStopRetainsOriginalSQLCredentialsAndRunningSibling failed after 130.44s; native stop/refusal, original credentials and running sibling, SQL verify-full TLS and OpenBao manager were verified before failure. At line 204 nativeCoreDestroyRetention calls the existing control_plane_destroy_native_test.go:42 machine JSON destroy without consent; expected ErrorApprovalRequired but plain t.Context lacks authenticated operator and returns managed-environment machine operations require authenticated BaseHarbor operator. Deferred cleanup raw background at lines 75–81 loses principal and is denied too.
- Use existing testOperatorContext for explicit authenticated test operations only, preserve distinct unauthenticated denial regression; bounded context.WithoutCancel(authenticated ctx) with explicit timeout retains verified operator only for approvedNativeFixtureCleanup, exact current typed plan mandatory. Initial write ownership only this test file; control_plane_destroy_native_test.go helper only if proven necessary and Architect confirms no overlap; prefer existing helper unchanged. No production authorization or consent bypass, no global changes.
- No production implementation/security changes, new fixture-wide helper, unrelated test paths, workflow changes, helper PR, gate weakening or broad timeout. Keep normal native provider ownership, cleanup and security assertions; one card/one product PR.

## Acceptance and required checks

- Reproduce or preserve exact original failure and test the narrow fixture correction with ordinary focused Go tests/source checks. Full native stop/destroy/retry/resume/Target recovery/deletion and cleanup, original SQL credentials/sibling and TLS/OpenBao manager preservation, unauthenticated denial and authenticated missing/stale consent denial remain separate. Verify bounded authenticated cleanup on cancellation and no foreign removal; all supported topology modes. Earlier partial observations not success. Podman counterpart pending, no PASS claim.
- **Test binding:** run actual `TestCoreStopRetainsOriginalSQLCredentialsAndRunningSibling` on both supported actual Docker and rootless Podman with `BASEHARBOR_CORE_STOP_ACCEPTANCE=1` and exact existing engine-selection contract, using existing targeted-integration.yml:236/259 or existing authorized exclusive disposable-host QA route. Verify actual named RUN/PASS on exact corrected candidate, no skip, aggregate-only claim or synthetic substitute. Normal protected selected CI plus actual two-engine acceptance required; derive exact trusted candidate route and preserve coverage, no helper PR or CI bypass.
- Record exact source SHA, engine, activation, real named outcome and scoped native cleanup with clean isolated state. Native host leases must be exclusive and only after existing queues finish and ownership state is clean; no competing test or foreign resource cleanup.

## Evidence and dependencies

See [native fixture routing observations](../evidence/v0.4.29-native-fixture-routing-2026-12-24.md). This is initially a separate test-only scope disjoint from remaining 045/050–060 and the other two fixture cards. No artificial dependency; mandatory accepted result for 014 before 011 candidate preparation; no reverse edge.
