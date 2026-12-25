---
id: t-20261224-r29-installation-destroy-native-fixture
card_number: "0429-064"
card_short_title: "Installation destroy fixture"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Use the intended shared provider fixture and fix ownership-scoped installation cleanup ordering across actual native project…
kanban_title: "0429-064 · Installation destroy fixture"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2244"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2244"]
merge_heads: ["mcpdev80/baseharbor#2244@e9a9fcaf077caec6075deeb1a2aee68ff8d51bca"]
---

- [x] t-20261224-r29-installation-destroy-native-fixture · Installation destroy fixture #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2244](https://github.com/mcpdev80/baseharbor/pull/2244)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2244)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2244](https://github.com/mcpdev80/baseharbor/pull/2244)  
**Source:** 
<!-- /generated:links -->

## Goal

Use the intended shared provider fixture and fix ownership-scoped installation cleanup ordering across actual native project endpoints.

## Scope and ownership

- Exact initial write path [cmd/baha/installation_destroy_native_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/installation_destroy_native_test.go). At exact Core ac352038, real Docker 29.8.1 TestInstallationDestroyCurrentChildrenInterruptedVolumeAndRetry failed at 235.15s after actual Core readiness, consented apply and managed Keycloak running. Lines 129–131 ExistingSharedBackendInventoryAt(..., "core") failed lstat of shared-backends/core because the diagnostic wrapper forced PostgreSQL/Valkey placement to application, unlike canonical targeted-integration.yml:359–378 default shared. No native destroy/retry assertions were reached. The same fixture cleanup (lines 275–307) listed four fixed projects and removed each project network before all owned endpoints across projects were removed; actual Docker rejected default/identity network removal with still-active owned Keycloak, developer gateway and application API endpoints.
- Make intended canonical shared provider placement explicit or clear only the inherited PG/Valkey fixture overrides with test-local restored environment; assert the intended provider mode and actual shared/Core owner before destroy. Preserve real Core, developer-authority, exact typed consent and prior Keycloak assertions. Capture fixture-created owner/project identities and exact native container/network/volume IDs across all own projects, including app and developer gateway. Check ownership/labels and native attachments before removal, stop/remove all verified fixture-owned containers across projects first, then verify no foreign/unknown endpoints and remove only owned networks and volumes. No broad wildcard/name-only matching, force network/container deletion, prune, unrelated host config, synthetic owner, product authorization or global fixture helper. On incomplete/conflicting inventory fail closed without removing foreign resources.
- Initial one-file fixture correction only; no production implementation, permissions/consent, unrelated helper/test paths, workflow/CI files, global placement or host settings, arbitrary resource removal, helper PR or weakening. One card/one product PR.

## Acceptance and required checks

- Reproduce or preserve original native evidence, focused regression/unit and ordinary source checks. Full actual selected current-child destruction, interrupted volume deletion and retry, foreign authority preservation and fresh exact current consent, final clean selected native data/config/owners absence. Explicit fixture regression for induced failure-path cleanup with own cross-project endpoint(s) and foreign sentinel, preserving foreign resources and refusing ambiguous ownership. Native successful cleanup must remove only exact owned resources, no residue. Prior Core/Keycloak verification is not overall PASS; Podman counterpart pending.
- **Test binding:** run actual `TestInstallationDestroyCurrentChildrenInterruptedVolumeAndRetry` on both supported actual Docker and rootless Podman with `BASEHARBOR_INSTALLATION_DESTROY_ACCEPTANCE=1` and exact existing engine-selection contract, using existing targeted-integration.yml:359–378 or existing authorized exclusive disposable-host QA route. Verify actual named RUN/PASS on exact corrected candidate, no skip, aggregate-only claim or synthetic substitute. Normal protected selected CI plus actual two-engine acceptance required; derive exact trusted candidate route and preserve coverage, no helper PR or CI bypass.
- Record exact source SHA, engine, activation, real named outcomes and scoped native cleanup with clean isolated state. Native host leases exclusive, only after existing queues finish and ownership state is clean; no competing test or foreign resource cleanup.

## Evidence and dependencies

See [native owner fixture observations](../evidence/v0.4.29-native-owner-fixtures-2026-12-24.md). This is a separate one-file test scope disjoint from remaining 045/050–063 and the other native owner fixture. No artificial dependency; mandatory accepted result for 014 before 011 candidate preparation; no reverse edge.
