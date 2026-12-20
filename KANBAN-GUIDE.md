# Public planning status guide

This repository is the public source for BaseHarbor product requirements,
stable task IDs, dependencies, releases, acceptance criteria and evidence.
Internal assignments and execution stay outside Plan. This board shows public
product progress only; it does not expose worker names, retries, handoffs,
sessions or temporary execution failures.

## Public status

| Public Plan status | Meaning |
| --- | --- |
| **Planned** (`planned`) | Not yet in product implementation, including internally Ready work and work waiting on internal capacity or dependencies. |
| **In Progress** (`active`) | Implementation of the public product outcome has begun. |
| **Review** (`review`) | The complete public outcome is ready for acceptance and its required review/checks are running or complete. A linked PR is required. |
| **Blocked** (`blocked`) | A relevant product blocker prevents progress and has a concrete linked product follow-up or an explicit Owner decision. Internal retries, worker changes, runner capacity and temporary technical failures do not qualify. |
| **Done** (`closed`) | The reviewer completes the review and required checks, merges the linked product PR, and records Done with merge evidence. No second review or separately published Review state is required after merge. |

For a public card represented by multiple implementation work packages, publish the
aggregate product milestone: Planned until required implementation has begun;
In Progress while any required work remains underway; Review only when all
required work is ready for acceptance; Blocked only when a relevant product
blocker prevents the overall outcome; and Done only after every required
package satisfies the completion conditions above. Internal task details stay
outside the public Plan.

Only public card IDs and the five mapped status values cross into this board.
Keep the public task's product scope, dependencies, release, acceptance and
evidence in Plan. Do not copy internal owner/session data into the public
`owner` field. A Plan `wait` status is not a public milestone: preserve the
last public status (or Planned before implementation begins).

## Task fields and acceptance

| Field | Public purpose |
| --- | --- |
| `id` | Stable task identity; never reuse or renumber it. |
| `card_number`, `card_short_title` | Stable release display number and concise title. |
| `release`, `parent`, `type`, `areas`, `priority` | Product planning and navigation metadata. |
| `depends_on`, `blocked_by` | Product dependencies and linked product follow-ups. |
| `repos`, `sources`, `prs` | Product repository, source and change references. |
| `blocker`, `wait_reason` | Public product blocker or linked-dependency explanation when applicable. |
| `resolution`, `evidence` | Authorized outcome and verifiable public evidence for completed records. |

The task note remains the authoritative product contract. Preserve its Goal,
Scope, Acceptance, Required checks, Dependencies and evidence. Internal
assignment and execution history is not part of the public status contract.

## Updating and validating

Public progress changes are published through the existing status projection
and renderer. Do not edit generated status tags, checkboxes, `kanban_lane` or
`views/` by hand. Keep each change limited to public card IDs and statuses,
then run:

```bash
python3 scripts/plan.py render && python3 scripts/plan.py check
```

The validator remains authoritative for task identities, dependencies,
acceptance, evidence and generated views. Preserve release-scoped card numbers
and all existing product history.
