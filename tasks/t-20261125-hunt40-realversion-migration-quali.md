---
id: t-20261125-hunt40-realversion-migration-quali
card_number: "0428-311"
card_short_title: "real-version runtime"
type: task
areas: [ci,testing,runtime]
release: v0.4.28
version: ""
parent: ""
owner: Luna (handoff)
kanban_status: wait
kanban_lane: wait
kanban_summary: Preflight the documented Core Keycloak/PostgreSQL 0.4.27-to-0.4.28 migration qualification and show which real-version stages…
kanban_title: 0428-311 · real-version runtime
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: Preflight is complete: no provider-version migration delta exists from 0.4.27 to 0.4.28, but current hosted routing for future provider/migration changes is unproven. The proposed selector/gate-route follow-up includes Owner-reserved workflow scope; hold for disposition.
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-311-migpreflight.md"]
---

- [ ] t-20261125-hunt40-realversion-migration-quali · 0428 hunt H-V40: real-version runtime qualification of Core Keycloak/PostgreSQL 0.4.27->0.4.28 migration path #task #release/v0-4-28 #status/wait #view/wait #area/ci #area/runtime #area/testing #kind/task
    <!-- generated:card -->
    **Owner:** Luna (handoff) · **Priority:** high  
    **Waiting:** Preflight is complete: no provider-version migration delta exists from 0.4.27 to 0.4.28, but current hosted routing for future provider/migration changes is unproven. The proposed selector/gate-route follow-up includes Owner-reserved workf…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-311-migpreflight.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (handoff)  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal
Preflight the documented Core Keycloak/PostgreSQL 0.4.27-to-0.4.28 migration qualification and show which real-version stages already have executable hosted evidence routes.

## Scope

- Execution: read-only
- Inspect docs/spec/core-provider-update-v1.md, the cited H-V40 evidence/acceptance record, directly relevant migration tests, and existing Docker/Podman qualification declarations at a measured develop SHA.
- Map Keycloak recreate and HA rolling migration plus PostgreSQL minor upgrade through preflight, apply, verify and recovery expectations to exact test/gate/trigger declarations.
- Do not run migration tests, start runtimes, dispatch CI or change product/workflow files. This is a preflight diagnosis, not qualification.

## Acceptance
- Exact source SHA and file:line evidence for the contract and every mapped test/gate/trigger.
- Identify which migration stages have a usable hosted route and which remain unsupported or unproven; mark skipped evidence explicitly.
- Recommend a minimal next card or existing-card action; no tests, CI or runtime execution.

## Required checks
## Required checks

- Read-only diagnosis only. No local tests, Hosted CI, workflow dispatch, PR comments, or code edits.

## Dependencies and file ownership
## Dependencies and file ownership

- Owned files or areas: none; inspect immutable source and existing evidence only.
- Shared files: none; no checkout or changes.

## Handoff
Read-only preflight of the real-version migration qualification contract and existing hosted routes. No runtime, test, workflow or PR actions.

## Task

Cast from hunt H-V40 proposed card line: docs/spec/core-provider-update-v1.md:3 qualification pending - native-runtime migration of owned Core Keycloak (recreate + HA rolling) and PostgreSQL minor upgrade through preflight->apply->verify at real versions; qualification work per akte acceptance lines.


## Luna disposition — preflight handoff, 2026-11-30

The read-only preflight confirms the 0.4.27-to-0.4.28 product provider inventory is unchanged, so there is no provider-version migration step to qualify for this release transition. It also finds no current hosted route for future provider-update qualification and gaps in the impact selector. Keep this card in Luna handoff while the proposed durable route is dispositioned; no runtime qualification or code change is claimed. See [the full preflight evidence](../evidence/2026-11-30/0428-311-migpreflight.md).
