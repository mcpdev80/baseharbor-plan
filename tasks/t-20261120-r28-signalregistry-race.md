---
id: t-20261120-r28-signalregistry-race
card_number: 0428-192
card_short_title: concurrent writes survive
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Prove that concurrent writes to the signal registry preserve every distinct source.
kanban_title: 0428-192 · concurrent writes survive
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2002"]
merge_heads: ["mcpdev80/baseharbor#2002@920d2f079b6cf57d37ee8a8a2ed6406129af2961"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2002", "https://github.com/mcpdev80/baseharbor/commit/5d7cbe35e16f909d0e8f27b830db0b0d104ef9c6", "https://github.com/mcpdev80/baseharbor/actions/runs/49017041453"]
kanban_scope: ["internal/observability/registry_test.go"]
kanban_acceptance: ["Coordinate concurrent UpdateSignal and ReconcileMatching calls against one temporary registry, writing distinct sources with disjoint ownership.", "Every write returns nil. After all writers finish, ListAll returns nil error and contains every written source exactly once, independent of write order.", "TestConcurrentSignalRegistryWritesPreserveDistinctSources runs under the existing affected Go package selection for ./internal/observability."]
---

- [x] t-20261120-r28-signalregistry-race · Prove that concurrent signal registry writes preserve distinct sources. #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#2002](https://github.com/mcpdev80/baseharbor/pull/2002)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2002), [proof 2](https://github.com/mcpdev80/baseharbor/commit/5d7cbe35e16f909d0e8f27b830db0b0d104ef9c6), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49017041453)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#2002](https://github.com/mcpdev80/baseharbor/pull/2002)  
**Source:** 
<!-- /generated:links -->

## Goal

Prove that concurrent writes to the signal registry preserve every distinct source.

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:472-513,515-530`: read-modify-write without a lock or an atomic rename. Two processes (two baha invocations, or the connector racing the CLI) that register at the same time can lose one registration completely while both report success.

## Read-only reconciliation

The completed read-only diagnosis at Core
`f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3` found that all registry mutations
use `mutate` or `mutateChanged`. The shared writer holds an exclusive
`flock` across the read, mutation and write, then publishes the snapshot
by writing a temporary file and atomically renaming it over the registry.
The gap is test coverage for survival of concurrent writes. [Shared writer and guards](https://github.com/mcpdev80/baseharbor/blob/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3/internal/observability/registry.go#L627-L696)

## Acceptance

1. In `TestConcurrentSignalRegistryWritesPreserveDistinctSources`, point
   `BASEHARBOR_STATE_DIR` at one `t.TempDir()` shared by all writers. Use
   valid sources with distinct `(Kind, ID)` keys. Run `UpdateSignal` and
   `ReconcileMatching` concurrently, with the reconcile predicate matching
   only its own source. Coordinate the writers explicitly so the test
   exercises overlapping calls without sleep-based ordering.
2. Collect the result of every write and require each to return nil. After
   all writers finish, require `ListAll` to return nil error and expose
   every written source exactly once with its written values, regardless of
   which writer finished first.

- **Test binding (normal auto-discovery).** On a non-draft Core PR against
  `develop`, a diff touching `internal/observability/registry_test.go`
  selects `./internal/observability` through the existing affected-package
  selection on a Linux runner. The fixture uses only the local temporary
  registry. If selected, the existing Go package shard also discovers and
  runs the test. Record the test, selected check, selecting change and
  executed pass at the exact Core candidate SHA.
  [PR · Affected Go packages](https://github.com/mcpdev80/baseharbor/blob/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3/.github/workflows/ci.yml#L1633-L1665)
  [PR · Go unit · packages](https://github.com/mcpdev80/baseharbor/blob/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3/scripts/pr-go-unit-shard.py#L143-L157)

## Acceptance and integration evidence

The product change was accepted on reviewed head
`920d2f079b6cf57d37ee8a8a2ed6406129af2961`.
Core PR #2002 merged that head into `develop` at
`5d7cbe35e16f909d0e8f27b830db0b0d104ef9c6`.
[Core PR #2002](https://github.com/mcpdev80/baseharbor/pull/2002)
[Merge commit](https://github.com/mcpdev80/baseharbor/commit/5d7cbe35e16f909d0e8f27b830db0b0d104ef9c6)

`TestConcurrentSignalRegistryWritesPreserveDistinctSources` uses a shared
temporary `BASEHARBOR_STATE_DIR` on Linux. The change to
`internal/observability/registry_test.go` on the non-draft PR against
`develop` selected `./internal/observability` in **PR · Affected Go packages**.
The check ran the full package with `-count=1` and passed at the exact
reviewed head. The test is auto-discovered and contains no skip path.
**PR Selected Checks** also passed on that run.
[Affected Go packages job](https://github.com/mcpdev80/baseharbor/actions/runs/49017041453/job/150769572250)
[Product CI run](https://github.com/mcpdev80/baseharbor/actions/runs/49017041453)

## Boundaries

The product write scope is limited to `internal/observability/registry_test.go`.
Edits to `internal/observability/registry.go`, work on
[0428-078](t-20261114-r28-perses-dashboard-identity.md), and CI configuration
changes are out of scope. The 0428-078 prerequisite covered shared
`registry.go` edits, so this test-only slice can start independently.
Plan PRs use the standard [Plan · validate](../.github/workflows/validate.yml)
check.

## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
