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
kanban_followup_needed: "Umfang und Abnahmekriterien sind klargestellt (siehe Goal, Scope und Acceptance). Offen bleibt der Qualifizierungsnachweis der Ausführungs-Infrastruktur: ein CI-Testlauf am genauen aktuellen Head des versionierten Tooling-Quellstands (ein bisheriger grüner Lauf deckt nur seinen eigenen Head), die Finalisierung und der Merge des Quellstands sowie die vollständige Live-Abnahme. Ein Kartenabschluss (closed) erst danach. Ein mcpdev80/baseharbor-Produkt-PR ist nicht erforderlich."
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

- This card's product outcome requires no `mcpdev80/baseharbor` product PR: the product repository's handoff-named code paths (delivery handoff, release-handoff script, OTLP receiver tests) are unrelated product/release features; the slot-release behaviour belongs to the execution infrastructure.
- Qualification requirements: automated tests covering negative, ambiguous and incomplete handoffs, idempotency, work preservation on failure and the separation of handoff, review, CI and acceptance must run in CI against the exact head under review. Archived or local runs, and runs at older heads, are no proof for the current head. Full live acceptance is required in addition before closure.
- Evidence location (decision 2026-12-10): proof is carried by the versioned tooling source state with its CI test runs at the exact head. The public plan card binds no internal system and names no internal paths, hosts or operational details; the plan schema binds product repositories only. Closure of this card follows the qualification of that source state.

## Acceptance

- Preserve the work, its identity and the information needed for follow-up.
- Release only the execution slot associated with the completed handoff; reject ambiguous or incomplete handoffs.
- Make repeated handoff requests safe and preserve work on failure.
- Keep review, CI and acceptance separate from the handoff.
