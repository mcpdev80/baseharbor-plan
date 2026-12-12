---
id: t-20261120-r28-signal-one-active-write-path
card_number: 0428-193
card_short_title: two write paths one signal
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: ""
kanban_title: 0428-193 · two write paths one signal
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity, t-20261120-r28-runtimetarget-failclosed]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["internal/observability/registry.go", "internal/observability/registry_test.go"]
kanban_acceptance: ["Start 0428-193 writes to internal/observability/registry.go only after 0428-190 has merged into develop. Allow one active writer across 0428-189–194.", "Keep Update delegating to UpdateSignal. Match ID, Provider and Kind for replacement so another provider's same-ID, same-kind signal survives.", "Exercise both entry points in TestUpdateSignalReplacementIsProviderScoped through normal package discovery and record execution in the existing affected Go package route at the Core candidate SHA."]
---

- [ ] t-20261120-r28-signal-one-active-write-path · Update and UpdateSignal are two live paths that write the same signal with different guarantees. #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/bug
    <!-- generated:card -->
    **Waiting for prerequisites**  
    **Needs:** [t-20261120-r28-runtimetarget-failclosed](t-20261120-r28-runtimetarget-failclosed.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md), [t-20261120-r28-runtimetarget-failclosed](t-20261120-r28-runtimetarget-failclosed.md)  
**Required by:** [t-20261120-r28-prune-key-too-coarse](t-20261120-r28-prune-key-too-coarse.md)  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:180-255,314-336`: both paths create or update one signal but validate differently, so which guarantees hold depends on the CALLER. A card that hardens one path therefore leaves the other open - the pattern behind 0428-166 and behind today 0428-184.

## Read-only findings

On Core `8141ea8f3096624db2027826f10b4f3c66863442`, `Update` already
adapts its metrics input and delegates to `UpdateSignal`. The shared writer's
replacement predicate matches `ID` and `Kind`, so an update can remove a
same-ID, same-kind row belonging to another provider. Registry IDs are unique
per provider. `PruneProviderSignals` and `ReconcileProviderSignals` already
include provider ownership in their selection.
[Shared writer](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/internal/observability/registry.go#L268)
[Provider-scoped prune](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/internal/observability/registry.go#L189)

## Acceptance

1. Start 0428-193 writes to `internal/observability/registry.go` only after
   0428-190 has merged into `develop`, with one active writer across cards
   0428-189–194.
2. Keep `Update` delegating to `UpdateSignal`. Add `Provider` to the
   replacement predicate so only the matching `(ID, Provider, Kind)` row
   is replaced.
3. Add `TestUpdateSignalReplacementIsProviderScoped` in `registry_test.go`.
   In isolated cases for both entry points, seed two valid metrics rows
   with the same ID and kind under different providers. Apply the same
   update to one provider through each entry point. Require both calls to
   succeed and produce the same stored records, with the intended row
   replaced exactly once and the other provider's row unchanged. Seed the
   rows independently of the replacement path under test so the regression
   detects the missing provider comparison on update.

- **Test binding (normal auto-discovery).** Package
  `github.com/mcpdev80/baseharbor/internal/observability` uses
  `BASEHARBOR_STATE_DIR` set to `t.TempDir()` on the existing Linux runner.
  A change to either scoped Go file on a non-draft Core PR against `develop`
  selects `./internal/observability` in **PR · Affected Go packages**
  (`pr_affected_go`) through `scripts/pr-unit-database.sh affected`.
  The existing `go-unit-tests` package shard also discovers the test when
  selected. For product acceptance, record the test name, selected check,
  selecting PR path and event, and executed result at the exact Core SHA.
  [Core PR workflow](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/.github/workflows/ci.yml#L1633)

## Boundaries

Limit the implementation to the replacement predicate in
`internal/observability/registry.go` and its regression in
`internal/observability/registry_test.go`. Preserve the existing conversion,
validation, registry schema and CI routes.

## Read-only start and source-edit gate

The read-only diagnosis could start independently of
[0428-078](t-20261114-r28-perses-dashboard-identity.md), whose prerequisite
merge is recorded on that card. No 0428-193 writer may start editing
`internal/observability/registry.go` until
[0428-190](t-20261120-r28-runtimetarget-failclosed.md) has merged into
`develop`. Keep one active writer across `registry.go` for 0428-189–194.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
