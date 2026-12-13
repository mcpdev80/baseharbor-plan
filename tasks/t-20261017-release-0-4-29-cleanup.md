---
id: t-20261017-release-0-4-29-cleanup
card_number: "0429-010"
card_short_title: "reconcile old PRs, tasks and"
type: maintenance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: cleanup
parent: v0.4.29
owner: ""
kanban_lane: queued
kanban_summary: Reconcile previous-release leftovers before new development.
kanban_status: planned
kanban_title: "0429-010 · reconcile old PRs, tasks and"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-29-cleanup · v0.4.29 · Release start: reconcile old PRs, tasks and branches #task #release/v0-4-29 #status/planned #view/queued #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Later release** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** queued  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Reconcile previous-release leftovers before new development.

## Scope and acceptance

- Inventory current remote PRs, task claims, branches, release evidence and relevant CI across BaseHarbor, Demo and Plan, as applicable.
- Preserve existing read-only Console and Node Connector reports as historical evidence. Exclude both archived repositories from active cleanup and release blockers.
- Close or supersede obsolete PRs/tasks only with an integration or explicit-obsolescence reference. Preserve genuinely active/future work and owner claims; no blanket deletion of unmerged code.
- Delete incorporated temporary branches. Preserve maintained tracks, immutable tags, approval/candidate refs and evidence still needed by release verifiers; apply existing artifact-GC retention rules.
- Publish a concise kept/removed/deferred inventory with reasons on planning main. No product changes, release or task acceptance is implied by cleanup.

## Required checks

Inspect actual remote state; verify required changes are incorporated before deletion. No runtime journey or full matrix for housekeeping.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#cleanup). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Reconcile active ownership and existing PR/worktree bindings first. Do not close an independent ready increment because another track is waiting. Cleanup is not product acceptance. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.
