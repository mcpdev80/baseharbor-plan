---
id: t-20261224-r29-core-shared-network-native-fixture
card_number: "0429-065"
card_short_title: "Core shared network fixture"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Make the intentionally coreless shared-network fixture an explicit local Target and retain the canonical shared provider path.
kanban_title: "0429-065 · Core shared network fixture"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2245"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2245"]
merge_heads: ["mcpdev80/baseharbor#2245@aa8d174913173580332b0855c6d3c148091fb7ab"]
---

- [x] t-20261224-r29-core-shared-network-native-fixture · Core shared network fixture #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2245](https://github.com/mcpdev80/baseharbor/pull/2245)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2245)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2245](https://github.com/mcpdev80/baseharbor/pull/2245)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the intentionally coreless shared-network fixture an explicit local Target and retain the canonical shared provider path.

## Scope and ownership

- Exact initial write path [cmd/baha/core_network_binding_native_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/core_network_binding_native_test.go). At exact Core ac352038, real Docker TestCoreBootstrapRetainsApplicationSharedNetworkAndSQL failed 0.25s at line 51 before initial network/data assertions: deployment has no authoritative installation owner for its Target. Line 36 creates Target without --scope local; target.go:485,543 passes empty scope; target_mutation.go:128,175–180 persists it. Existing internal/deployment/deployment_local_owner.go:12–29 permits unowned local Coreless path only on explicit Scope=local, local access, no tenant, supported Docker/Podman and empty root. Product correctly refused. The local wrapper additionally forced application provider scope, whereas canonical targeted-integration.yml:390–419 has no such overrides.
- Select explicit --scope local and canonical supported local access contract in this test only, prove genuine coreless absence and intended selected Target/ownership before first apply. Use intended canonical shared provider scope with test-local env isolation/restoration, preserve actual shared SQL independent initial owner. Do not manufacture synthetic installation or bypass owner/tenant/consent guards. If actual Podman raw network inspect (line 98) shows mismatched app-scoped storage, use existing native host-storage adapter in this file only with proven identical native network ID/labels; do not make unrelated product changes.
- Initial one-file fixture correction only; no production implementation, permissions/consent, unrelated helper/test paths, workflow/CI files, global placement or host settings, arbitrary resource removal, helper PR or weakening. One card/one product PR.

## Acceptance and required checks

- Reproduce or preserve original native evidence, focused regression/unit and ordinary source checks. Full actual original shared provider and network ID/ownership labels, SQL marker data/credentials through repeated real authorized management bootstrap, pending reference repair, retirement/recovery and scoped cleanup. Keep exact typed consent/no unauthorized owner, actual network and SQL security assertions, foreign preservation. Test explicit local owner permitted only under the existing coreless contract; wrong scope/foreign owner remains denied. Podman counterpart pending; no earlier PASS claim.
- **Test binding:** run actual `TestCoreBootstrapRetainsApplicationSharedNetworkAndSQL` on both supported actual Docker and rootless Podman with `BASEHARBOR_CORE_SHARED_NETWORK_ACCEPTANCE=1` and exact existing engine-selection contract, using existing targeted-integration.yml:390–419 or existing authorized exclusive disposable-host QA route. Verify actual named RUN/PASS on exact corrected candidate, no skip, aggregate-only claim or synthetic substitute. Normal protected selected CI plus actual two-engine acceptance required; derive exact trusted candidate route and preserve coverage, no helper PR or CI bypass.
- Record exact source SHA, engine, activation, real named outcomes and scoped native cleanup with clean isolated state. Native host leases exclusive, only after existing queues finish and ownership state is clean; no competing test or foreign resource cleanup.

## Evidence and dependencies

See [native owner fixture observations](../evidence/v0.4.29-native-owner-fixtures-2026-12-24.md). This is a separate one-file test scope disjoint from remaining 045/050–063 and the other native owner fixture. No artificial dependency; mandatory accepted result for 014 before 011 candidate preparation; no reverse edge.
