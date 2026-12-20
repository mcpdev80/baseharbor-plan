# baseharbor-plan

**Native Obsidian Kanban:** [BaseHarbor.base](BaseHarbor.base) (Obsidian 1.15+) — [Bedienung und sichere Statuswechsel](BASES-KANBAN.md). CardBoard is no longer required.

Public product planning for [BaseHarbor](https://github.com/mcpdev80/baseharbor): roadmap, releases, epics, tasks, decisions and verified evidence as plain Markdown. Internal assignments and execution are managed outside this public repository. Code, PRs, reviews, CI execution and releases stay in the product repositories. Starting with v0.4.27, bounded sanitized CI evidence is also automatically archived under this planning repository's `evidence/` tree; source artifacts and trusted CI authorities remain in the product repositories.

> **Status: public planning authority on `main`.** Maintain product scope, dependencies, acceptance and evidence here. Source GitHub issues retain discussion/history. See the [activation record](migration/cutover-checklist.md); actual Obsidian UI behavior remains unverified.

## Start here

- [HOME.md](HOME.md) — current release, navigation and generated views.
- [ROADMAP.md](ROADMAP.md) — release sequence.
- [WORKFLOW.md](WORKFLOW.md) — public task model, status projection, intake.
- [AGENTS.md](AGENTS.md) — entry point for coding agents.
- [views/overview.md](views/overview.md) — read-only overview of all tasks (works on GitHub without Obsidian).

## Use without Obsidian

Everything is Markdown with relative links. Python 3.9+ (standard library only):

```bash
python3 scripts/plan.py check            # validate the vault (CI runs this)
python3 scripts/plan.py list --ready     # show product planning candidates
python3 scripts/plan.py show core-912    # one task with derived state
python3 scripts/plan.py render           # refresh generated links and views
python3 -m unittest discover -s scripts/tests
```

## Open the vault in Obsidian

1. Clone the repository and open its directory as an Obsidian vault.
2. Use **BaseHarbor.base** (native Obsidian Bases Kanban, Obsidian 1.15+). This is the current board; the historical CardBoard plugin is not needed.
3. Publish verified product progress through the regular Plan change path; keep internal assignments outside this repository. See [BASES-KANBAN.md](BASES-KANBAN.md) for public status and acceptance rules.
4. Run `python3 scripts/plan.py render && python3 scripts/plan.py check` after changes, review the diff, then commit and push. Generated views, card previews and compatibility tags are not maintained by hand.
5. The optional Obsidian Git plugin can synchronize changes; it is not a workflow/acceptance gate.

## Repository map

| Path | Content |
| --- | --- |
| `releases/` | One note per release or release series |
| `epics/` | Coordination notes |
| `tasks/` | One note per executable task |
| `decisions/` | Short decisions with rationale |
| `templates/` | Note templates (`scripts/plan.py new` uses `templates/task.md`) |
| `views/` | Generated summaries — do not edit |
| `migration/` | Source inventory, snapshot, manifest, coverage, cutover checklist |
| `scripts/` | Validator/generator, snapshot tool and tests |

## Roadmap and topic badges

[Roadmap.base](Roadmap.base) and [the generated Markdown roadmap](roadmap/cards.md) show one card per release or series. Cards link to scope and tasks; accepted-task counts never qualify a release.

The native board displays `areas` and priority as card properties. Maintain `areas: [ci]` (lowercase slugs) and `type` in task frontmatter, then run `python3 scripts/plan.py render`.
