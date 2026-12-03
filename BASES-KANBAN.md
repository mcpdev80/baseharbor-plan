# BaseHarbor public product board

Open [BaseHarbor.base](BaseHarbor.base) with Obsidian 1.15+ and the core Bases plugin.

Each task Markdown note is one public product card. Plan preserves the product
contract, stable IDs, dependencies, releases, acceptance and evidence.
Symphony owns internal assignments and execution. This board shows the
aggregate public milestone, without internal owners, sessions, handoffs,
retries or temporary execution failures.

The public lifecycle is **Planned**, **In Progress**, **Review**, **Blocked**
and **Done**. Internally Ready maps to public Planned. When several internal
work packages implement one public card, publish their aggregate progress;
Review requires all required work to be ready for acceptance. Blocked is only
for a relevant product blocker. Done requires satisfied acceptance criteria,
successful mandatory checks, authorized acceptance and actual integration.
See [KANBAN-GUIDE.md](KANBAN-GUIDE.md) for the status contract.

Public progress is recorded in task frontmatter and rendered into the
compatibility checkbox/tag and views. `kanban_status` is the public lifecycle
field. `kanban_lane`, status tags, checkboxes, generated links and `views/` are
renderer-maintained projections; do not edit them manually. The renderer also
derives display fields such as `kanban_title` and `kanban_summary`; do not use
them as a second source of product state.

The v0.4.28 view groups the open cards by the five public milestones. Done
shows accepted completions published by Symphony. Previously closed cards,
including superseded and dropped work, remain in **Alle Details**. The formula
columns display status without writing changes back into card frontmatter.

Card properties include `kanban_title` (display title), `id`, `priority`,
`areas` and `kanban_summary`. The public `owner` field is not an internal
worker assignment. Native Kanban cannot collapse columns; inactive states are
shown in separate inventory views/count tables instead. For wider columns use
Kanban view settings > Column width in Obsidian (officially supported).

## Themes and priority colors

Each release Kanban view can show `areas` as topic tags and `priority` as
priority. These values come from existing task metadata; they are not duplicate
status or tag sources.

Colored cards require the separately enabled community plugin **Bases Colors**
(`bases-kanban-card-colors`; https://community.obsidian.md/plugins/bases-kanban-card-colors).
The plugin is not installed automatically; the board remains usable without it.

Recommended rules under Bases Colors > Card/row colors > Rules by property,
in this order, only for `BaseHarbor.base` Kanban views:

| Property | Is | Color | Display |
| --- | --- | --- | --- |
| priority | critical | Red | Left color bar |
| priority | high | Orange | Left color bar |
| priority | normal | Blue | Left color bar |
| priority | low | Gray | Left color bar |

Under Property/tag colors, enable `areas` so a topic (for example `identity`)
keeps the same color. If the plugin cannot identify a card file, include
`file.name` as a displayed card property. This is a plugin feature, not a
native Obsidian feature.

Source: https://obsidian.md/help/bases/views/kanban

## Release-scoped card identifiers (2026-11-07)

Obsidian Kanban shows a stable numeric prefix plus a concise English title:
`0427-002 · Keycloak HA Conf`. The identifier is stored in `card_number`
and the editable title in `card_short_title` (maximum 30 characters);
`kanban_title` is generated display output. The full task title and technical
`id` never change. The four digits encode the concrete release: v0.4.27
→ 0427; v0.5.1 → 0501. The last three digits increment per concrete release.
For a series without `version`, the initial patch (for example 0500 for
v0.5.x) is used; specify `version` for concrete work. Existing numbers do not
change on release moves. `plan.py render` assigns missing numbers
deterministically, `plan.py check` rejects missing or duplicate numbers.
Only concrete work from v0.4.27 onward is numbered; older tasks remain unchanged.
