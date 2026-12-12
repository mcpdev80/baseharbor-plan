---
id: t-20261120-r28-registerprovider-signal-failclosed
card_number: 0428-191
card_short_title: provider signal not closed
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: ""
kanban_title: 0428-191 · provider signal not closed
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
kanban_acceptance: ["The read-only diagnosis may start independently of 0428-078. Trace RegisterProviderSignals, its callers, validation and cleanup on develop. Locate the reject-or-skip decision and identify the existing tests and smallest fixture that detects a surviving partial registration.", "Return source references, findings that depend on the 0428-078 target/state-root schema, and the minimal regression and existing CI route, including the test package, fixture and selecting path or event. Limit this slice to inspection and reporting. File and branch edits, test and CI runs, acceptance and merges are outside its scope.", "0428-078 must merge before any internal/observability/registry.go source edit. All six cards (0428-189–194) overlap in that file. Serialize their source edits after the merge."]
---

- [ ] t-20261120-r28-registerprovider-signal-failclosed · RegisterProviderSignals keeps a registration that should have been refused for an unwanted signal. #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/bug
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

`internal/observability/registry.go:180-255`: an undesired or unresolvable signal is stored anyway instead of aborting the registration. A provider that fails part of its registration therefore leaves a half-valid registry that later phases read as complete.

## Acceptance

1. Decide and document at the site what "unwanted" means: (a) reject with an error, or (b) skip with a recorded reason - and make the code do exactly that one thing.
2. A regression proving a partial provider registration leaves NO entry behind (or leaves the documented skipped set), red when a silent half-entry survives.
3. Name the CI job that runs the test.

## Boundaries

internal/observability/registry.go, and provider_registration.go only if the refusal is decided there, plus tests.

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
