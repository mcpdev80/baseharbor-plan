---
id: t-20261224-go-modules-minor-update
card_number: "0429-044"
card_short_title: "Update compatible Go modules"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Update compatible Go modules on Go 1.25 baseline. The scoped change is compatible with the current release and passes the…
kanban_title: 0429-044 · Update compatible Go modules
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2229"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2229"]
merge_heads: ["mcpdev80/baseharbor#2229@722c80e412c2968a86f2e5f3fc614bf1c288d60c"]
---

- [x] t-20261224-go-modules-minor-update · Update compatible Go modules on Go 1.25 baseline #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2229](https://github.com/mcpdev80/baseharbor/pull/2229)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2229)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-go-toolchain-127](t-20261224-go-toolchain-127.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2229](https://github.com/mcpdev80/baseharbor/pull/2229)  
**Source:** 
<!-- /generated:links -->

## Goal

Update compatible Go modules on Go 1.25 baseline. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Bump minor/patch Go modules (bubbletea/v2, lipgloss/v2, go-oidc/v3, go-sdk, mongo-driver/v2, jsonschema-go, x/crypto, x/oauth2, x/sys); keep go 1.25.0, toolchain 1.26.9, conformance v0.0.0; exclude yaml/v4.
- Allowed implementation paths: `go.mod`, `go.sum`.
- Out of scope: No Go toolchain migration, yaml/v4 or conformance sentinel updates.

## Acceptance

- Trusted Plan go-module-dependency checks (source-contracts, cli-build, cli-vet, cli-guided-tests) and affected Go unit/DB tests pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Run source-contracts, CLI build/vet/guided tests and affected module Go unit/database tests. Validate go.mod/go.sum consistency with existing Go baseline and Trusted Plan.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
