# BaseHarbor public product board

Start with [HOME.md](HOME.md) for repository navigation, [WORKFLOW.md](WORKFLOW.md)
for contributor guidance, and [AGENTS.md](AGENTS.md) for repository rules.

Open [BaseHarbor.base](BaseHarbor.base) with Obsidian 1.15+ and the core Bases plugin.

Each task Markdown note is one public product card. Plan preserves the product
contract, stable IDs, dependencies, releases, acceptance and evidence.
This board records aggregate public product milestones. Updating a card does
not automatically hand work to an execution system.

The public lifecycle is **Planned**, **In Progress**, **Review**, **Blocked**
and **Done**. A task whose dependencies are accepted and whose release is
active appears as Ready in the generated board and maps to public Planned.
When a public card spans several deliverables, publish aggregate progress;
Review requires all required work to be ready for acceptance. Blocked is only
for a relevant product blocker. Done requires satisfied acceptance criteria,
successful mandatory checks, authorized acceptance and actual integration.
See [KANBAN-GUIDE.md](KANBAN-GUIDE.md) for the status contract.

Public progress is recorded in task frontmatter. `kanban_status` is the public
lifecycle field. `kanban_lane` is the Bases column property: contributors may
move a card between lanes, and `python3 scripts/plan.py render` reconciles that
input with the last rendered compatibility status before deriving the
consistent status, lane and tags. A lane change is not an acceptance override;
the validator still enforces product dependencies, Owner holds and acceptance
evidence. The checkbox, status tags, generated links and `views/` are
compatibility/renderer output; do not edit those manually. Ready is a derived
lane that maps to the public Planned milestone. The renderer also derives
display fields such as `kanban_title` and `kanban_summary`; do not use them as a
second source of product state.

Release views group open cards by the five public milestones. Done shows
accepted product completions. Previously closed cards, including superseded
and dropped work, remain in **Alle Details**. The formula columns display
status without writing changes back into card frontmatter.

Card properties include `kanban_title` (display title), `id`, `priority`,
`areas` and `kanban_summary`. The public `owner` field records product
accountability. Native Kanban cannot collapse columns; inactive states are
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
