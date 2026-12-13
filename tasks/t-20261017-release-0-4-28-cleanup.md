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
kanban_lane: closed
kanban_summary: Reconcile previous-release leftovers before new development.
kanban_status: closed
kanban_title: "0428-002 · reconcile old PRs, tasks and"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-plan#393"]
merge_heads: ["mcpdev80/baseharbor-plan#393@663e3e74aa321c35c70290ff31d6d88dc8d560e2"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/commit/2ab26e5f", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/0428-002/release-cleanup-inventory-2026-12-13.md", "https://github.com/mcpdev80/baseharbor-plan/pull/393", "https://github.com/mcpdev80/baseharbor-plan/commit/f2251309ab77a0850dca815b97f0e2b89951d69a", "https://github.com/mcpdev80/baseharbor-plan/actions/runs/49119141728"]
early: true
---

- [x] t-20261017-release-0-4-28-cleanup · v0.4.28 · Release start: reconcile old PRs, tasks and branches #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor-plan#393](https://github.com/mcpdev80/baseharbor-plan/pull/393)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/commit/2ab26e5f), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/0428-002/release-cleanup-inventory-2026-12-13.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/pull/393), [proof 4](https://github.com/mcpdev80/baseharbor-plan/commit/f2251309ab77a0850dca815b97f0e2b89951d69a), [proof 5](https://github.com/mcpdev80/baseharbor-plan/actions/runs/49119141728)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-28-updates](t-20261017-release-0-4-28-updates.md)  
**Owner:** unassigned  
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

- **PR reconciliation.** Frozen snapshot (2026-12-13T13:08:06Z): 11 open baseharbor PRs (#2008, #2003, #1999, #1978, #1969 draft, #1968, #1963, #1880, #1818, #2010, #2011), 0 demo, 1 plan (this PR #393). Execution-time count before this PR existed was 9/0/0. No open PR was obsolete — none was closed; all are genuine current work and preserved. Baseheads refreshed (baseharbor develop moved b5c6d056→c1818fae).
- **Branch reconciliation (frozen snapshot 2026-12-13T13:08:06Z).** Fail-closed incorporation rule (ancestor of a pinned base OR head OID of a GitHub-merged PR, and none of the protection rules applied). **23 heads deleted**; pre-delete OID classification (unchanged OIDs re-verified, merge witnesses in `evidence/0428-002/deletion-log.tsv`) is the decision basis; the post-delete 404s prove only ref-name absence, because GitHub delete-ref is unconditional with no `expected_sha` precondition (204 response). Count equations from the frozen snapshot: baseharbor 268 − 3 (cleanup) − 2 (external) + 4 (new open-PR heads) = 267; demo 163 − 6 = 157; plan 126 − 14 (cleanup) − 1 (external `plan/0428-431-review-evidence`, PR #334 merged) + 2 (new) = 113. Snapshot named lists and merged-PR head sets in `evidence/0428-002/snapshot-2026-12-13T130806Z/`.
- **Retention/evidence disclosures.** `w341-evidence` (name ends in `-evidence`; not matched by the leading-segment retention rule, fully incorporated, no evidence file references its head) and `w256-prhopverify`/`w275-0428-251-runaudit-akte` (head OIDs appear as historical commit records in pre-existing plan evidence; content preserved in `main`) are disclosed in the inventory so the cleanup is auditable.
- **Retained (not deleted).** Unincorporated heads are all retained: 248 baseharbor, 31 demo (named list incl. the historical v0.4.14–v0.4.19 refs and recent `lane-0428-*`/`w*` heads), 111 plan; plus the merged-PR-incorporated heads (102 demo, 1 plan: `w253-demo170179-census` = merged PR #57 head under branch name `w253-demo170179-census-pr`) kept as evidence/owner refs. Per "no blanket deletion of unmerged code" none is deleted without a confirmed incorporation or obsolescence reference. No further refs were deleted during reconciliation.
- **Preserved.** Protected bases, `release/*` tracks, immutable tags, open PR heads, live worker-worktree branches, evidence SHA references, and the published v0.4.28 evidence / 0427-010 decoupling disposition (Plan PR #391 @ f81ae290).
- **Published.** Reconciliation inventory with keep/removed/defer counts and reasons on planning main: `evidence/0428-002/release-cleanup-inventory-2026-12-13.md`.

Acceptance (card Move to Review) is met: remote PRs reconciled, incorporated temporary branches removed with verified merge state, keep/deferred inventory published. Acceptance (`accepted`) with final evidence review remains the Maintainer's per AGENTS.md.

## Acceptance — 2026-12-13

- Independent Reviewer approved [mcpdev80/baseharbor-plan#393](https://github.com/mcpdev80/baseharbor-plan/pull/393) at exact head `663e3e74aa321c35c70290ff31d6d88dc8d560e2` with green required check `Plan · validate` ([run 49119141728](https://github.com/mcpdev80/baseharbor-plan/actions/runs/49119141728)).
- Merged normally to `main` on `2026-12-13T14:12:41Z` at merge commit [`f2251309ab77a0850dca815b97f0e2b89951d69a`](https://github.com/mcpdev80/baseharbor-plan/commit/f2251309ab77a0850dca815b97f0e2b89951d69a) (recorded in `migration/witness/records.json`).
- Card `0428-002` is closed/accepted with the published cleanup inventory (`evidence/0428-002/release-cleanup-inventory-2026-12-13.md`) and frozen snapshot (`evidence/0428-002/snapshot-2026-12-13T130806Z/`). No product change, release acceptance, or other task acceptance is implied.
