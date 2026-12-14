---
id: t-20261214-demo-unified-cli-fixture
card_number: "0428-447"
card_short_title: Pair Demo with the unified CLI
type: bug
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
priority: high
depends_on: [t-20261114-r28-cli2-cli-integration, t-20261214-config-matrix-fixture-authorization]
repos: [mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-447 · Pair Demo with the unified CLI
---

- [ ] t-20261214-demo-unified-cli-fixture · Pair Demo with the unified CLI #task #release/v0-4-28 #status/planned #view/ready #area/ci #kind/bug
    <!-- generated:card -->
    **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261214-config-matrix-fixture-authorization](t-20261214-config-matrix-fixture-authorization.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md), [t-20261214-config-matrix-fixture-authorization](t-20261214-config-matrix-fixture-authorization.md)  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Make the Demo compatibility checks executable against the accepted unified Core CLI. Bind the Demo PR checks to the exact Core revision. Extend the MCP inventory for the typed environment destroy operation and keep its destructive confirmation contract. Supply the selected Docker acceptance gates with the matching candidate image through the existing isolated OCI registry. Initialize the disposable runtime fixture before running the configuration matrix.

## Required checks and acceptance

- **Test binding** — Existing Demo PR Selected Checks. Changes to `tests/mcp/` select the static MCP contract, and changes to the immutable Core reference, workflow, or configuration matrix select the real Docker Config Matrix. Verify the selected checks on the actual Demo PR head with the pinned Core revision.
- Require the complete MCP inventory and invocation safeguards, successful OCI candidate resolution, and both real configuration matrix profiles. Record the exact Demo head, Core input, selected execution results, and verified merge tree.
- The release candidate qualifies the accepted Demo revision through the existing release workflow. The Demo PR does not change the Core release pin.
