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
kanban_status: active
kanban_lane: active
priority: high
depends_on: [t-20261114-r28-cli2-cli-integration, t-20261214-config-matrix-fixture-authorization]
repos: [mcpdev80/baseharbor-demo]
prs: [mcpdev80/baseharbor-demo#197, mcpdev80/baseharbor-demo#199]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
merge_heads: ["mcpdev80/baseharbor-demo#197@da3d329c1c24f265445b304c96696dd4c31d9837", "mcpdev80/baseharbor-demo#199@8482168301f4f4ec7a4303b7de6f8b21f9fdae0d"]
evidence: ["https://github.com/mcpdev80/baseharbor-demo/actions/runs/49388280612/job/152005195777", "https://github.com/mcpdev80/baseharbor-demo/commit/c0d61275a6b5dc0d639850bb33526f003262e8f0", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49458030249/job/152247862415", "https://github.com/mcpdev80/baseharbor-demo/commit/1dbe4f036a9fa15d9d67ae4c4b80aff75f450fa4", "https://github.com/mcpdev80/baseharbor/pull/2064"]
kanban_title: 0428-447 · Pair Demo with the unified CLI
---

- [ ] t-20261214-demo-unified-cli-fixture · Pair Demo with the unified CLI #task #release/v0-4-28 #status/active #view/active #area/ci #kind/bug
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor-demo#197](https://github.com/mcpdev80/baseharbor-demo/pull/197), [baseharbor-demo#199](https://github.com/mcpdev80/baseharbor-demo/pull/199)  
    **Needs:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49388280612/job/152005195777), [proof 2](https://github.com/mcpdev80/baseharbor-demo/commit/c0d61275a6b5dc0d639850bb33526f003262e8f0), [proof 3](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49458030249/job/152247862415), [proof 4](https://github.com/mcpdev80/baseharbor-demo/commit/1dbe4f036a9fa15d9d67ae4c4b80aff75f450fa4), [proof 5](https://github.com/mcpdev80/baseharbor/pull/2064)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-cli2-cli-integration](t-20261114-r28-cli2-cli-integration.md), [t-20261214-config-matrix-fixture-authorization](t-20261214-config-matrix-fixture-authorization.md)  
**Priority:** high  
**PRs:** [baseharbor-demo#197](https://github.com/mcpdev80/baseharbor-demo/pull/197), [baseharbor-demo#199](https://github.com/mcpdev80/baseharbor-demo/pull/199)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Run the Demo checks against the canonical Core CLI and machine APIs. Bind the Demo PR checks to the exact Core revision. Extend the MCP inventory for the typed environment destroy operation and keep its destructive confirmation contract. Supply the selected Docker acceptance gates with the matching candidate image through the existing isolated OCI registry. Initialize the disposable runtime fixture before running the configuration matrix.

## Required checks and acceptance

- **Test binding** — Existing Demo PR Selected Checks. Changes to `tests/mcp/` select the static MCP contract, and changes to the immutable Core reference, workflow, or configuration matrix select the real Docker Config Matrix. Verify the selected checks on the actual Demo PR head with the pinned Core revision.
- Require the complete MCP inventory and invocation safeguards, successful OCI candidate resolution, and both real configuration matrix profiles. Record the exact Demo head, Core input, selected execution results, and verified merge tree.
- The release candidate qualifies the accepted Demo revision through the existing release workflow. The Demo PR does not change the Core release pin.

## Canonical-only integration

[Demo #199](https://github.com/mcpdev80/baseharbor-demo/pull/199) migrates the acceptance fixtures and documentation to the canonical CLI and machine APIs. The fixtures use canonical application convergence and first-tenant setup, and exercise Doctor with an authenticated disposable operator. Demo head `8482168301f4f4ec7a4303b7de6f8b21f9fdae0d` pinned Core `e9ee63808b3bc467c2dd2fd54cb7cef150b2d484`. [Demo PR Selected Checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49458030249/job/152247862415) passed the Config Matrix, connectivity, reconciliation, full destroy and Team Authority acceptance. The two-client scenario verified concurrent admissions, replay after Core restart and independent device revocation. The [accepted merge](https://github.com/mcpdev80/baseharbor-demo/commit/1dbe4f036a9fa15d9d67ae4c4b80aff75f450fa4) has the tested tree `9e7ecf294f1f6d878b0392e36fffa4bf5a248326`. [Core #2064](https://github.com/mcpdev80/baseharbor/pull/2064) carries the dedicated release pin.

## Historical PR input

[Demo #197](https://github.com/mcpdev80/baseharbor-demo/pull/197) pins the accepted Core fixture source `19ac5258f214aff71fad834b198983f0ab9b3b74`. The required Demo PR check covers the Docker Config Matrix and static MCP contract. The release pin is recorded during Prepare after the required evidence is available.

## Historical integration evidence

[Demo #197](https://github.com/mcpdev80/baseharbor-demo/pull/197) at head `da3d329c1c24f265445b304c96696dd4c31d9837` passed [Demo PR Selected Checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49388280612/job/152005195777), including exact Core OCI staging, the static MCP contract, and Docker Config Matrix. The protected [merge](https://github.com/mcpdev80/baseharbor-demo/commit/c0d61275a6b5dc0d639850bb33526f003262e8f0) has the tested tree `55b323f503c327f1763b50136f2b35dafd84908e`.
