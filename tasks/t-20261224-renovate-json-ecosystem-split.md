---
id: t-20261224-renovate-json-ecosystem-split
card_number: "0429-041"
card_short_title: "Split Renovate update groups"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Split renovate.json away from all-dependencies batch. The scoped change is compatible with the current release and passes the…
kanban_title: 0429-041 · Split Renovate update groups
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2224"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2224"]
merge_heads: ["mcpdev80/baseharbor#2224@90c3f135592bce8cdec8e1645ae5bf45e6c91ec4"]
---

- [x] t-20261224-renovate-json-ecosystem-split · Split renovate.json by ecosystem and major vs minor/patch instead of all-dependencies #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2224](https://github.com/mcpdev80/baseharbor/pull/2224)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2224)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2224](https://github.com/mcpdev80/baseharbor/pull/2224)  
**Source:** 
<!-- /generated:links -->

## Goal

Split renovate.json away from all-dependencies batch. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Split renovate.json by ecosystem and major vs minor/patch instead of all-dependencies (#2019); keep automerge=false, minimumReleaseAge=14d, testdata/** ignored, resolve #889 migration.
- Allowed implementation paths: `renovate.json`.
- Out of scope: Do not re-open the old batched PR; no product dependency updates or unrelated CI changes.

## Acceptance

- Trusted Plan dependency-automation-config checks (ci-policy, pr-planner-tests, ci-executor-tests, receipt-execution-tests) pass; Renovate emits split PRs.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Validate Renovate configuration and focused dependency-automation-config selection.
- Run existing ci-policy, pr-planner-tests, ci-executor-tests, receipt-execution-tests; verify compatible Renovate updates split by ecosystem and major/minor class; never reactivate #2019.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
