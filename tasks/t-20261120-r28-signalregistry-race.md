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
kanban_status: planned
kanban_lane: ready
kanban_summary: Prove that concurrent writes to the signal registry preserve every distinct source.
kanban_title: 0428-192 · concurrent writes survive
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["internal/observability/registry_test.go"]
kanban_acceptance: ["Coordinate concurrent UpdateSignal and ReconcileMatching calls against one temporary registry, writing distinct sources with disjoint ownership.", "Every write returns nil. After all writers finish, ListAll returns nil error and contains every written source exactly once, independent of write order.", "TestConcurrentSignalRegistryWritesPreserveDistinctSources runs under the existing affected Go package selection for ./internal/observability."]
---

- [ ] t-20261120-r28-signalregistry-race · Prove that concurrent signal registry writes preserve distinct sources. #task #release/v0-4-28 #status/planned #view/ready #kind/bug
    <!-- generated:card -->
    **Prerequisites accepted**  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** not set  
**PRs:** none  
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
