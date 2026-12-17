---
id: t-20261217-hotfix-release-runtime-evidence-routing
type: bug
areas: [testing]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: critical
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2183", "mcpdev80/baseharbor#2184"]
sources: []
kanban_status: active
kanban_lane: active
kanban_summary: ""
kanban_title: HF-47 · Route verified release evidence to the reuse checks
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49947169038/job/153951753876"]
---

- [ ] t-20261217-hotfix-release-runtime-evidence-routing · HF-47 · Route verified release evidence to the reuse checks #task #release/v0-4-28-1 #status/active #view/active #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2183](https://github.com/mcpdev80/baseharbor/pull/2183), [baseharbor#2184](https://github.com/mcpdev80/baseharbor/pull/2184)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49947169038/job/153951753876)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2183](https://github.com/mcpdev80/baseharbor/pull/2183), [baseharbor#2184](https://github.com/mcpdev80/baseharbor/pull/2184)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The formal release run authenticated an unchanged gate's prior evidence. The same job then failed the guard that requires execution when given a current candidate artifact. That artifact was supplied to both execution and reuse rows. The contradictory guard prevented completion of the mandatory release qualification.

## Acceptance

- Supply the current candidate artifact to the execution route and authenticate prior evidence on the reuse route.
- Require fresh execution for ordinary candidate jobs and preserve failure for invalid evidence or any failing runtime step.
- Allow older evidence to be reconsidered only when the newer, completed reuse job authenticated its evidence and failed solely on the contradictory execution guard. Reverify the older evidence using the existing immutable criteria.
- Verify protected Hotfix and Develop integration, successful formal evidence reuse and a valid qualification manifest.
