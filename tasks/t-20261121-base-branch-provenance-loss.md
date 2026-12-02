---
id: t-20261121-base-branch-provenance-loss
card_number: "0428-221"
card_short_title: "Require PR merge evidence"
type: bug
areas: [cli, ci]
release: "v0.4.28"
version: ""
parent: ""
owner: w618-0428-221-221guardfix
kanban_status: active
kanban_lane: active
kanban_summary: "Close the specific accepted-without-merge and stale-base guard gap demonstrated by PR #1726. Planning must require a verifiable…"
kanban_title: 0428-221 · Require PR merge evidence
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/pull/299"]
created: "2026-11-21T09:35:37Z"
updated: "2026-12-02T07:40:16Z"
resolution: ""

---

- [ ] t-20261121-base-branch-provenance-loss · Require PR merge evidence #task #release/v0-4-28 #status/active #view/active #area/ci #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** w618-0428-221-221guardfix · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/pull/299)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w618-0428-221-221guardfix  
**Priority:** high  
**PRs:** none  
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

- Owned files or areas: `scripts/plan.py`, `scripts/tests/test_plan.py`.
- In scope: implement and test the planning validation/reporting behavior in the `baseharbor-plan` repository; use the live PR/card records above as the reproduction fixture and provide the record disposition to Luna.
- Out of scope: edits to other task notes, product code or PR branches, `.github/**`, product-repository `scripts/**`, merge/close actions, and broad historical audits. If hosted workflow changes are necessary, report the exact owner-scope delta.

## Verification

Use the existing Plan validator and test entry points. Exercise positive and negative fixture cases; for live facts, record exact PR number, current head/base, merged state, and ancestry result. No product CI or release matrix is required for this Plan-repository change.

## Handoff

No implementation, PR, merge or acceptance claimed. Owner instruction on 2026-12-02 selected this candidate for reserve preparation and authorized reactivation after live claim/dependency checks. The prior ghost-owner hold is cleared; no live 0428-221 owner exists and `depends_on` is empty.

2026-12-02 Luna disposition: continue existing PR #299 on a fresh isolated worktree; preserve the fail-closed witness guard, but scope validation to the acceptance/closure transition and do not reject all legacy review/open PR records. Add the missing focused regression tests in scripts/tests/test_plan.py. Plan CI is currently red (40 missing witnesses) because #299 currently applies the guard to all review cards. No witness backfill, no broad history audit, no CI rerun requested by this disposition.

2026-12-02 PO clarification: candidate is baseharbor-plan PR #299 at `5f0c22be670886cc2357b65e1e76583113398af1`. Its Hosted Plan validation has 40 missing-witness errors because every extant `review` task is treated as an acceptance failure. Preserve the fail-closed acceptance gate, narrow it to the acceptance/closure transition, and add the missing focused regression tests in this same PR. Do not populate witnesses for the 40 open/review records. Exact live facts for 0428-204: product PR #1726 is closed without merge at `e45430f2f1b7a76ee3743919a4559a4e1d1ff6c4`; Luna reopened 0428-204 as blocked pending reconciliation against merged PR #1615.

2026-12-02 dispatcher compatibility: baseharbor-plan PR #299 is kept as an Evidence URL because the queue index only resolves product-repository PR references. This is the existing candidate for this task, not a new PR or a second implementation. The PR URL remains explicit here while the machine-readable `prs` field is temporarily empty; restore it after the queue can resolve cross-repository PRs or the Plan PR is merged.
