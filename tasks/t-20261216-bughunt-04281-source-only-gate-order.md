---
id: t-20261216-bughunt-04281-source-only-gate-order
type: bug
areas: [validation, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: ["mcpdev80/baseharbor-demo"]
prs: ["mcpdev80/baseharbor-demo#214", "mcpdev80/baseharbor#2155"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-33 · Run source-only Demo gates before creating the managed Core
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952", "https://github.com/mcpdev80/baseharbor/actions/runs/49805279349/job/153447788627", "https://github.com/mcpdev80/baseharbor/actions/runs/49805320506/job/153448877658"]
---

- [x] t-20261216-bughunt-04281-source-only-gate-order · HF-33 · Run source-only Demo gates before creating the managed Core #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/validation #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#214](https://github.com/mcpdev80/baseharbor-demo/pull/214), [baseharbor#2155](https://github.com/mcpdev80/baseharbor/pull/2155)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49805279349/job/153447788627), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49805320506/job/153448877658)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor-demo#214](https://github.com/mcpdev80/baseharbor-demo/pull/214), [baseharbor#2155](https://github.com/mcpdev80/baseharbor/pull/2155)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact Docker stock journey reached application READY, then tried to register the independent `shell-ux-static`, Init and MCP source-only Targets while the same Docker engine was still owned by the managed fixture Core. The first-Target authority correctly refused the second Target. Shell UX and Init failed, and MCP became unusable. The exact local Docker Shell UX gate passes before Core starts and reproduces the same denial when its managed Core is running.

Historical [0428-243](t-20261122-static-cell-local-workload-grant-access.md) fixed a provider alias grant. The current provider alias resolves, and the ownership check rejects the observed live Core as designed.

## Acceptance

- Execute the existing Shell UX, Init and static MCP fixture phases before the managed stock Core. Select the journey's verified rootless engine for their isolated Target and retain the established static-only execution path.
- Preserve the live Core ownership guard, production application and operator paths, and all existing assertion groups. Verify order against the canonical gate registry.
- Run the three unchanged-scope source checks on native Docker and Podman and record their exact managed stock rerun before accepting the release.

[Exact Docker stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952)

## Exact stock follow-up

Both native reference runs on Core `954ff1c43e3f98c35cdc8e938cc38b302e9ce9f2` and Demo `cbbb026c4ba2dfdf8211847b654c8dbfc6f88db9` passed Shell UX, Init and source-only MCP before starting the managed Core. Scoped direct native Docker and Podman tests also passed all three gates without creating runtime containers. Protected Demo develop checked and merged the exact pinned implementation. [Demo checks](https://github.com/mcpdev80/baseharbor/actions/runs/49803188670/job/153440383425) [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49805279349/job/153447788627) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49805320506/job/153448877658)
