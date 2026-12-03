# Public planning workflow

## Public product source

This repository publishes BaseHarbor product requirements, stable task IDs,
dependencies, releases, acceptance criteria and verified evidence. Symphony's
native Kanban owns internal assignment and execution. The Plan board records
the aggregate public milestone only; it is not an internal work queue.

Public statuses are **Planned**, **In Progress**, **Review**, **Blocked** and
**Done**. Internally Ready maps to Planned. For multiple Symphony work
packages linked to one public card, report their aggregate product progress:
Review requires all required work packages to be ready for acceptance. Blocked
is reserved for a relevant product blocker. Done requires satisfied
acceptance criteria, successful mandatory checks, authorized acceptance and
actual integration. Do not publish internal retries, worker changes,
temporary technical failures or private handoffs.

See [BaseHarbor.base](BaseHarbor.base), [BASES-KANBAN.md](BASES-KANBAN.md) and
[KANBAN-GUIDE.md](KANBAN-GUIDE.md). The existing renderer maintains the
compatibility checkbox, status tags, lanes and generated views; do not edit
generated output manually. Preserve product decisions and linked evidence.


Product engineering rules (branching, review, CI, release gates) stay in the
product repository: [DEVELOPMENT_GUIDELINES](https://github.com/mcpdev80/baseharbor/blob/develop/docs/DEVELOPMENT_GUIDELINES.md),
[CONTRIBUTING](https://github.com/mcpdev80/baseharbor/blob/develop/CONTRIBUTING.md)
and the [release audit](https://github.com/mcpdev80/baseharbor/blob/develop/docs/internal/pre-release-documentation-audit.md).
This file records the public planning contract and does not repeat those rules.

> Planning authority is this repository from the activation commit on `main` ([migration/README.md](migration/README.md)). Source GitHub issues are historical/discussion references, not a second task-status authority.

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
| `epics/<id>-<slug>.md` | Coordination for a group of tasks; children point to it with `parent` |
| `decisions/<date>-<slug>.md` | Short decisions and rationale |
| `views/` | **Generated** read-only summaries; never edit by hand |
| `migration/` | Source inventory, snapshot, manifest, coverage and cutover material |

## Task notes

```markdown
---
id: core-912
areas: [wizard]       # optional topic slugs, shown as badges
type: task            # task | bug | feature | maintenance | acceptance | architecture | review
release: v0.4.26      # a file in releases/
version: ""           # optional patch version inside a series release
parent: v0.4.26       # an epic id or a release id
priority: ""          # optional: critical | high | normal | low; empty means not set
owner: ""             # optional public product decision/acceptance owner; never an internal claim
depends_on: [core-910]
repos: [mcpdev80/baseharbor]
prs: []               # owner/repo#number
sources: ["mcpdev80/baseharbor#912"]
aliases: []           # optional: duplicate source issues this task also answers
early: false          # optional: true if explicitly pulled ahead of its release
blocker: ""           # required while #status/blocked
wait_reason: ""       # explanation for a linked, unaccepted task dependency when #status/wait
resolution: ""        # accepted | superseded | dropped, only on a checked card
evidence: []          # https links, required on a checked card
---

  - [ ] core-912 · Wizard: present a compact needs-first selection #task #release/v0-4-26 #status/planned   ← card line (not indented in a real note)

<!-- generated:links --> … <!-- /generated:links -->

## Goal / ## Scope / ## Acceptance / ## Required checks / ## Dependencies and scope / ## Public status history and evidence
```

Rules (enforced by `scripts/plan.py check`):

- Exactly **one checkbox per task note**, not indented: the card line. Write acceptance criteria as plain bullets.
- The **status tag on the card line is the only maintained lifecycle state**. Do not add a status to the frontmatter. The generated `#view/…` routing tag derives readiness; edit canonical fields and run `render`, never edit the view tag.
- The indented `generated:card` block is a read-only CardBoard preview of owner, optional priority, PRs, blocker and unfinished prerequisites. It is generated from the same task fields; it is not a second task record. Unset priority is omitted from cards; summaries retain an explicit unknown value.
- Refresh derived board content with `render` before assigning work; a checkbox edit in Obsidian does not execute Python automatically. CI rejects stale generated tags/previews.
- The card's `#release/…` tag equals the `release` field with dots replaced by dashes (CardBoard tags cannot contain dots).
- The block between `<!-- generated:links -->` markers is rendered from the frontmatter. Run `python3 scripts/plan.py render` after editing metadata.
- Use relative Markdown links (`[core-910](core-910-….md)`) so navigation works on GitHub too.
- New task: `python3 scripts/plan.py new --repo core --slug short-name --title "Area: outcome" --release v0.4.27`. IDs are never reused or renumbered ([decision](decisions/2026-10-15-stable-task-ids.md)).

## Mandatory test discovery and CI selection

Every executable task that introduces or changes a test must deliver its **test-to-CI registration and trigger** in the same acceptance scope, not merely a passing local command. State exact package/test name, required environment and runtime, CI check/gate owning the execution, and the changed paths or develop/release event selecting it. Prove that the planner selects the check for a relevant change, does not accidentally select expensive gates for unrelated changes, and that the selected job executes real assertions without a silent `Skip` or missing fixture. For unchanged package-wide Go tests, show the existing package check really runs them; do not add duplicate jobs.

Native Docker and rootless Podman/Quadlet coverage is mandatory for behavior supported on both. A mocked unit test, docker-only run or static Compose render is not native Podman acceptance. Keep self-contained checks in ordinary PR CI; put cross-repository, real host lifecycle and expensive integrations in the existing develop acceptance or release qualification instead of reintroducing blocking cross-repo PR gates. Changes to the test selection catalog and native suites belong in the same product acceptance scope, with non-overlapping file ownership.

For **previously accepted** cards, an acceptance record remains historical, but missing CI routing is an explicit **current release preparation blocker**, tracked in the [v0.4.27 test-routing audit](evidence/v0.4.27-ci-test-routing-audit-2026-11-07.md) and [CI-lanes integration task](tasks/t-20261018-r27-ci-lanes.md). Until every required test is registered and executes in the selected scope, the release cannot be qualified. The release v0.4.27 is not published; no release/tag/main promotion is authorized here.

## Lifecycle

| Card line | Meaning | Requirements |
| --- | --- | --- |
| `[ ]` `#status/backlog` | Explicitly unscheduled or awaiting triage | release `backlog` or `triage` |
| `[ ]` `#status/planned` | Scheduled. Derived: **waiting** (a dependency is not accepted), **queued** (dependencies accepted, release not yet `active`), **ready** (dependencies accepted and release `active`, or `early: true`) | — |
| `[ ]` `#status/active` | Public implementation has begun (`In Progress`) | public status projection; internal ownership remains in Symphony |
| `[ ]` `#status/wait` | Legacy lifecycle state for a dependency pause; it is not published as a public milestone | linked unaccepted `depends_on`; preserve the prior public status or use Planned before implementation |
| `[ ]` `#status/blocked` | A relevant product blocker prevents progress (`Blocked`) | concrete product blocker and linked follow-up or explicit Owner decision |
| [ ] #status/review | All required public work is ready for acceptance (`Review`) | at least one linked PR; required checks and acceptance evidence |
| `[x]` `#status/closed` | Accepted and integrated (`Done`) | `resolution: accepted`, satisfied acceptance, mandatory checks and HTTPS integration evidence |

- **Ready for review ≠ accepted ≠ release qualified.** A task is accepted only when the Maintainer has accepted the result and the required evidence is linked; a merged PR or an agent's summary alone is not acceptance. A release is qualified only when its release note says `status: qualified` with evidence — never because all its cards are checked.
- Ticking the checkbox in CardBoard appends `@completed(…)` but keeps the old status tag; the validator then fails until you change the tag to `#status/closed` and add `resolution` and `evidence`. That is intentional.
- `superseded` needs `superseded_by: <id>`; a superseded task counts as accepted only when its replacement is.
- Status projection is updated through the existing public progress path. Use the existing renderer and validator; do not use internal assignment fields to represent Symphony ownership.

## Public task quality

- State the observable product result, bounded scope, input authority, output interface and exclusions.
- Preserve stable task IDs, product dependencies, acceptance criteria, release decisions and evidence.
- Include exact required checks, test discovery, CI selection and native runtime evidence where applicable. A green unrelated suite is not proof of acceptance.
- Make product blockers concrete and link them to canonical follow-up cards when one exists. Internal capacity, retries and temporary execution faults stay in Symphony.
- Review and acceptance remain independent; an implementation result does not waive required coverage or evidence.

Keep normal Git history and preserve other contributors' commits. **No force-push** on this repository.

## Planning repository vs product repositories

This is a live shared planning repository. All authorized planning updates go directly to `main`; do not create a branch or PR unless the Maintainer explicitly requests one. That includes public status, evidence and coordinated shared planning changes. Keep commits coherent and small.

Pull current `main`, preserve concurrent updates, render and validate, then push normally (or update with an expected-SHA lease). If publication is rejected, integrate and re-check rather than overwriting or force-pushing. Existing planning branches should have their still-relevant public content integrated promptly, without treating publication as product acceptance, and be deleted after integration. No accumulation of completed planning branches. Their only required check is the cheap validator ([.github/workflows/validate.yml](.github/workflows/validate.yml)). No product runtime matrix, Docker/Podman journey or release gate applies to planning edits. Product changes keep their own branch/PR/review/CI rules in the product repositories.

## Generated files

`views/*.md`, `migration/manifest.json` and `migration/coverage.md` are generated by `python3 scripts/plan.py render` and verified in CI. They are reproducible summaries, not maintained state.

## Intake of external bugs and feature requests

After the cutover, outside reporters still open GitHub issues in the product repositories.

1. Capture the request, source and supporting evidence. Use `python3 scripts/plan.py list` to find related public cards.
2. Record one product-planning disposition: create a card, extend an existing card, or do not track. Preserve source links and explain duplicate/no-tracking decisions where needed.
3. Keep the reporter's issue for discussion; product scope, acceptance and public status live in this repository. Internal execution details stay in Symphony.

## Opening the vault

See [README.md](README.md).

## Derived visual planning

`#area/…` and `#kind/…` tags are generated from `areas` and `type`; edit the frontmatter, never a second copy of those tags. `roadmap/cards.md` is a generated read-only CardBoard projection of release scope/status and real task acceptance/blockers. Its presentation checkboxes are not task records and must not be checked; the validator rejects any edits. The Roadmap board uses only `#roadmap`, task boards use task/release tags.

Public release boards show product milestone state and acceptance evidence. Derived dependency views remain useful for product planning, but they do not represent Symphony assignment or internal readiness. Do not add a second internal task list here or mark unfinished product prerequisites accepted to make work appear ready.

## Every release has an executable closeout

[Release workflow](RELEASE_WORKFLOW.md) defines the six recurring cards and source checklist. Run `python3 scripts/release_cycles.py sync` when scheduling a concrete release or changing scope. Cleanup and Renovate intake precede future feature work; preparation waits for all scoped work; complete pre-release, promotion/tag commands and verified publication remain separate accepted stages. The already-running v0.4.26 has only the four completion cards; startup cleanup/intake is not retroactively added.
