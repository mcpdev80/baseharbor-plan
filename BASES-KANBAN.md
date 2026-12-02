# BaseHarbor native Obsidian Kanban

Open [BaseHarbor.base](BaseHarbor.base) with Obsidian 1.15+ and the core Bases plugin.

Each task Markdown note is one card. `kanban_status` is the writable lifecycle source of truth. Dragging a card edits this property. The original task checkbox and `#status/...` tag are compatibility output updated by `python3 scripts/plan.py render`; don't edit the tag independently. Legacy notes without this property continue to work.

Columns: **backlog**, **planned**, ready, active, **wait**, review, blocked, closed. Backlog and Planned are visible writable board columns. Unstarted cards with open dependencies stay in **Planned**. **Active** means a worker or Codex session is currently busy doing the card's work; an owner field or historical claim alone is not enough. The Coordinator verifies the live session-to-card mapping. **Wait** is reserved for a card explicitly linked with `depends_on` to another task that is not yet accepted. `wait_reason` describes that dependency; capacity, runner, review, handoff or free-text CI holds are not valid reasons to use Wait. On `render`, once every dependency is accepted, the card automatically returns to `planned`; normal release rules then derive `ready`, `waiting` or `queued`. Unstarted cards with open dependencies remain `planned` and derive `waiting`. For a CI failure, track the CI repair as a separate task and link blocked product work to it. `blocked` is an **alarm**, reserved exclusively for a necessary Owner decision or an implementation that is currently technically impossible; it requires a precise `blocker` explanation. Derived `waiting`/`queued` stay available to CLI/report consumers.

Active requires owner. Review requires owner and PRs; it means implementation has been handed off and Codex review and/or the already-configured exact-head CI result is pending. Missing test-to-gate wiring is unfinished implementation and must be completed in the same card/PR before handoff. Wait requires an empty owner, a concrete `wait_reason`, and at least one unaccepted task in `depends_on`. Merely having an unaccepted dependency does not move an unstarted card from Planned. Blocked requires an Owner decision or currently impossible technical implementation with a precise blocker reason. Closed requires resolution (accepted, superseded, dropped) and real HTTPS evidence. Superseded requires superseded_by. Dragging to Closed alone is not acceptance.

For **v0.4.28**, a new Blocked card needs one or more existing concrete
follow-up cards in `blocked_by`, using their canonical task IDs. Plan
validates references, duplication and cycles. Use Planning with
`kanban_followup_needed` while the follow-up is still unknown. When all the
linked cards are closed and accepted, all normal prerequisites are accepted,
and release timing permits, render clears the blocker and returns the card
to Ready. The follow-up links stay as evidence. An explicit
`kanban_owner_hold` or existing Owner hold prevents automatic progression.
The [historical baseline](migration/r28-blocked-before-followups.json)
identifies untouched old blockers that still require individual migration.
Do not add new blockers to that baseline.

After dragging, run `python3 scripts/plan.py render && python3 scripts/plan.py check`, then commit/push. Existing validation remains authoritative. To reopen a closed task, clear resolution before validating. Legacy CardBoard configuration is kept for rollback; native Bases does not depend on that plugin.

https://obsidian.md/help/bases/syntax
https://obsidian.md/help/bases/views/kanban

## Kanban v2: Ready and compact card details

The writable `kanban_lane` property drives Obsidian's status columns. The lifecycle `kanban_status` remains authoritative for all other API and CLI consumers; the planning renderer reconciles a card drag to the lifecycle state and updates the derived `kanban_lane` (ready/waiting/queued are planned tasks with dependency/release computation). Codeman should change `kanban_status` via standard planning processes, not `kanban_lane` directly. Native dragging from Ready to Active or Wait is supported after a render, with ordinary release safeguards; rendering a card into Wait clears its owner automatically. A drag into Wait is valid only when at least one linked task dependency is not accepted. The renderer returns the card to Planned when those dependencies are accepted. A drag back to Active requires clearing `wait_reason`.

Card properties: `kanban_title` (display title), `id`, `owner`, `kanban_summary` (first authored overview paragraph, max 130 chars). No generated claim or invented summary. Native Kanban cannot collapse columns; inactive states are shown in separate inventory views/count tables instead. For wider columns use Kanban view settings > Column width in Obsidian (officially supported).

## Themen-Tags und Prioritaetsfarben

Jede Release-Kanban-Ansicht zeigt jetzt zusaetzlich `areas` als Themen-Tags und `priority` als Prioritaet. Diese Felder stammen aus den bestehenden Aufgaben-Metadaten; es gibt keine duplizierte Status- oder Tag-Datenquelle.

Farbige Karten benoetigen in Obsidian 1.15 das separat zu aktivierende Community-Plugin **Bases Colors** (`bases-kanban-card-colors`; https://community.obsidian.md/plugins/bases-kanban-card-colors). Das Plugin wird **nicht automatisch installiert** und das Board bleibt ohne Plugin benutzbar.

Empfohlene Regeln unter Bases Colors > Card/row colors > Rules by property, in dieser Reihenfolge, nur fuer `BaseHarbor.base` und Kanban:

| Property | Is | Farbe | Darstellung |
| --- | --- | --- | --- |
| priority | critical | Rot | Linker Farbstreifen |
| priority | high | Orange | Linker Farbstreifen |
| priority | normal | Blau | Linker Farbstreifen |
| priority | low | Grau | Linker Farbstreifen |

Unter Property/tag colors die Anzeige fuer `areas` aktivieren, damit ein Thema (zum Beispiel `identity`) immer dieselbe Farbe erhaelt. Falls das Plugin die Kartendatei nicht zuordnen kann, muss auch `file.name` als anzeigbare Karteneigenschaft vorhanden sein; die Plugin-Dokumentation fordert einen sichtbaren Dateinamen. Das ist eine Plugineigenschaft, kein natives Obsidian-Feature.

Quelle: https://obsidian.md/help/bases/views/kanban


## Release-scoped card identifiers (2026-11-07)

Obsidian Kanban shows a stable numeric prefix plus a concise English title:
`0427-002 · Keycloak HA Conf`. The identifier is stored in `card_number`
and the editable title in `card_short_title` (maximum 30 characters);
`kanban_title` is generated display output. The full task title and technical
`id` never change. The four digits encode the concrete release: v0.4.27
→ 0427; v0.5.1 → 0501. The last three digits increment per concrete release.
For a series without `version`, the initial patch (for example 0500 for
v0.5.x) is used; specify `version` for concrete work. Existing numbers do
not change on release moves. `plan.py render` assigns missing numbers
deterministically, `plan.py check` rejects missing or duplicate numbers.
Only concrete work from v0.4.27 onward is numbered; older tasks remain unchanged.
