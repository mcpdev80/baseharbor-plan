---
id: t-20261216-bughunt-04281-reference-stream-capture
type: bug
areas: [runtime, testing]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#220", "mcpdev80/baseharbor#2179"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-43 · Capture native reference output without the runner tee
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49887298531/job/153738733842", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-reference-stream-capture · HF-43 · Capture native reference output without the runner tee #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor-demo#220](https://github.com/mcpdev80/baseharbor-demo/pull/220), [baseharbor#2179](https://github.com/mcpdev80/baseharbor/pull/2179)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49887298531/job/153738733842), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor-demo#220](https://github.com/mcpdev80/baseharbor-demo/pull/220), [baseharbor#2179](https://github.com/mcpdev80/baseharbor/pull/2179)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The native Docker reference reported Guided READY. The runner's Rust-based `tee` aborted at the Guided status artifact with exit 134 and an internal spare-pipe assertion. Its failure prevented the remaining lifecycle gates from running.

## Acceptance

- Use the existing byte-preserving Demo stream copier for stock acceptance artifacts.
- Keep the command's pipe failure status and the complete artifact when a downstream assertion has already read enough bytes.
- Verify binary output, early consumer exit and upstream failure propagation. The native reference must reach the Guided status and Doctor checks without depending on the runner's `tee`.

## Exact native acceptance

The prior Docker workflow stopped after Guided reached READY when the native runner tee aborted. The existing byte-preserving copier now records those artifacts. The fixture regressions cover binary output, early consumer exit and preserved upstream failure. Both final journeys passed Guided, the complete lifecycle and cleanup.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
