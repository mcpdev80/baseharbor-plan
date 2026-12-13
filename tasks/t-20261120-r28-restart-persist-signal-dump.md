---
id: t-20261120-r28-restart-persist-signal-dump
card_number: 0428-189
card_short_title: restart drops signal state
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: ""
kanban_title: 0428-189 · restart drops signal state
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity]
blocked_by: [t-20261114-r28-perses-dashboard-identity]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: [https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442]
kanban_scope: ["@read-only"]
kanban_acceptance: ["The read-only diagnosis may start independently of 0428-078. Trace the dump and reload callers, the persisted id, target, class and scope, and their reconstruction order on develop. Identify existing coverage and the smallest fresh-process fixture that catches a lost or duplicated entry.", "Return source references, findings that depend on the 0428-078 target/state-root schema, and the minimal regression and existing CI route, including the test package, fixture and selecting path or event. Limit this slice to inspection and reporting. File and branch edits, test and CI runs, acceptance and merges are outside its scope.", "0428-078 must merge before any internal/observability/registry.go source edit. All six cards (0428-189–194) overlap in that file. Serialize their source edits after the merge."]
---

- [ ] t-20261120-r28-restart-persist-signal-dump · Persisted signal state is written as a dump that a restart does not fully re-establish. #task #release/v0-4-28 #status/planned #view/ready #kind/bug
    <!-- generated:card -->
    **Prerequisites accepted**  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Blocker follow-ups:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:306-312`: persistence writes a dump of the in-memory list, and on a second start not every entry the first run registered is re-established through the same path. After a restart a signal that was live before can be missing or duplicated, with no error anywhere.

## Acceptance

1. State the persistence contract in a comment at the dump site: what survives a restart, in which order, and which fields are reconstructed.
2. A regression that registers sources, persists, reloads the same file in a fresh process state and asserts the SAME set (id, target, class, scope): red when an entry is lost or duplicated.
3. Name the CI job that executes the test in the evidence; a test that only runs in a VM is not evidence (AGENTS 5.3).

## Boundaries

internal/observability/registry.go plus its test. No .github/** unless the gate route of the new test is missing - then the route belongs in this same PR (Owner guidance 2026-11-20, baseharbor-plan 51d95b99).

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
