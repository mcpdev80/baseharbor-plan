---
id: t-20261224-r29-native-full-reset-empty-fixture
card_number: "0429-062"
card_short_title: "Native reset empty fixture"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Start the native full reset acceptance test with the intended coreless Target fixture instead of a synthetic Core owner.
kanban_title: "0429-062 · Native reset empty fixture"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2243"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2243"]
merge_heads: ["mcpdev80/baseharbor#2243@8b53202cbc884546487b598178ba38137d7d2376"]
---

- [x] t-20261224-r29-native-full-reset-empty-fixture · Native reset empty fixture #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2243](https://github.com/mcpdev80/baseharbor/pull/2243)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2243)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2243](https://github.com/mcpdev80/baseharbor/pull/2243)  
**Source:** 
<!-- /generated:links -->

## Goal

Start the native full reset acceptance test with the intended coreless Target fixture instead of a synthetic Core owner.

## Scope and ownership

- Exact initial write path [cmd/baha/application_full_reset_native_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/application_full_reset_native_test.go). At exact Core ac352038, Docker native TestApplicationFullResetRequiresNativeCurrentScopeAndDeletesSelectedData failed in 0.11s before any actions: line 52 unexpected Core installation state: <nil>. Line 31 configureTestTarget creates synthetic owner (target_test_helpers_test.go:66–72); assertCorelessHost (app_coreless_runtime_test.go:330–338) requires os.ErrNotExist. Existing configureTestTargetEmpty (:76–92) is designed for precisely this empty Target fixture.
- Replace the fixture setup with existing configureTestTargetEmpty; preserve genuine Core-absence assertion before actions and all current-scope/consent/security assertions, no product changes or weakened assertions.
- No production implementation/security changes, new fixture-wide helper, unrelated test paths, workflow changes, helper PR, gate weakening or broad timeout. Keep normal native provider ownership, cleanup and security assertions; one card/one product PR.

## Acceptance and required checks

- Reproduce or preserve exact original failure and test the narrow fixture correction with ordinary focused Go tests/source checks. Actual scoped full reset including current exact native consent, stale refusal, foreign/sibling protection, selected data deletion, no residual owned resources and no invented ownership. Podman counterpart pending, no PASS claim.
- **Test binding:** run actual `TestApplicationFullResetRequiresNativeCurrentScopeAndDeletesSelectedData` on both supported actual Docker and rootless Podman with `BASEHARBOR_APP_FULL_RESET_ACCEPTANCE=1` and exact existing engine-selection contract, using existing targeted-integration.yml:207/224 or existing authorized exclusive disposable-host QA route. Verify actual named RUN/PASS on exact corrected candidate, no skip, aggregate-only claim or synthetic substitute. Normal protected selected CI plus actual two-engine acceptance required; derive exact trusted candidate route and preserve coverage, no helper PR or CI bypass.
- Record exact source SHA, engine, activation, real named outcome and scoped native cleanup with clean isolated state. Native host leases must be exclusive and only after existing queues finish and ownership state is clean; no competing test or foreign resource cleanup.

## Evidence and dependencies

See [native fixture routing observations](../evidence/v0.4.29-native-fixture-routing-2026-12-24.md). This is initially a separate test-only scope disjoint from remaining 045/050–060 and the other two fixture cards. No artificial dependency; mandatory accepted result for 014 before 011 candidate preparation; no reverse edge.
