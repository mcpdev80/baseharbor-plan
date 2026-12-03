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
depends_on: [t-20261114-r28-perses-dashboard-identity]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["@read-only"]
kanban_acceptance: ["Independent prework for 0428-193 only: inspect both public registry mutation entry points and their validators on develop. Map where validation differs and identify the smallest shared-writer seam and same-mutation regression needed to prove both entry points produce the same error and stored record.", "Keep dependency on 0428-078 unchanged. Report which findings depend on its target/state-root schema. Read-only inspection only; do not edit files, run tests or CI, accept, or merge."]
codeman_claim: 439dd326-5512-454f-a602-2d99d9691b5c
---

- [ ] t-20261120-r28-signal-one-active-write-path · Update and UpdateSignal are two live paths that write the same signal with different guarantees. #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:180-255,314-336`: both paths create or update one signal but validate differently, so which guarantees hold depends on the CALLER. A card that hardens one path therefore leaves the other open - the pattern behind 0428-166 and behind today 0428-184.

## Acceptance

1. Make one path the single active writer; the other either becomes a thin call into it or is explicitly deprecated at the site, not in a ticket.
2. A regression that drives BOTH public entry points with the same mutation and asserts identical validation (same error, same stored record).
3. Name the CI job that runs the test.

## Boundaries

internal/observability/registry.go plus tests.

## Sequel note

This card declares `t-20261114-r28-perses-dashboard-identity` (0428-078) on purpose: the owner's takeover of that card
currently holds `internal/observability/registry.go` for the target / state-root schema. Start this card only after that
write is merged, otherwise the two changes collide in the same file (AGENTS 4.3).


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
