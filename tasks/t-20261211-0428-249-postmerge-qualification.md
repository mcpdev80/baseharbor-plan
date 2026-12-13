---
id: t-20261211-0428-249-postmerge-qualification
card_number: "0428-432"
card_short_title: "post-merge qualification"
type: review
areas: [ci, testing]
release: backlog
version: ""
parent: backlog
owner: ""
kanban_owner_hold: true
kanban_status: backlog
kanban_lane: backlog
kanban_summary: "Determine whether the merged 0428-249 implementation can satisfy its original exact-head qualification on the final #1812…"
kanban_title: 0428-432 · post-merge qualification
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1812, mcpdev80/baseharbor#1837]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: [https://github.com/mcpdev80/baseharbor/pull/1812, https://github.com/mcpdev80/baseharbor/commit/050379070fe8bebccbad4a3528e2b2e7078a7742, https://github.com/mcpdev80/baseharbor/pull/1837, https://github.com/mcpdev80/baseharbor/commit/f7540e591609e0db6453e9b690fbb5d6686448a2, https://github.com/mcpdev80/baseharbor/actions/runs/47239510691]
kanban_scope: []
kanban_acceptance: []
kanban_followup_needed: ""
---

- [ ] t-20261211-0428-249-postmerge-qualification · 0428-249: qualify merged runtime image fix #task #release/backlog #status/backlog #view/backlog #area/ci #area/testing #kind/review
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1812](https://github.com/mcpdev80/baseharbor/pull/1812), [baseharbor#1837](https://github.com/mcpdev80/baseharbor/pull/1837)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1812), [proof 2](https://github.com/mcpdev80/baseharbor/commit/050379070fe8bebccbad4a3528e2b2e7078a7742), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1837), [proof 4](https://github.com/mcpdev80/baseharbor/commit/f7540e591609e0db6453e9b690fbb5d6686448a2), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47239510691)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** backlog  
**Release:** [backlog](../releases/backlog.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1812](https://github.com/mcpdev80/baseharbor/pull/1812), [baseharbor#1837](https://github.com/mcpdev80/baseharbor/pull/1837)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine whether the merged 0428-249 implementation can satisfy its original exact-head qualification on the final #1812 commit, without changing product code. Do not start product work from this card.

## Scope

- This card authorizes no CI dispatch, tests, product edits, PR changes, or merge. Await explicit owner authorization before requesting or running the fourteen Docker/Podman Light gates and PR Selected Checks against the merged candidate.
- If authorized, inspect only existing qualification evidence first. Any new gate dispatch must target and record an exact immutable commit SHA; no code changes are included.
- If any required check fails or the merged candidate cannot be qualified, return the exact failure evidence and a bounded separate product-fix request for plan review. Do not implement the fix in this card.

## Acceptance

- Record whether each of the fourteen required Light gates and PR Selected Checks passed on the exact candidate SHA, with run links; or report the authorization/evidence gap that prevented qualification.
- No product change, PR merge, or product-worker dispatch is performed under this card.
