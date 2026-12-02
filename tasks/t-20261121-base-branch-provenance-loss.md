---
id: t-20261121-base-branch-provenance-loss
card_number: 0428-221
card_short_title: Require PR merge evidence
type: bug
areas: [cli, ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Close the specific accepted-without-merge and stale-base guard gap demonstrated by PR #1726. Planning must require a verifiable…"
kanban_title: 0428-221 · Require PR merge evidence
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor-plan#299"]
sources: []
blocker: ""
wait_reason: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/pull/299", "https://github.com/mcpdev80/baseharbor/actions/runs/46907463711", "https://github.com/mcpdev80/baseharbor-plan/actions/runs/46944229775", "https://github.com/mcpdev80/baseharbor-plan/commit/b0d9b272eb634c7de4cc1771a939f86dc256a17a"]
created: "2026-11-21T09:35:37Z"
updated: "2026-12-02T19:04:27Z"
resolution: accepted
active_pr: 299
head_sha: df40090cbc302f804a44d7eae56ac5cf06264820
kanban_scope: [scripts/plan.py, scripts/tests/test_plan.py, scripts/witness.py, migration/witness/records.json, evidence/handoff-2026-12-02/w618/guard-scope-decision-3076.md]
kanban_acceptance: [Require a verified merge of the previously reviewed PR head for new acceptance., Report base ancestry for current open PRs., "Cover missing, unmerged, mismatched and valid witnesses with focused regressions."]
kanban_repository: mcpdev80/baseharbor-plan
merge_heads: ["mcpdev80/baseharbor-plan#299@df40090cbc302f804a44d7eae56ac5cf06264820"]
---

- [x] t-20261121-base-branch-provenance-loss · Require PR merge evidence #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor-plan#299](https://github.com/mcpdev80/baseharbor-plan/pull/299)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/pull/299), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46907463711), [proof 3](https://github.com/mcpdev80/baseharbor-plan/actions/runs/46944229775), [proof 4](https://github.com/mcpdev80/baseharbor-plan/commit/b0d9b272eb634c7de4cc1771a939f86dc256a17a)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor-plan#299](https://github.com/mcpdev80/baseharbor-plan/pull/299)  
**Source:** 
<!-- /generated:links -->

## Goal

Close the specific accepted-without-merge and stale-base guard gap demonstrated by PR #1726. Planning must require a verifiable merge witness before accepting a PR-linked task and expose open PRs whose base is no longer reachable from `develop` or a live lane.

## Current evidence (2026-12-02)

GitHub PR #1726 is closed, not merged, and based on `develop`; its head is `e45430f2f1b7a76ee3743919a4559a4e1d1ff6c4`. Task 0428-204 remains closed/accepted and 0428-198 remains closed/superseded. Existing hunt evidence documents the missing product delta and stale-base failure. This card adds planning safeguards and reports the exact record disposition to Luna; no historical worker re-audit is in scope.

## Acceptance

1. Enforce an inspectable remote merge witness at the transition of a PR-linked task into accepted/closed. Missing, closed-unmerged, or mismatched PR/head evidence must reject that transition; an existing `review` task with an open PR is pending work, not an acceptance failure.
2. Add a machine-readable report for each open PR showing whether its base head is descended from current `develop` or a live base lane; stale/deleted base ancestry must be explicit, but the report alone must not reject an unaccepted review task.
3. Add focused regression cases for review/open pending, accepted without a witness, accepted with an unmerged witness, accepted with a valid merged witness, and stale-base reporting. Luna records the exact 0428-204 disposition in that card; no broad historical re-audit or witness backfill.
4. Keep evidence limited to the exact PR/card records above; no product branch or PR recovery is part of this card.

## Scope

- Owned files or areas: `scripts/plan.py`, `scripts/tests/test_plan.py`, `scripts/witness.py`, `migration/witness/records.json`, `evidence/handoff-2026-12-02/w618/guard-scope-decision-3076.md`.
- In scope: implement and test the planning validation/reporting behavior in the `baseharbor-plan` repository; use the live PR/card records above as the reproduction fixture and provide the record disposition to Luna.
- Out of scope: edits to other task notes, product code or PR branches, `.github/**`, product-repository `scripts/**`, merge/close actions, and broad historical audits. If hosted workflow changes are necessary, report the exact owner-scope delta.

## PO disposition — latest base reconciliation — 2026-12-02

PR #299 is open at exact head `66f3f3161ac4cba8fe62e36165e9aabf28c15c0d`; Hosted `Plan · validate` run 46907463711 succeeded on that head. Its current base is older than published `baseharbor-plan/main` at `642c67253ce2120f0318b85e615960763378b8bc` (compare: diverged, 5 commits ahead and 76 behind). Do not accept this stale-base candidate. Reopen the same task and PR for a normal `git merge origin/main` in the preserved isolated worktree, then rerun the required Hosted validation on the resulting exact head. No force-push, cherry-pick, witness backfill, or additional historical audit.

The PO expands the task's machine-readable witness deliverable to its purpose-bound support files `scripts/witness.py` and `migration/witness/records.json`; the redacted scope rationale remains in the listed handoff evidence file. These support the existing acceptance criteria and do not authorize unrelated CI or repository changes.

## Verification

Use the existing Plan validator and test entry points. Exercise positive and negative fixture cases; for live facts, record exact PR number, current head/base, merged state, and ancestry result. No product CI or release matrix is required for this Plan-repository change.

## Handoff

No implementation, PR, merge or acceptance claimed. Owner instruction on 2026-12-02 selected this candidate for reserve preparation and authorized reactivation after live claim/dependency checks. The prior ghost-owner hold is cleared; no live 0428-221 owner exists and `depends_on` is empty.

2026-12-02 Luna disposition: continue existing PR #299 on a fresh isolated worktree; preserve the fail-closed witness guard, but scope validation to the acceptance/closure transition and do not reject all legacy review/open PR records. Add the missing focused regression tests in scripts/tests/test_plan.py. Plan CI is currently red (40 missing witnesses) because #299 currently applies the guard to all review cards. No witness backfill, no broad history audit, no CI rerun requested by this disposition.

2026-12-02 PO clarification: candidate is baseharbor-plan PR #299 at `5f0c22be670886cc2357b65e1e76583113398af1`. Its Hosted Plan validation has 40 missing-witness errors because every extant `review` task is treated as an acceptance failure. Preserve the fail-closed acceptance gate, narrow it to the acceptance/closure transition, and add the missing focused regression tests in this same PR. Do not populate witnesses for the 40 open/review records. Exact live facts for 0428-204: product PR #1726 is closed without merge at `e45430f2f1b7a76ee3743919a4559a4e1d1ff6c4`; Luna reopened 0428-204 as blocked pending reconciliation against merged PR #1615.

2026-12-02 dispatcher compatibility: baseharbor-plan PR #299 is kept as an Evidence URL because the queue index only resolves product-repository PR references. This is the existing candidate for this task, not a new PR or a second implementation. The PR URL remains explicit here while the machine-readable `prs` field is temporarily empty; restore it after the queue can resolve cross-repository PRs or the Plan PR is merged.

## vNext pilot handoff (2026-12-02)

Existing Plan PR #299 was updated without force to `1c19fc833f06a41ef80869a6bc788f581eb1c496`. The worker candidate keeps the existing Plan validation workflow. Its 81 local Plan tests passed, including the cases for changing the reviewed head or removing the PR during acceptance. Hosted validation and independent review of this head are pending. Merge and closure require the Quality route.

The current review candidate is `82ab8e37e8e58e33706daa6447deb1e0fccc2d39`. Its 82 local Plan tests passed, including a card rename combined with a release change during acceptance. No merge or release is claimed.

Hosted Plan validation passed on `df40090cbc302f804a44d7eae56ac5cf06264820` in run 46944229775. Independent Quality review confirmed the two-line fixture context repair on this head. Only task metadata has changed on main since the candidate base. Integration awaits Luna Quality; the card remains open.
