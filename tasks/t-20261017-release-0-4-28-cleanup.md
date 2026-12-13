---
id: t-20261017-release-0-4-28-cleanup
card_number: 0428-002
card_short_title: "reconcile old PRs, tasks and"
type: maintenance
areas: [release]
release: v0.4.28
version: v0.4.28
release_stage: cleanup
parent: v0.4.28
owner: ""
kanban_lane: review
kanban_summary: Reconcile previous-release leftovers before new development.
kanban_status: review
kanban_title: "0428-002 · reconcile old PRs, tasks and"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-plan#393"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/commit/2ab26e5f", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/0428-002/release-cleanup-inventory-2026-12-13.md"]
early: true
---

- [ ] t-20261017-release-0-4-28-cleanup · v0.4.28 · Release start: reconcile old PRs, tasks and branches #task #release/v0-4-28 #status/review #view/review #area/release #kind/maintenance
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor-plan#393](https://github.com/mcpdev80/baseharbor-plan/pull/393)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/commit/2ab26e5f), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/0428-002/release-cleanup-inventory-2026-12-13.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-28-updates](t-20261017-release-0-4-28-updates.md)  
**Priority:** high  
**PRs:** [baseharbor-plan#393](https://github.com/mcpdev80/baseharbor-plan/pull/393)  
**Source:** 
<!-- /generated:links -->

## Goal

Reconcile previous-release leftovers before new development.

## Scope and acceptance

- Read current remote PRs, task claims, branches, release evidence and running CI across BaseHarbor, Demo and this plan repository; archived Console and Node Connector are excluded.
- Close or supersede obsolete PRs/tasks only with an integration or explicit-obsolescence reference. Preserve genuinely active/future work and owner claims; no blanket deletion of unmerged code.
- Delete incorporated temporary branches. Preserve maintained tracks, immutable tags, approval/candidate refs and evidence still needed by release verifiers; apply existing artifact-GC retention rules.
- Publish a concise kept/removed/deferred inventory with reasons on planning main. No product changes, release or task acceptance is implied by cleanup.

## Required checks

Inspect actual remote state; verify required changes are incorporated before deletion. No runtime journey or full matrix for housekeeping.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#cleanup). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Owner sequencing decision — 2026-11-14

At the time, v0.4.27 was unreleased and previous-release cleanup had to wait for its verification. The specifically authorized read-only v0.4.28 audits and coordination could proceed in parallel.

## Current sequencing decision

The previously accepted cleanup inventory (plan commit 2ab26e5f) is delivered. Cleanup may proceed while [0427-010 verification](t-20261017-release-0-4-27-verify.md) awaits accepted evidence for the v0.4.28 runtime image correction. Preserve the published v0.4.27 tag and the artifacts and evidence needed for verification. [0428-006 update intake](t-20261017-release-0-4-28-updates.md) still requires accepted cleanup.

## Handoff — execution 2026-12-13

Status: ready → **review** (awaiting Maintainer `accepted` with evidence; card 0428-002 remains a maintenance cleanup, no product/release/task acceptance is implied).

Executed against the card acceptance criteria using the read-only inventory already in this workspace as context:

- **PR reconciliation.** Live `gh pr list` (2026-12-13): 9 open baseharbor PRs, 0 demo, 0 plan. No open PR was obsolete — none was closed. The 9 baseharbor PRs (#2008, #2003, #1999, #1978, #1969 draft, #1968, #1963, #1880, #1818) are genuine current work and were preserved. Baseheads refreshed (baseharbor develop moved b5c6d056→c1818fae).
- **Branch reconciliation.** Fail-closed incorporation rule (ancestor of `main`/`develop` OR head of a GitHub-merged PR, and none of the protection rules applied). **23 heads deleted**, each verified 404 after deletion. Deletion used `gh api …/git/refs/heads/{name}`; note the GitHub delete-ref endpoint documents no `expected_sha` precondition and returns 204, so safety came from pre-deletion classification plus post-deletion 404 verification, not an API precondition. baseharbor 268→265, demo 163→157, plan 126→113 (−14 this cleanup, −1 external `plan/0428-431-review-evidence` after PR #334 merged, +1 new PR branch). Deletion log with real merge witnesses in `evidence/0428-002/deletion-log.tsv`.
- **Retention/evidence disclosures.** `w341-evidence` (name ends in `-evidence`; not matched by the leading-segment retention rule, fully incorporated, no evidence file references its head) and `w256-prhopverify`/`w275-0428-251-runaudit-akte` (head SHAs appear as historical commit records in pre-existing plan evidence; content preserved in `main`) are disclosed in the inventory so the cleanup is auditable.
- **Deferred (not deleted).** 21 baseharbor + 110 plan heads are not verifiably incorporated; per "no blanket deletion of unmerged code" they are held for a follow-up pass. No unmerged code was deleted.
- **Preserved.** Protected bases, `release/*` tracks, immutable tags, open PR heads, live/Orca worktree branches, evidence SHA references, and the published v0.4.28 evidence / 0427-010 decoupling disposition (Plan PR #391 @ f81ae290).
- **Published.** Reconciliation inventory with keep/removed/defer reasons and reasons on planning main: `evidence/0428-002/release-cleanup-inventory-2026-12-13.md`.

Acceptance (card Move to Review) is met: remote PRs reconciled, incorporated temporary branches removed with verified merge state, keep/deferred inventory published. Acceptance (`accepted`) with final evidence review remains the Maintainer's per AGENTS.md.
