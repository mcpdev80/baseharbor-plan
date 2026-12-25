---
id: t-20261224-r29-mcp-native-fixture-isolation
card_number: "0429-061"
card_short_title: "MCP native fixture isolation"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: active
kanban_lane: active
kanban_summary: Bind the real MCP generic-client lifecycle test to its bootstrapped owned test Core and selected isolated target.
kanban_title: "0429-061 · MCP native fixture isolation"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2240"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r29-mcp-native-fixture-isolation · MCP native fixture isolation #task #release/v0-4-29 #status/active #view/active #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2240](https://github.com/mcpdev80/baseharbor/pull/2240)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2240](https://github.com/mcpdev80/baseharbor/pull/2240)  
**Source:** 
<!-- /generated:links -->

## Goal

Bind the real MCP generic-client lifecycle test to its bootstrapped owned test Core and selected isolated target.

## Scope and ownership

- Exact initial write path [cmd/baha/app_mcp_lifecycle_acceptance_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/app_mcp_lifecycle_acceptance_test.go). At exact Core ac352038, Docker 29.8.1 TestMCPGenericClientRealApplicationLifecycle failed after 184.38s: initial trust-plane bootstraps the Core then intentionally installs an unconfigured isolation sentinel; first baseharbor.app.setup.inspect failed with typed target not configured. Existing runtime_integration_test_support_test.go:946–956 and :1384–1415 establish the explicit per-test isolateRuntimeForTest(t, name) ownership/target selection rather than a fallback.
- Use existing isolateRuntimeForTest after bootstrap, exact captured package Core/resolver/owner and unique app/project identity; use existing authenticated test operator seam only as applicable. Preserve intentional sentinel failure for unisolated tests, no fallback to another Target, additional Core, auth skip or product change.
- No production implementation/security changes, new fixture-wide helper, unrelated test paths, workflow changes, helper PR, gate weakening or broad timeout. Keep normal native provider ownership, cleanup and security assertions; one card/one product PR.

## Acceptance and required checks

- Reproduce or preserve exact original failure and test the narrow fixture correction with ordinary focused Go tests/source checks. Full actual generic-client MCP application lifecycle including setup.inspect, subsequent actions and cleanup, original tool permissions/security/ownership and context assertions. Regression must retain intentional sentinel failure without proper isolation. Podman counterpart pending, no PASS claim.
- **Test binding:** run actual `TestMCPGenericClientRealApplicationLifecycle` on both supported actual Docker and rootless Podman with `BASEHARBOR_MCP_LIFECYCLE_ACCEPTANCE=true` and exact existing engine-selection contract, using existing mcp-lifecycle-acceptance.yml:42/65,85/146 or existing authorized exclusive disposable-host QA route. Verify actual named RUN/PASS on exact corrected candidate, no skip, aggregate-only claim or synthetic substitute. Normal protected selected CI plus actual two-engine acceptance required; derive exact trusted candidate route and preserve coverage, no helper PR or CI bypass.
- Record exact source SHA, engine, activation, real named outcome and scoped native cleanup with clean isolated state. Native host leases must be exclusive and only after existing queues finish and ownership state is clean; no competing test or foreign resource cleanup.

## Evidence and dependencies

See [native fixture routing observations](../evidence/v0.4.29-native-fixture-routing-2026-12-24.md). This is initially a separate test-only scope disjoint from remaining 045/050–060 and the other two fixture cards. No artificial dependency; mandatory accepted result for 014 before 011 candidate preparation; no reverse edge.
