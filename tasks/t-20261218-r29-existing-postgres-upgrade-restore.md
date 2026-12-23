---
id: t-20261218-r29-existing-postgres-upgrade-restore
card_number: "0429-037"
card_short_title: "Postgres upgrade and restore"
type: acceptance
areas: [backup]
release: v0.4.29
version: ""
parent: v0.4.29
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Show what happens to existing PostgreSQL data when the contract of a running app changes between two supported versions. Make…
kanban_title: "0429-037 · Postgres upgrade and restore"
priority: normal
depends_on: [t-20261217-r29-shared-postgres-backup-authority]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2201"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2201"]
merge_heads: ["mcpdev80/baseharbor#2201@4c15da0fde46079748c51b2ed2dcc55c1deb24b5"]
---

- [x] t-20261218-r29-existing-postgres-upgrade-restore · Prove PostgreSQL upgrade and restore for an adopted app #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/backup #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2201](https://github.com/mcpdev80/baseharbor/pull/2201)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2201)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261217-r29-shared-postgres-backup-authority](t-20261217-r29-shared-postgres-backup-authority.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2201](https://github.com/mcpdev80/baseharbor/pull/2201)  
**Source:** 
<!-- /generated:links -->

## Goal

Show what happens to existing PostgreSQL data when the contract of a running app changes between two supported versions. Make the evidence reproducible using the deterministic CLI without an AI agent.

## Scope and ownership

Own one small existing Node/Express + PostgreSQL repository fixture and the EN/DE adoption and recovery walkthrough. Use an isolated app with synthetic data; reuse the scoped backup behavior and existing supported upgrade paths. This does not pull the broader v0.5.x lifecycle framework forward.

## Acceptance

- Adopt the existing repository without replacing application code; declare the SQL capability (`sql: true` where supported), inspect a non-mutating plan before applying, and document the expected data impact, recovery point and any unsupported change.
- Through the real CLI and selected supported runtime, start a baseline and create known records. Take a verified backup, then apply one documented supported contract change with known data semantics and verify records and HTTP behavior after upgrade. Show that reported status agrees with the actual workload. Document what stops an unsupported or unverified change before mutation.
- Restore the backup into a separate recovery database/app instance and verify the original records and real app response. Explain when to restore instead of roll back, what data falls outside the recovery point, and how to verify the result. Prove only the exact exercised versions, runtime and contract change; do not promise arbitrary migration support.

## Required checks

- **Test binding: contract.** Attach the isolated database and workload journey to the existing selected native acceptance route for each runtime for which this walkthrough claims support. Record exact test, trigger, candidate, workload/record assertions and non-skipped outcome; no parallel CI.
