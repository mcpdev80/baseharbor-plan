---
id: t-20261216-bughunt-04281-mcp-footprint-local-authority
type: bug
areas: [validation, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: ["mcpdev80/baseharbor", "mcpdev80/baseharbor-demo"]
prs: ["mcpdev80/baseharbor#2156", "mcpdev80/baseharbor#2154", "mcpdev80/baseharbor-demo#214", "mcpdev80/baseharbor-demo#217"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-34 · Keep local CLI and MCP Footprint authority in parity
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-mcp-footprint-local-authority · HF-34 · Keep local CLI and MCP Footprint authority in parity #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/validation #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2156](https://github.com/mcpdev80/baseharbor/pull/2156), [baseharbor#2154](https://github.com/mcpdev80/baseharbor/pull/2154), [baseharbor-demo#214](https://github.com/mcpdev80/baseharbor-demo/pull/214), [baseharbor-demo#217](https://github.com/mcpdev80/baseharbor-demo/pull/217)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2156](https://github.com/mcpdev80/baseharbor/pull/2156), [baseharbor#2154](https://github.com/mcpdev80/baseharbor/pull/2154), [baseharbor-demo#214](https://github.com/mcpdev80/baseharbor-demo/pull/214), [baseharbor-demo#217](https://github.com/mcpdev80/baseharbor-demo/pull/217)  
**Source:** 
<!-- /generated:links -->

## Reproduction

After application startup reaches READY, the exact Docker stock Guided New/Edit path reads a real zero-needs application's Footprint through CLI JSON, then the local stdio MCP read fails. A focused rootless Docker fixture enrolled a real verified managed operator and isolated the MCP result as `policy_denied`. On a fresh Core-less Podman fixture, the source-only MCP Footprint call fails with `authentication_failed`.

The managed provider currently resolves an owner claim over the local CLI boundary recorded in [HF-15](t-20261216-bughunt-04281-local-tenant-owner-membership.md). The local stdio boundary lacks that verified membership binding. The Core-less Footprint resolver also omits its registered read operation from the local authorization scope. The historical [0428-236](t-20261122-data-capabilities-gate-consent.md) contains a similar observed test message, with a different proposed consent path.

## Acceptance

- Use the existing exact local-runtime Footprint grant for eligible Core-less reads and the same verified owner membership binding for local stdio as for the CLI. Keep target, issuer, audience, owner, engine, database and membership checks effective.
- Keep stdio authentication and authorization state request-local. Never carry the current operator across Target or environment boundaries without verification. Preserve rejected unconsented and stale Edit paths.
- Verify identical CLI JSON and MCP Footprint output in both native Core-less and real managed-owner fixtures. Record scoped protected checks and develop integration. The stock journey must continue after Guided.

[Exact Docker stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952)

## Hosted Docker Guided read

Guided CLI Footprint succeeded, then the native stdio Footprint read reported authentication_failed. [Run 49861712966](https://github.com/mcpdev80/baseharbor/actions/runs/49861712966). Demo PR #217 re-verifies the same owner before the MCP call and allows one new stdio session only for the typed missing session. CLI/MCP parity and the stale or unconsented edit denials still run.

## Exact native acceptance

The source-only MCP Footprint and the managed Guided CLI/JSON/MCP parity passed on both exact runtime lanes. The managed fixture retained stale Edit and missing-consent denials. Protected tests cover request-local authorization and the real native grant. [Hotfix](https://github.com/mcpdev80/baseharbor/pull/2156) · [Develop](https://github.com/mcpdev80/baseharbor/pull/2154)

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
