---
id: t-20261121-stale-pr-hop-and-baserefs
card_number: 0428-216
card_short_title: PR base audit
type: task
areas: [ci, coordination]
release: v0.4.28
version: ""
parent: ""
owner: "Maintainer"
kanban_status: review
kanban_lane: review
kanban_summary: Produce a current read-only evidence inventory of open BaseHarbor PRs associated with v0.4.28 cards so stale base refs and…
kanban_title: 0428-216 · PR base audit
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor-plan#197, mcpdev80/baseharbor-plan#198]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/pull/197", "https://github.com/mcpdev80/baseharbor-plan/pull/198", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-12-02/stale-pr-hop-and-baserefs/round-2.md"]
kanban_repository: mcpdev80/baseharbor-plan
kanban_scope: [evidence/r28-welle4-2026-12-02/stale-pr-hop-and-baserefs/round-2.md]
kanban_acceptance: ["Use the latest fetched origin/develop SHA and enumerate every open, non-draft BaseHarbor PR mapped to a v0.4.28 card. Record PR, card, live owner/session evidence, head SHA, base ref, ancestry against the recorded develop SHA, declared stack relationship, and disposition.", Use read-only GitHub queries and git merge-base --is-ancestor; include the exact commands and current-head evidence in the report., "Identify stale or non-descendant candidates and explain whether each is active, Owner-held, correctly stacked, or otherwise not actionable. Do not edit PR metadata or branches.", Publish the evidence file on Plan main after python3 scripts/plan.py render and python3 scripts/plan.py check pass. No product CI is required because the task is read-only planning evidence.]
active_pr: ""
head_sha: ""
---

- [ ] t-20261121-stale-pr-hop-and-baserefs · 0428-216 current PR-base audit for v0.4.28 cards #task #release/v0-4-28 #status/review #view/review #area/ci #area/coordination #kind/task
    <!-- generated:card -->
    **Owner:** Maintainer · **Priority:** normal  
    **PR:** [baseharbor-plan#197](https://github.com/mcpdev80/baseharbor-plan/pull/197), [baseharbor-plan#198](https://github.com/mcpdev80/baseharbor-plan/pull/198)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/pull/197), [proof 2](https://github.com/mcpdev80/baseharbor-plan/pull/198), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-12-02/stale-pr-hop-and-baserefs/round-2.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Maintainer  
**Priority:** normal  
**PRs:** [baseharbor-plan#197](https://github.com/mcpdev80/baseharbor-plan/pull/197), [baseharbor-plan#198](https://github.com/mcpdev80/baseharbor-plan/pull/198)  
**Source:** 
<!-- /generated:links -->

## Goal

Produce a current read-only evidence inventory of open BaseHarbor PRs associated with v0.4.28 cards so stale base refs and ancestry are visible before any PR action.

## Why

H-V25 measured all 30 open PRs with patch-ids (akte
`evidence/bug-hunt-2026-11-21/duplicate-superseded-desk/round-1.md`): **no duplicate exists**, but twelve non-draft PRs of
our cards are not descendants of current develop, and five PRs have a base ref that is not develop
(`#1730` -> `lane-0428-143-verify-none`, `#1684` -> `perses-tmpfs-mountpoint-wt`, `#1665` ->
`lane-0428-083-datasources-r2`, `#1625`/`#1623` -> `cli2-identity-secrets-head`). Two of the five are correct stacking
(§3.3.8), the others are leftovers. The desk's sentence "1732/1734 unrelated content" is corrected here: both PRs add the
same `ExistingTLSMaterial`/`client-cert` fixture material (#1734 supersedes #1732, which is closed).

## Scope

- Read-only inventory of open, non-draft BaseHarbor PRs mapped to v0.4.28 cards.
- The only write is `evidence/r28-welle4-2026-12-02/stale-pr-hop-and-baserefs/round-2.md` in baseharbor-plan.
- No branch updates, force-pushes, PR base edits, merges, closures, or product-file changes.

## Acceptance criteria

1. Record the exact fetched `develop` SHA and a table with `PR | card | owner/session | head SHA | base ref | ancestor(develop)? | declared stack | disposition`.
2. Cover every open, non-draft PR mapped to a v0.4.28 task; use read-only GitHub queries and `git merge-base --is-ancestor`, recording exact commands.
3. Classify each non-descendant or non-develop base as active, Owner-held, correctly stacked, stale, or unresolved, with evidence for the classification.
4. Commit the evidence on Plan `main` after `python3 scripts/plan.py render` and `python3 scripts/plan.py check` pass.

## Test binding

| Attribute | Value |
| --- | --- |
| Required check(s) | `python3 scripts/plan.py render` and `python3 scripts/plan.py check` |
| Test identifier | `0428-216` |
| Route | Planning-only evidence; no product PR is modified |

## Stop and report

If a hop would require touching a file an Owner rail owns, stop at that PR, record it in the table, continue with the next.

## Handoff

Evidence: `evidence/r28-welle4-2026-11-21/stale-pr-hop-and-baserefs/round-1.md`. No product commit by this card is
expected; if one appears, the card was exceeded.

Round 2 census published 2026-12-02: `evidence/r28-welle4-2026-12-02/stale-pr-hop-and-baserefs/round-2.md`. 30 open
non-draft BaseHarbor PRs censused against develop `df7b974c0a3c4dc67d7595465f27bc710509acb8`: 7 descendants, 23 active
unmerged lanes with correct base refs (develop), and one Owner-scope `main`-base guard PR (#1909). No stale hop remains
actionable; all hops/base-edits are superseded by the Owner disposition 2026-12-02. Read-only; no product commit. This
card is complete pending Maintainer acceptance.

COMMISSIONED from hunt H-V25: metadata + hop sweep over our own PRs, hard-bounded to PRs whose card has no live session (no force-push under a working lane).

## Status reconciliation history (2026-11-27)

Prior wait reason retained verbatim: `w390 END_DONE: corrected census is 17 open PRs; 11 are not descendants of develop (9 BaseHarbor, 2 Demo), all merge-clean. #1819 is superseded by #1820; #1650 remains owner-held. Required hop actions are outstanding and the hop-plan evidence is not yet published/reviewed under the Plan write-freeze. Coordinator must sequence the authorized hops.`


2026-12-02 Disposition: Kein Worker-Dispatch, bis der Multi-PR-Auftrag auf normale forward-only Develop-Merges und konkrete PR-Scopes begrenzt ist; der dokumentierte Force-Push-Pfad widerspricht der geltenden Coordinator-Regel.

2026-12-02 Worker (0428-216): read-only census implemented and published on Plan main; plan.py render + check pass. Census of 30 open PRs done, no hop performed. Awaiting Maintainer acceptance.

## Owner disposition — 2026-12-02

The Owner reactivated this card for the read-only census above. This supersedes the older force-push and PR-base-edit permissions and the 2026-12-02 no-dispatch note. No PR or branch mutation is authorized by this card; any later action requires a separately scoped task.


## Planning reconciliation — 2026-12-02

The completed 30-PR census is published and ready for independent review. The card is in Review pending Maintainer acceptance of the evidence. The Owner's current disposition supersedes older force-push and PR-base-edit permissions; no branch or PR mutation is authorized.
