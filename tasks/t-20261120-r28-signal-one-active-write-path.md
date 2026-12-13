---
id: t-20261120-r28-signal-one-active-write-path
card_number: 0428-193
card_short_title: provider-scoped replacement
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-193 · provider-scoped replacement
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2014]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2014", "https://github.com/mcpdev80/baseharbor/commit/efce8890c14c27122003b93eaaf2f05a54351c58", "https://github.com/mcpdev80/baseharbor/actions/runs/49147373584"]
merge_heads: [mcpdev80/baseharbor#2014@80dce47ad1da9e8a33751fa6a0220da251548276]
kanban_scope: ["internal/observability/registry.go", "internal/observability/registry_update_entrypoint_test.go"]
kanban_acceptance: ["In UpdateSignal's replacement predicate, match ID, Provider and Kind so updating one provider cannot remove another provider's same-ID, same-kind signal.", "Add TestUpdateSignalReplacementIsProviderScoped in internal/observability/registry_update_entrypoint_test.go. Seed same-ID, same-kind rows for two providers independently of the replacement path, update one provider through each public entrypoint, and assert the intended row is replaced exactly once while the other provider's row survives.", "Keep 0428-193 the only active writer to internal/observability/registry.go in the 0428-189–194 sequence. PR #2008 changes provider registration and registry_test.go but not registry.go; use the dedicated test file to avoid a test-file collision.", "Normal package discovery must select internal/observability through PR · Affected Go packages and execute the regression at the exact Core candidate SHA."]
---

- [x] t-20261120-r28-signal-one-active-write-path · Provider-scoped replacement keeps same-ID signals owned by other providers. #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#2014](https://github.com/mcpdev80/baseharbor/pull/2014)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2014), [proof 2](https://github.com/mcpdev80/baseharbor/commit/efce8890c14c27122003b93eaaf2f05a54351c58), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49147373584)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261120-r28-prune-key-too-coarse](t-20261120-r28-prune-key-too-coarse.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#2014](https://github.com/mcpdev80/baseharbor/pull/2014)  
**Source:** 
<!-- /generated:links -->

## Integration evidence

Product PR [#2014](https://github.com/mcpdev80/baseharbor/pull/2014) was merged to `develop` at exact head `80dce47ad1da9e8a33751fa6a0220da251548276`. Merge commit: [efce8890c14c27122003b93eaaf2f05a54351c58](https://github.com/mcpdev80/baseharbor/commit/efce8890c14c27122003b93eaaf2f05a54351c58), merged at 2026-12-13T19:05:43Z. CI run [49147373584](https://github.com/mcpdev80/baseharbor/actions/runs/49147373584) passed at that exact head, including PR Selected Checks and PR · Affected Go packages.

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

The original finding was that the two update entrypoints could have different guarantees. On current develop `2bc738744bf548bebcebe9455d7cbeb10ca0b3ce`, `Update` already delegates to `UpdateSignal`; however, the shared replacement predicate matches `ID` and `Kind` without matching `Provider`. Registry IDs are unique per provider, so updating one provider can discard another provider's same-ID, same-kind signal.

## Current source evidence

On current develop `2bc738744bf548bebcebe9455d7cbeb10ca0b3ce`, `Update` adapts its metrics input and delegates to `UpdateSignal`, while `UpdateSignal` replaces rows whose ID and kind match but whose provider is not considered. The smallest code change is to include provider in that replacement predicate. `PruneProviderSignals` and `ReconcileProviderSignals` already include provider ownership in their selection.
[Shared writer and replacement predicate](https://github.com/mcpdev80/baseharbor/blob/2bc738744bf548bebcebe9455d7cbeb10ca0b3ce/internal/observability/registry.go#L268-L286)
[Provider-scoped prune](https://github.com/mcpdev80/baseharbor/blob/2bc738744bf548bebcebe9455d7cbeb10ca0b3ce/internal/observability/registry.go#L189-L204)

## Acceptance

1. Keep `Update` delegating to `UpdateSignal`. Add `Provider` to the
   replacement predicate so only the matching `(ID, Provider, Kind)` row
   is replaced.
2. Add `TestUpdateSignalReplacementIsProviderScoped` in
   `registry_update_entrypoint_test.go`. In isolated cases for both entry
   points, seed two valid metrics rows with the same ID and kind under
   different providers. Apply the same update to one provider through each
   entry point. Require both calls to succeed and produce the same stored
   records, with the intended row replaced exactly once and the other
   provider's row unchanged. Seed the rows independently of the replacement
   path under test so the regression detects the missing provider comparison
   on update.
3. Keep 0428-193 the only active writer to `registry.go` in the 0428-189–194
   sequence. The current 0428-190 PR #2008 does not edit `registry.go`; this
   card uses a separate test file because #2008 edits `registry_test.go`.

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
`internal/observability/registry_update_entrypoint_test.go`. Preserve the
existing conversion, validation, registry schema and CI routes. The open
0428-190 PR #2008 changes `provider_registration.go` and `registry_test.go`,
not `registry.go`; the independent test file avoids overlap with that work.

## Start boundary

The earlier read-only diagnosis is complete; its source findings remain
recorded above. The prerequisite 0428-078 is closed and accepted. This
independent slice is the only active writer to `registry.go` in the
0428-189–194 sequence. PR #2008 is the active 0428-190 writer, but its diff
does not touch `registry.go`; its `registry_test.go` edits are avoided by the
dedicated test file. A later base update, if required by normal merge
protection, is a merge condition and does not prevent this implementation
and package test from starting.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
