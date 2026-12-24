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
kanban_lane: closed
kanban_summary: Reconcile previous-release leftovers before new development.
kanban_status: closed
kanban_title: "0429-010 · reconcile old PRs, tasks and"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-cleanup-2026-12-18/0429-010-cleanup-inventory.md", "https://github.com/mcpdev80/baseharbor-plan/commit/d8d6a78b6df73665c129a92e1ed9f9338ae99c2d", "https://github.com/mcpdev80/baseharbor-plan/actions/runs/51455838532"]
---

- [x] t-20261017-release-0-4-29-cleanup · v0.4.29 · Release start: reconcile old PRs, tasks and branches #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-cleanup-2026-12-18/0429-010-cleanup-inventory.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/commit/d8d6a78b6df73665c129a92e1ed9f9338ae99c2d), [proof 3](https://github.com/mcpdev80/baseharbor-plan/actions/runs/51455838532)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-caddy-image-pin](t-20261224-caddy-image-pin.md), [t-20261224-docs-dependencies-update](t-20261224-docs-dependencies-update.md), [t-20261224-github-actions-sha-pin](t-20261224-github-actions-sha-pin.md), [t-20261224-go-modules-minor-update](t-20261224-go-modules-minor-update.md), [t-20261224-go-toolchain-127](t-20261224-go-toolchain-127.md), [t-20261224-keycloak-image-pin](t-20261224-keycloak-image-pin.md), [t-20261224-observability-image-pins](t-20261224-observability-image-pins.md), [t-20261224-renovate-json-ecosystem-split](t-20261224-renovate-json-ecosystem-split.md), [t-20261224-seaweedfs-image-pin](t-20261224-seaweedfs-image-pin.md)  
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

Inventory and the expressly authorized deletion step are delivered; the card remains Ready for reconciliation of the outstanding evidence and disposition. See [cleanup inventory](../evidence/r29-cleanup-2026-12-18/0429-010-cleanup-inventory.md) and its verified publication on planning main at `d8d6a78b6df73665c129a92e1ed9f9338ae99c2d` (Plan · validate passed).

- 2026-12-23: 91 incorporated temporary Demo refs deleted after rechecking exact GitHub heads, merge receipts, branch protection, active PRs and Orca ownership. Readback: 182 → 91, no unintended deletion.
- 2026-12-24: the previous active product PR #2219 is now merged at `0e8e1d7896017f2761071ae6151d2cfa7e88d2d1`; its card 0429-031 is accepted and its Orca worktree is absent. New PR #2221 is current release qualification work, not an obsolete PR; preserve it.
- Remaining references are retained or deferred for documented reasons. Additional direct-ancestry screening identified 16 BaseHarbor heads and one Demo head older than seven days, plus 96 recent Plan heads. These have not been approved for deletion; check current ownership, protection and retained evidence before a disposition. No blanket deletion. Archive exclusions and the 014 prerequisite remain unchanged.

This is the actual handoff for the same maintenance card, not product or release acceptance. Do not duplicate the deletion or infer that any deferred ref may be removed.
