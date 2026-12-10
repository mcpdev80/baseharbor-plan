---
id: t-20261129-handoff-seat-release
card_number: "0428-354"
card_short_title: "safe handoff-based lane"
type: task
areas: [coordination, tooling]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: Safely hand over completed work and release its execution slot while review and CI continue independently.
kanban_title: 0428-354 · safe handoff-based lane
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
kanban_followup_needed: "Umsetzung ist dem Coordinator-Tooling-Repo mcpdev80/codeman-coordinator-tooling zugeordnet (Entscheidung 2026-12-10, siehe Scope). Der Owner muss dort einen überprüfbaren Coordinator-Quellstand samt Gate-Integration bereitstellen; danach benennt die Karte Repository, tatsächlichen Einstieg, Schreibset und Testbindung korrekt und ein unabhängiger Reviewer prüft den exakten PR einschließlich Base- und Head-SHA. Karte bleibt planned: kein Implementierungsdispatch, keine Aktivierung von --handoff/auto-release, keine Selbstfreigabe durch den betroffenen Worker."
evidence: []
---

- [ ] t-20261129-handoff-seat-release · Coordinator: safe handoff-based lane release #task #release/v0-4-28 #status/planned #view/planned #area/coordination #area/tooling #kind/task
    <!-- generated:card -->
    **Priority:** high  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Safely hand over completed work and release its execution slot while review and CI continue independently.

## Scope

- Decision 2026-12-10: the implementation is assigned to the Coordinator-Tooling repository `mcpdev80/codeman-coordinator-tooling`. The `repos` field stays `mcpdev80/baseharbor` because the plan schema only accepts the known product repositories; the assignment is authoritative here in the task note.
- That repository must prove: the real lane-release entry with `allow_handoff` wired at the actual call site, cleanup, auto-release and recovery on the main path, the hosted gate that actually triggers for those scripts and tests, and negative end-to-end handoff tests.
- Read-only verified 2026-12-10: `main` holds only `README.md` and `.gitignore`; open PR #3 (head `6bf5a26db`) lacks the lane-release scripts; `.github/workflows/ci.yml` with job `python-tests` exists but does not qualify this card.
- The Owner must provide a verifiable Coordinator source state with its gate integration; afterwards this card must name repository, real entry, write set and test binding correctly, and an independent reviewer must check the exact PR including base and head SHA.
- The affected worker grants no protected CI approval; no bypass, no product PR and no activation of `--handoff`/auto-release. Ready is checked only once `allow_handoff` at the real entry, a matching drill, main-path recovery and PR-free results are unambiguously assigned; until then the card stays planned with no implementation dispatch.

## Acceptance

- Preserve the work, its identity and the information needed for follow-up.
- Release only the execution slot associated with the completed handoff; reject ambiguous or incomplete handoffs.
- Make repeated handoff requests safe and preserve work on failure.
- Keep review, CI and acceptance separate from the handoff.
