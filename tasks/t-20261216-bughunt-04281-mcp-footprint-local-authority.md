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
prs: []
sources: []
kanban_status: active
kanban_lane: active
kanban_summary: ""
kanban_title: HF-34 · Keep local CLI and MCP Footprint authority in parity
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952"]
---

- [ ] t-20261216-bughunt-04281-mcp-footprint-local-authority · HF-34 · Keep local CLI and MCP Footprint authority in parity #task #release/v0-4-28-1 #status/active #view/active #area/cli #area/validation #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** none  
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
