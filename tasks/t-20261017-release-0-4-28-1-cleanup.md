---
id: t-20261017-release-0-4-28-1-cleanup
type: maintenance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: cleanup
parent: v0.4.28.1
owner: ""
priority: high
depends_on: []
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
kanban_status: closed
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28", "https://github.com/mcpdev80/baseharbor/pull/2074", "https://github.com/mcpdev80/baseharbor/pull/2107"]
---

- [x] t-20261017-release-0-4-28-1-cleanup · v0.4.28.1 · Release start: reconcile old PRs, tasks and branches #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28), [proof 2](https://github.com/mcpdev80/baseharbor/pull/2074), [proof 3](https://github.com/mcpdev80/baseharbor/pull/2107)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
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
- Close or supersede obsolete PRs/tasks only with an integration or explicit-obsolescence reference. Preserve genuinely active/future product work; no blanket deletion of unmerged code.
- Delete incorporated temporary branches. Preserve maintained tracks, immutable tags, approval/candidate refs and evidence still needed by release verifiers; apply existing artifact-GC retention rules.
- Publish a concise kept/removed/deferred inventory with reasons on planning main. No product changes, release or task acceptance is implied by cleanup.

## Required checks

Inspect actual remote state; verify required changes are incorporated before deletion. No runtime journey or full matrix for housekeeping.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#cleanup). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. Apply the canonical lifecycle to v0.4.28.1, preserving existing release and security rules.

- 2026-12-16: Reconciled the active Core, Demo and Plan repositories. Core's [v0.4.28 published tag](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28) still resolves to `7989ba873438814bcd0d9e541be00ff730cab9ef`. Its [post-publication recovery](https://github.com/mcpdev80/baseharbor/pull/2074) is the only Main advance. Merged inspection originals and the shared branch are absent as live temporary refs and their tested commits are reachable through [#2107](https://github.com/mcpdev80/baseharbor/pull/2107). The superseded [#2090](https://github.com/mcpdev80/baseharbor/pull/2090) is closed. Core [#1818](https://github.com/mcpdev80/baseharbor/pull/1818), [#1968](https://github.com/mcpdev80/baseharbor/pull/1968) and [#2019](https://github.com/mcpdev80/baseharbor/pull/2019) remain future develop work. Retained the protected branches, prior tag, candidate and historical evidence refs. Remaining open hotfix work is on its current scoped cards and active integration PRs.
