---
id: t-20261215-lock-historical-qualification
card_number: "0428-460"
card_short_title: "Bind historical qualification"
type: task
areas: [ci]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Identify the tested source from the original run and its signed integration commit. GitHub's embedded pull request object can…"
kanban_title: 0428-460 · Bind historical qualification
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2071"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2071@aa68ba62a5a28507e8b00c8c1adaf723335f4087"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49496087683/job/152374366940", "https://github.com/mcpdev80/baseharbor/actions/runs/49496405524/job/152376520920", "https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152376908767"]
---

- [x] t-20261215-lock-historical-qualification · Use immutable qualification identity for v0.4.28 recovery #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2071](https://github.com/mcpdev80/baseharbor/pull/2071)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49496087683/job/152374366940), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49496405524/job/152376520920), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152376908767)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2071](https://github.com/mcpdev80/baseharbor/pull/2071)  
**Source:** 
<!-- /generated:links -->

## Goal

Identify the tested source from the original run and its signed integration commit. GitHub's embedded pull request object can reflect a later version of the same PR.

## Acceptance

- Moving the current head of the same promotion PR to a recovery-only tree does not invalidate the historical run identity.
- A different historical source, workflow attempt, qualification verdict, repo or PR remains invalid. The signed integration commit binds the original source and base.
- The focused workflow test covers the changed PR association. The protected promotion runs the verifier on the authentic original artifacts.

Core [#2071](https://github.com/mcpdev80/baseharbor/pull/2071) merged at `daf69e9b81b15ab10fc5cfb07e0b93d4a0a79726` after its [required focused checks](https://github.com/mcpdev80/baseharbor/actions/runs/49496405524/job/152376520920). The [hosted recovery verification](https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152376908767) passed for the exact promotion head `daf69e9b81b15ab10fc5cfb07e0b93d4a0a79726`.
