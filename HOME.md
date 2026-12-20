# BaseHarbor planning home

**Grafische Roadmap:** [Roadmap.base](Roadmap.base) — übergeordnete Release-Karten (Current, Next, Later, Delivered). **Aufgabenboards:** [BaseHarbor.base](BaseHarbor.base) — jeweils pro Release.

**Latest published release:** [v0.4.27](releases/v0.4.27.md) — remote development and onboarding. Next development release: [v0.4.28](releases/v0.4.28.md). Sequence: [ROADMAP.md](ROADMAP.md).

> Planning authority: this repository on `main`. Source GitHub issues retain discussion/history. [Activation and remaining cleanup](migration/cutover-checklist.md).

## Current work and blockers

The live state is generated from the task notes, so it is never maintained by hand here:

- [views/ready.md](views/ready.md) — tasks whose actual prerequisites are accepted; ready is not assignment.
- [views/overview.md](views/overview.md) — active, review, blocked and ready tasks; counts per release.
- [views/releases/v0.4.26.md](views/releases/v0.4.26.md) — the current release's tasks with derived state.
- [views/epics.md](views/epics.md) — tasks per epic.
- Command line: `python3 scripts/plan.py list --status active`, `--status blocked`, `--ready`.

In Obsidian: [BaseHarbor.base](BaseHarbor.base) provides **one native Kanban view per release**; the v0.4.28 board groups cards by public product milestone, while earlier boards retain their legacy lanes. [Kanban release overview](views/kanban-dashboard.md) shows Backlog, Planned and Closed counts alongside each embedded release board. Cards show task title, ID and an authored short summary. Readiness is derived from product dependencies; it does not assign work.

## Navigation

| Release | Note | Tasks |
| --- | --- | --- |
| v0.4.26 | [release](releases/v0.4.26.md) | [view](views/releases/v0.4.26.md) |
| v0.4.27 | [release](releases/v0.4.27.md) | [view](views/releases/v0.4.27.md) |
| v0.4.28 | [release](releases/v0.4.28.md) | [view](views/releases/v0.4.28.md) |
| v0.4.29 | [release](releases/v0.4.29.md) | [view](views/releases/v0.4.29.md) |
| v0.4.30 | [release](releases/v0.4.30.md) | [view](views/releases/v0.4.30.md) |
| v0.4.31 | [release](releases/v0.4.31.md) | [view](views/releases/v0.4.31.md) |
| v0.4.x (unscheduled) | [series](releases/v0.4.x.md) | [view](views/releases/v0.4.x.md) |
| v0.5.x | [series](releases/v0.5.x.md) | [view](views/releases/v0.5.x.md) |
| v0.7.x | [series](releases/v0.7.x.md) | [view](views/releases/v0.7.x.md) |
| v0.8.x | [series](releases/v0.8.x.md) | [view](views/releases/v0.8.x.md) |
| Backlog | [note](releases/backlog.md) | [view](views/releases/backlog.md) |
| Maintenance | [note](releases/maintenance.md) | [view](views/releases/maintenance.md) |
| Triage (no release decision) | [note](releases/triage.md) | [view](views/releases/triage.md) |

Decisions: [decisions/](decisions/). Process: [WORKFLOW.md](WORKFLOW.md). Product rules: [BaseHarbor development guidelines](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md).

## Roadmap and topic badges

[Roadmap.base](Roadmap.base) and [the generated Markdown roadmap](roadmap/cards.md) show one card per release or series. Cards link to scope and tasks; accepted-task counts never qualify a release.

The native board displays `areas` and priority as card properties. Maintain `areas: [ci]` (lowercase slugs) and `type` in task frontmatter, then run `python3 scripts/plan.py render`.

Current shows **all Planned tasks**, including tasks waiting for product prerequisites. Readiness is a card detail, and release boards retain the navigation views for lifecycle and dependency state.

## Release operations

Every concrete scheduled version has visible [release lifecycle cards](RELEASE_WORKFLOW.md): cleanup → Renovate intake → complete preparation → authorized pre-release → promotion/tagging commands → verified publication. Cards appear in the existing release boards; no second lifecycle board or duplicate state.

Published releases retain their historical lifecycle records. Use all six stages for new releases.

The dedicated **v0.4.27** board includes every release task and recurring release card. Its legacy lanes distinguish unfinished prerequisites, queued work, ready work, active implementation, review, blockers and closed cards. These are planning views; they do not assign work or change product status.
