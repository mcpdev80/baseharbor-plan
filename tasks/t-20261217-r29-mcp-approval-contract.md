---
id: t-20261217-r29-mcp-approval-contract
card_number: "0429-034"
card_short_title: "MCP approval lifecycle"
type: task
areas: [mcp]
release: v0.4.29
version: ""
parent: v0.4.29
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: closed
kanban_lane: closed
kanban_summary: Make the lifetime of an MCP approval explicit and enforce the approved contract consistently.
kanban_title: 0429-034 · MCP approval lifecycle
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2188]
merge_heads: ["mcpdev80/baseharbor#2188@91f7ca9e0cb268be59ee6ac0ee8e1943efcd3e40"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2188"]
early: true
---

- [x] t-20261217-r29-mcp-approval-contract · Define and enforce the MCP approval lifecycle #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/mcp #kind/task
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** high  
    **PR:** [baseharbor#2188](https://github.com/mcpdev80/baseharbor/pull/2188)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2188)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** none  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** high  
**PRs:** [baseharbor#2188](https://github.com/mcpdev80/baseharbor/pull/2188)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the lifetime of an MCP approval explicit and enforce the approved contract consistently.

## Scope and ownership

Own MCP write approval and its user-facing contract. Preserve exact repository-candidate validation. Record whether approval is per invocation or intentionally candidate-scoped before changing behaviour. Do not broaden approval to unrelated operations.

## Acceptance

- Document the scope, lifetime and retry behaviour for each covered MCP write path, and use matching wording in the confirmation flow and client docs.
- If per-invocation approval is adopted, verify atomic consumption with a stubbed executor and deterministic concurrency assertions. If candidate-scoped confirmation is retained, verify the documented binding and expiry with defensive contract assertions.
- Record exact test selection and evidence; do not present candidate binding alone as proof of single use.
- Use a stubbed executor to verify retry behaviour on two distinct outcomes: a confirmed failure before execution and an unknown outcome after execution may have started. The former follows the documented approval policy; the latter reconciles the original operation or stops safely. Assert that an ambiguous retry does not dispatch a second execution under the same approval.

## Required checks

- **Test binding: contract.** Add each acceptance regression in the package’s required test set or existing native gate catalog as appropriate. Name each test and map it to its existing selected check or runtime gate and trigger. Record exact candidate SHA, non-skipped execution and the outcome. Use only affected CI lanes; no separate pipeline.

## Dependencies

- No additional task prerequisite. Coordinate shared-file ownership before starting.
