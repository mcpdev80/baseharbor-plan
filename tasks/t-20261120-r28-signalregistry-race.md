---
id: t-20261120-r28-signalregistry-race
card_number: 0428-192
card_short_title: registry has no lock
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: ""
kanban_title: 0428-192 · registry has no lock
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["@read-only"]
kanban_acceptance: ["The read-only diagnosis may start independently of 0428-078. Trace the registry read-modify-write paths, callers and tests on develop. Check for locking, atomic rename and serialization, and identify a deterministic two-writer regression that asserts both writes survive or a writer returns a named error.", "Return source references, findings that depend on the 0428-078 target/state-root schema, and the minimal regression and existing CI route, including the test package, fixture and selecting path or event. Limit this slice to inspection and reporting. File and branch edits, test and CI runs, acceptance and merges are outside its scope.", "0428-078 must merge before any internal/observability/registry.go source edit. All six cards (0428-189–194) overlap in that file. Serialize their source edits after the merge."]
---

- [ ] t-20261120-r28-signalregistry-race · The signal registry has no cross-process guard, so two concurrent writers overwrite each other. #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/bug
    <!-- generated:card -->
    **Waiting for prerequisites**  
    **Needs:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:472-513,515-530`: read-modify-write without a lock or an atomic rename. Two processes (two baha invocations, or the connector racing the CLI) that register at the same time can lose one registration completely while both report success.

## Read-only reconciliation

At Core `f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3`, registry mutations
already share an exclusive file lock across the read, mutation and write.
The writer replaces the registry atomically so concurrent readers see a
complete snapshot. The remaining gap is a regression that proves concurrent
mutations survive. [Shared writer and guards](https://github.com/mcpdev80/baseharbor/blob/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3/internal/observability/registry.go#L627-L696)

## Acceptance

1. Preserve and document the existing guards at the shared writer. The file lock serializes read-modify-write operations, and atomic replacement preserves complete snapshots for readers.
2. A regression that runs two concurrent mutations against the same file and asserts both survive (or the loser fails with a named error): red without the guard.
3. Keep the test deterministic and inside the CI time budget; name the job that runs it.

- **Test binding (normal auto-discovery).** Place the two-writer regression in `internal/observability/registry_test.go`. Use a registry file in a temporary directory shared by both writers on the Linux runner. On a non-draft Core PR against `develop`, a diff touching that test or `internal/observability/registry.go` selects the package in [PR · Affected Go packages](https://github.com/mcpdev80/baseharbor/blob/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3/.github/workflows/ci.yml#L1633-L1665). If the PR selects the full Go suite, [PR · Go unit · packages](https://github.com/mcpdev80/baseharbor/blob/f5284f4b12302e30e4a2a938ee1b08fa64bf8bb3/scripts/pr-go-unit-shard.py#L143-L157) runs the package. Record the test name and its executed result at the future Core candidate SHA.

## Boundaries

internal/observability/registry.go plus test. If a helper file is needed for the lock, keep it inside internal/observability/.

## Read-only start and source-edit gate

The read-only diagnosis described above may start independently of
[0428-078](t-20261114-r28-perses-dashboard-identity.md). The dependency shown
on this card governs product work. The diagnosis ends with source findings,
schema questions and the minimal regression and CI route.

0428-078 must merge before any source edit to `internal/observability/registry.go`.
All six cards (0428-189–194) overlap in that file. Serialize their source edits
after the merge, one card at a time.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
