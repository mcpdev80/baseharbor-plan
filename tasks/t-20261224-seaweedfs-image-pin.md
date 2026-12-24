---
id: t-20261224-seaweedfs-image-pin
card_number: "0429-048"
card_short_title: "Update SeaweedFS image"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Update SeaweedFS OCI image pin to 4.59. The scoped change is compatible with the current release and passes the relevant trusted…
kanban_title: 0429-048 · Update SeaweedFS image
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2228"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2228"]
merge_heads: ["mcpdev80/baseharbor#2228@4b9b6a6f8b611476c0b3112b5146b3bd56d4438b"]
---

- [x] t-20261224-seaweedfs-image-pin · Update SeaweedFS OCI image pin to 4.59 #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2228](https://github.com/mcpdev80/baseharbor/pull/2228)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2228)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2228](https://github.com/mcpdev80/baseharbor/pull/2228)  
**Source:** 
<!-- /generated:links -->

## Goal

Update SeaweedFS OCI image pin to 4.59. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Bump ProviderImage in internal/objectstorage/seaweedfs.go (4.47->4.59).
- Allowed implementation paths: `internal/objectstorage/seaweedfs.go`.
- Out of scope: No other storage engine, migration or provider changes.

## Acceptance

- Trusted Plan resolves via trusted package fallback; internal/objectstorage tests pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Verify SeaweedFS 4.59 OCI image and compatibility; run internal/objectstorage package tests and actual selected native gates if applicable. Require trusted package routing.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
