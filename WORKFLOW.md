# Public planning for contributors

Start with [HOME.md](HOME.md) for repository navigation, [AGENTS.md](AGENTS.md)
for repository rules, and [BASES-KANBAN.md](BASES-KANBAN.md) for the public
board.

## Public product source

This repository publishes BaseHarbor product requirements, stable task IDs,
dependencies, releases, acceptance criteria and verified evidence. The Plan
board is the canonical public milestone record. A planning change publishes product state; it does not itself assign a worker
or authorize execution or release. Verified execution results may be
reflected through the normal Plan validation path.

Public statuses are **Planned**, **In Progress**, **Review**, **Blocked** and
**Done**. Ready maps to Planned. For product work represented by multiple
packages, report aggregate progress: Review requires all required work to be
ready for acceptance. Blocked is reserved for a relevant product blocker.
Done requires satisfied acceptance criteria, successful mandatory checks,
authorized acceptance and actual integration. Do not turn temporary
execution details into public product milestones.

See [BaseHarbor.base](BaseHarbor.base), [BASES-KANBAN.md](BASES-KANBAN.md) and
[KANBAN-GUIDE.md](KANBAN-GUIDE.md). Task frontmatter is the canonical planning
record. Obsidian Bases displays the public milestone and a derived lane; its
lane can also be edited as a progress input, which `plan.py render` reconciles
with the canonical status and dependencies. The checkbox and status/view tags
are compatibility output for existing tools. Preserve product decisions and
linked evidence.


Product engineering rules (branching, review, CI, release gates) stay in the
product repository: [DEVELOPMENT_GUIDELINES](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md),
[CONTRIBUTING](https://github.com/mcpdev80/baseharbor/blob/develop/CONTRIBUTING.md)
and the [release audit](https://github.com/mcpdev80/baseharbor/blob/develop/docs/internal/pre-release-documentation-audit.md).
This file records the public planning contract and does not repeat those rules.

> Planning authority is this repository from the activation commit on `main` ([migration/README.md](migration/README.md)). Source GitHub issues are historical/discussion references, not a second task-status authority.

Publish planning changes directly to `main` as fast-forward commits, without a planning pull request. Run local validation and require the GitHub `Plan · validate` check on the exact candidate commit before pushing it to `main`. Validation may use a temporary candidate ref. If `main` has moved, rebuild and validate against the current base. This does not change the product repository's pull-request, CI, or review workflow.

**No duplicate tracking Issues:** Create and update public product records only in
`tasks/`, `epics/` and `releases/` here. Never create a product-repository
GitHub Issue as a "Planning mirror", PR task-link target, receipt anchor or
secondary task card. PR descriptions and evidence must link directly to the
canonical Planning task URL/ID. Historical product Issues may remain closed
for reference; bot-owned dependency dashboards (for example Renovate) are
operational exceptions, not task-status authority. Do not reopen obsolete
mirror Issues when the Planning task remains active. The minimal merge receipt
is keyed by merge commit and PR number, not an Issue.


## Files

| Path | Holds |
| --- | --- |
| `tasks/<id>-<slug>.md` | One public product task: stable identity, goal, scope, acceptance, checks, dependencies, PR references and evidence |
| `releases/<release>.md` | Release (or series) scope, acceptance, ordering and the release's own `status` |
| `epics/<id>-<slug>.md` | Product scope grouping for related tasks; children point to it with `parent` |
| `decisions/<date>-<slug>.md` | Short decisions and rationale |
| `views/` | **Generated** read-only summaries; never edit by hand |
| `migration/` | Source inventory, snapshot, manifest, coverage and cutover material |

## Task notes

```markdown
---
id: core-912
areas: [wizard]       # optional topic slugs, shown as badges
type: task            # task | bug | feature | maintenance | acceptance | architecture | review
release: v0.4.28      # a file in releases/
version: ""           # optional patch version inside a series release
parent: v0.4.28       # an epic id or a release id
priority: ""          # optional: critical | high | normal | low; empty means not set
owner: ""             # optional public product decision or acceptance owner
depends_on: [core-910]
repos: [mcpdev80/baseharbor]
prs: []               # owner/repo#number
sources: ["mcpdev80/baseharbor#912"]
aliases: []           # optional: duplicate source issues this task also answers
early: false          # optional: true if explicitly pulled ahead of its release
kanban_status: planned # canonical public lifecycle milestone
kanban_lane: ready     # Bases lane input/display; renderer reconciles it
blocker: ""           # required while #status/blocked
wait_reason: ""       # explanation for a linked, unaccepted task dependency when #status/wait
resolution: ""        # accepted | superseded | dropped, only on a checked card
evidence: []          # https links, required on a checked card
---

  - [ ] core-912 · Wizard: present a compact needs-first selection #task #release/v0-4-28 #status/planned   ← remove the example indentation in the actual task note

<!-- generated:links --> … <!-- /generated:links -->

## Goal / ## Scope / ## Acceptance / ## Required checks / ## Dependencies and scope / ## Public status history and evidence
```

Rules (enforced by `scripts/plan.py check`):

- Exactly **one checkbox per task note**, not indented: the card line. Write acceptance criteria as plain bullets.
- `kanban_status` in frontmatter is the canonical public lifecycle milestone. The `#status/…` tag and checkbox on the card line are compatibility output; do not maintain them separately. `#view/…` describes a derived view state, not the public milestone. In Bases, `kanban_lane` is an editable lane input: a lane move is reconciled against the last rendered status, then `render` derives and writes the consistent status, lane and compatibility tags. In particular, Ready is a derived lane for the public Planned milestone, not a sixth milestone.
- The indented `generated:card` block is a read-only compatibility summary of owner, optional priority, PRs, blocker and unfinished prerequisites. It is generated from the same task fields; it is not a second task record. Unset priority is omitted from the summary; generated overview tables retain an explicit unknown value.
- Refresh derived board content with `python3 scripts/plan.py render` before reviewing or using the board. Editing a Bases property does not run the repository renderer automatically; CI rejects stale generated output.
- The compatibility card line's `#release/…` tag equals the `release` field with dots replaced by dashes.
- The block between `<!-- generated:links -->` markers is rendered from the frontmatter. Run `python3 scripts/plan.py render` after editing metadata.
- Use relative Markdown links (`[core-910](core-910-….md)`) so navigation works on GitHub too.
- New task: `python3 scripts/plan.py new --repo core --slug short-name --title "Area: outcome" --release v0.4.27`. IDs are never reused or renumbered ([decision](decisions/2026-10-15-stable-task-ids.md)).

## Mandatory test discovery and CI selection

Every executable task that introduces or changes a test must deliver its **test-to-CI registration and trigger** in the same acceptance scope, not merely a passing local command. State exact package/test name, required environment and runtime, CI check/gate owning the execution, and the changed paths or develop/release event selecting it. Prove that the planner selects the check for a relevant change, does not accidentally select expensive gates for unrelated changes, and that the selected job executes real assertions without a silent `Skip` or missing fixture. For unchanged package-wide Go tests, show the existing package check really runs them; do not add duplicate jobs.

Native Docker and rootless Podman/Quadlet coverage is mandatory for behavior supported on both. A mocked unit test, docker-only run or static Compose render is not native Podman acceptance. Keep self-contained checks in ordinary PR CI; put cross-repository, real host lifecycle and expensive integrations in the existing develop acceptance or release qualification instead of reintroducing blocking cross-repo PR gates. Changes to the test selection catalog and native suites belong in the same product acceptance scope, with non-overlapping file ownership.

For the release under qualification, missing required CI routing remains a **release preparation blocker**, even when related work has been accepted. The [v0.4.27 test-routing audit](evidence/v0.4.27-ci-test-routing-audit-2026-11-07.md) and [closed CI-lanes integration task](tasks/t-20261018-r27-ci-lanes.md) are historical records, not open requirements for later releases.

## Lifecycle

| Card line | Meaning | Requirements |
| --- | --- | --- |
| `[ ]` `#status/backlog` | Explicitly unscheduled or awaiting triage | release `backlog` or `triage` |
| `[ ]` `#status/planned` | Scheduled public milestone. Its derived lane is **waiting** (a dependency is not accepted), **queued** (dependencies accepted, release not yet `active`), or **ready** (dependencies accepted and release `active`, or `early: true`) | — |
| `[ ]` `#status/active` | Public implementation has begun (`In Progress`) | implementation has begun against the public product scope |
| `[ ]` `#status/wait` | Legacy lifecycle state for a dependency pause; it is not published as a public milestone | linked unaccepted `depends_on`; preserve the prior public status or use Planned before implementation |
| `[ ]` `#status/blocked` | A relevant product blocker prevents progress (`Blocked`) | concrete product blocker and linked follow-up or explicit Owner decision |
| [ ] #status/review | All required public work is ready for acceptance (`Review`) | at least one linked PR; required checks and acceptance evidence |
| `[x]` `#status/closed` | Accepted and integrated (`Done`) | `resolution: accepted`, satisfied acceptance, mandatory checks and HTTPS integration evidence |

- **Ready for review ≠ accepted ≠ release qualified.** For a PR-linked product card, the reviewer completes the review and required checks before merging, then records Done with the linked PR merge witness. A previously published Review state is not required for this Done update. Do not review or rerun CI after the merge just to close the card. Other cards still require their applicable acceptance evidence. A release is qualified only when its release note says `status: qualified` with evidence — never because all its cards are checked.
- To record accepted work, update `kanban_status` to `closed` and provide `resolution: accepted` plus the required evidence; then render and validate. A checkbox or compatibility tag alone never records acceptance. A Bases lane move to Done is only an input and remains subject to these acceptance guards.
- `superseded` needs `superseded_by: <id>`; a superseded task counts as accepted only when its replacement is.
- Update the canonical task record for public progress, then run the renderer and validator. The public status and generated lane derive from those canonical fields.

## Public task quality

- State the observable product result, bounded scope, input authority, output interface and exclusions.
- Preserve stable task IDs, product dependencies, acceptance criteria, release decisions and evidence.
- Include exact required checks, test discovery, CI selection and native runtime evidence where applicable. A green unrelated suite is not proof of acceptance.
- Make product blockers concrete and link them to canonical follow-up cards when one exists. Scheduling delays, retries and temporary execution faults do not change public product status.
- Review and acceptance remain independent; an implementation result does not waive required coverage or evidence.

## Planning repository vs product repositories

Keep planning changes coherent and preserve contributor commits. Do not
rewrite shared history. Follow the repository's current review and integration
requirements. Render and validate public planning edits with the repository's
normal checks. The existing [Plan validation workflow](.github/workflows/validate.yml)
runs the planning test suite and `python3 scripts/plan.py check`; planning
changes do not accept product work or authorize its execution, release,
publication or tagging. Product implementation, review and CI follow the
product repository's contribution rules; see [development guidelines](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md)
and [contribution guide](https://github.com/mcpdev80/baseharbor/blob/develop/CONTRIBUTING.md).

## Generated files

`views/*.md`, `migration/manifest.json` and `migration/coverage.md` are generated by `python3 scripts/plan.py render` and verified in CI. They are reproducible summaries, not maintained state.

## Intake of external bugs and feature requests

After the cutover, outside reporters still open GitHub issues in the product repositories.

1. Capture the request, source and supporting evidence. Use `python3 scripts/plan.py list` to find related public cards.
2. Record one product-planning disposition: create a card, extend an existing card, or do not track. Preserve source links and explain duplicate/no-tracking decisions where needed.
3. Keep the reporter's issue for discussion; product scope, acceptance and public status live in this repository. Execution details do not become product requirements or public status.

## Opening the vault

See [README.md](README.md).

## Derived visual planning

`#area/…` and `#kind/…` tags are generated from `areas` and `type`; edit the frontmatter, never a second copy of those tags. `roadmap/cards.md` is a generated read-only summary of release scope, public status, acceptance and blockers. Its presentation checkboxes are not task records; the validator rejects edits. The Roadmap Bases view uses `#roadmap`, task views use task/release tags.

Public release boards show product milestone state and acceptance evidence. Derived dependency views remain useful for product planning. Do not duplicate product work in a second list or mark unfinished prerequisites accepted to make work appear ready.

## Every release has an executable closeout

[Release workflow](RELEASE_WORKFLOW.md) defines the six recurring cards and source checklist. Run `python3 scripts/release_cycles.py sync` when scheduling a concrete release or changing scope. Cleanup and Renovate intake precede future feature work; preparation waits for all scoped work; complete pre-release, promotion/tag commands and verified publication remain separate accepted stages. Historical releases retain their original lifecycle cards. Do not recreate their startup cards.
