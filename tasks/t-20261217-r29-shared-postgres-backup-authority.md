---
id: t-20261217-r29-shared-postgres-backup-authority
card_number: "0429-033"
card_short_title: "Scoped PostgreSQL backup"
type: bug
areas: [backup]
release: v0.4.29
version: ""
parent: v0.4.29
owner: "" # public product decision/acceptance owner only; never an internal claim
kanban_status: planned
kanban_lane: ready
kanban_summary: Complete native backups for a bound shared PostgreSQL database without expanding application runtime privileges.
kanban_title: 0429-033 · Scoped PostgreSQL backup
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
early: true
evidence: []
---

- [ ] t-20261217-r29-shared-postgres-backup-authority · Use scoped authority for shared PostgreSQL backups #task #release/v0-4-29 #status/planned #view/ready #area/backup #kind/bug
    <!-- generated:card -->
    **Owner:** "" \# public product decision/acceptance owner only; never an internal claim · **Priority:** high  
    **Ready to assign** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** none  
**Required by:** [t-20261218-r29-existing-postgres-upgrade-restore](t-20261218-r29-existing-postgres-upgrade-restore.md)  
**Owner:** "" # public product decision/acceptance owner only; never an internal claim  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Complete native backups for a bound shared PostgreSQL database without expanding application runtime privileges.

## Scope and ownership

Own shared PostgreSQL backup authorisation and the CLI backup/restore regression. Resolve backup authority server-side for the bound database; do not expose provider administrator credentials to the application or make the ordinary runtime role a backup principal.

## Acceptance

- Exercise the actual BaseHarbor app data backup command using an isolated database with operator-owned audit objects and an identity sequence.
- Restore the backup to a separate database, start the verified workload, and verify audit append and view reads still succeed while runtime updates and deletes remain denied.
- Verify the backup authority cannot export an unrelated database and no credential is written to evidence. Keep terminal portability out of scope.

## Required checks

- **Test binding: contract.** Add each acceptance regression in the package’s required test set or existing native gate catalog as appropriate. Name each test and map it to its existing selected check or runtime gate and trigger. Record exact candidate SHA, non-skipped execution and the outcome. Use only affected CI lanes; no separate pipeline.

## Dependencies

- No additional task prerequisite. Coordinate shared-file ownership before starting.
