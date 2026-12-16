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
prs: [mcpdev80/baseharbor-demo#220]
sources: []
kanban_status: active
kanban_lane: active
kanban_summary: ""
kanban_title: HF-43 · Capture native reference output without the runner tee
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49887298531/job/153738733842"]
---

- [ ] t-20261216-bughunt-04281-reference-stream-capture · HF-43 · Capture native reference output without the runner tee #task #release/v0-4-28-1 #status/active #view/active #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor-demo#220](https://github.com/mcpdev80/baseharbor-demo/pull/220)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49887298531/job/153738733842)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor-demo#220](https://github.com/mcpdev80/baseharbor-demo/pull/220)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The native Docker reference reported Guided READY. The runner's Rust-based `tee` aborted at the Guided status artifact with exit 134 and an internal spare-pipe assertion. Its failure prevented the remaining lifecycle gates from running.

## Acceptance

- Use the existing byte-preserving Demo stream copier for stock acceptance artifacts.
- Keep the command's pipe failure status and the complete artifact when a downstream assertion has already read enough bytes.
- Verify binary output, early consumer exit and upstream failure propagation. The native reference must reach the Guided status and Doctor checks without depending on the runner's `tee`.
