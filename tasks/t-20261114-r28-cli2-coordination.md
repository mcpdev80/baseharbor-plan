---
id: t-20261114-r28-cli2-coordination
card_number: 0428-072
card_short_title: coordinate five workers
type: task
areas: [cli, architecture]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Coordinate both v0.4.28 CLI redesign and Perses as one owner-requested programme with at most five implementation/audit workers…
kanban_title: 0428-072 · coordinate five workers
priority: high
depends_on: [t-20261114-r28-cli2-final-acceptance]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/BASES-KANBAN.md", "https://github.com/mcpdev80/baseharbor-plan/blob/2ac1c199fb4123a920aceec60c911518fb8d8f51/tasks/t-20261114-r28-cli2-coordination.md"]
---

- [x] t-20261114-r28-cli2-coordination · CLI redesign: coordinate five workers #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Needs:** [t-20261114-r28-cli2-final-acceptance](t-20261114-r28-cli2-final-acceptance.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/BASES-KANBAN.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/2ac1c199fb4123a920aceec60c911518fb8d8f51/tasks/t-20261114-r28-cli2-coordination.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-final-acceptance](t-20261114-r28-cli2-final-acceptance.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Public disposition

Dropped because this card only coordinates internal workers, claims and handoffs; it has no separate product deliverable. Track product work in the scoped requirement and acceptance cards. The CLI and Perses product dependencies remain on their scoped acceptance cards; no product requirement or Owner hold is removed.

## Goal

Coordinate both v0.4.28 CLI redesign and Perses as one owner-requested programme with at most five implementation/audit workers total and one coordinator. Maintain the existing `t-20261114-r28-cli-command-semantics` umbrella and Perses dependency graph and all release prerequisites.

## Coordinator duties

- Read [owner brief](../evidence/cli-redesign-20261114/brief.md), [mapping](../evidence/cli-redesign-20261114/command-map.md), [code entry index](../evidence/cli-redesign-20261114/code-entry-index.md), product `AGENTS.md`, development guidelines and current release status. Recheck all source heads, card claims and existing work.
- Assign the five audit slices to separate workers only after their prerequisite is accepted. Claim one card per worker through the planning protocol. Do not treat unowned Ready cards as dispatched work.
- Preserve a single owner for the approved contract, registry/help integration, CI routing and other shared files. Resolve overlap before scheduling; workers must not edit another lane's files. Re-evaluate dependencies as findings and current state change, and preserve other agents' work.
- Maintain short context-limited task packets: exact goal, bounded files, predecessor interface, negative cases, tests and CI routing. Do not assume proposed CLI names are agreed; request missing product decisions through the Owner rather than inventing them.
- Collect exact-SHA PRs, real checks and handoffs. Send reviewable candidates to review worker acting under the Owner's maintainer delegation for actual review and, after required checks, authorized PR merge. Do not claim independent review, green tests, a merged PR, native execution or release merely because a worker reports it.
- Keep max five workers active, track blockers, avoid unnecessary waiting/retries, and transition/claim cards using the plan tool and normal concurrency-safe direct-main workflow. No release or tag is authorized.

## Acceptance

- Five audit slices and all implementation cards are coordinated against accepted prerequisites with no unowned overlapping writes.
- `t-20261114-r28-cli2-final-acceptance` receives a complete, evidence-backed handoff; all checks and mandatory CI test routing are either genuinely proven or reported as blockers.
- The existing v0.4.28 umbrella stays blocked until the final acceptance card is actually complete.

## Handoff
## Handoff

Active PO coordination resumed 2026-11-30. Current independent work includes 0428-322 / PR #1906 and the read-only 0428-351 / PR #1901 diagnosis. Preserve their separate claims and file scopes; dispatch further Ready work only after each card has an exact scope and published claim. Five-worker ceiling and all prerequisite gates remain in force.

## Perses coordination expansion (2026-11-14)

The same single coordinator schedules the Perses cards and CLI cards under one global limit of five workers. Use the v0.4.28 release ordering, preserve the provider-contract and real-signal prerequisites, and do not assign overlapping Core registries, gateway or CI files concurrently. Perses native proof follows all required datasource, dashboard, auth and alert tasks.

## Parallel planning boundary — 2026-11-14

This bounded audit/coordination may proceed while v0.4.27 remains unreleased. Preserve active work and file ownership. Implementation tasks may proceed when their actual technical prerequisites are accepted; coordinate shared files and preserve active work. Release stages retain their own prerequisites.

karte haelt den vertrag der CLI2-familie; der zustand der kette steht auf 0428-057 (#1615).


## Coordinator status reconciliation — 2026-11-30

This PO-owned umbrella is parked as a coordination handoff while its specific candidate cards carry the active/review states. Next trigger is the CLI final-acceptance dossier after its open review and merge gates. This status does not pause independent Ready work.


2026-12-02 PO-Hold: Die Karte bleibt Coordinator-Koordination ohne Worker-Write-Set; keine Dispatch-Eligible-Aufgabe.

## Preserved dependency record

PO coordination umbrella has no independent worker scope. Resume after CLI final-acceptance card 0428-071 is accepted and a new coordination action is needed.
