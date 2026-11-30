---
id: t-20261130-legacy-upgrade-runtime-findings
card_number: "0428-359"
card_short_title: "Triage legacy findings"
type: task
areas: [cli, ci]
release: v0.4.28
version: ""
parent: ""
owner: w437-0428-359-legacytriage
kanban_status: closed
kanban_lane: closed
kanban_summary: "Make an explicit current disposition for the independent findings preserved from historical Plan PRs #133 and #139, so relevant…"
kanban_title: "0428-359 · Triage legacy findings"
priority: "normal"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/legacy-task-disposition/README.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/legacy-task-disposition/current-triage.md"]
---

- [x] t-20261130-legacy-upgrade-runtime-findings · Triage preserved legacy upgrade and runtime findings #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** w437-0428-359-legacytriage · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/legacy-task-disposition/README.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/legacy-task-disposition/current-triage.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w437-0428-359-legacytriage  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Make an explicit current disposition for the independent findings preserved from historical Plan PRs #133 and #139, so relevant work is neither lost nor silently accepted.

## Scope

- Review deployment-record version 1 accessibility and the related misleading destroy warning; distinguish a warning from an unsafe deletion claim.
- Check whether explicit version 1 provider-registry files actually match the old supported schema before deciding on migration.
- Check OpenSSL prerequisites for the affected runtime cells; do not repeat the already documented Podman and Quadlet work.
- The historical Keycloak documentation, recovery flag and identity catalog observations have already been classified in the linked evidence; reopen only with contrary current evidence.
- These topics are independent except for the noted deployment warning relationship; follow-up work can be split and performed in parallel. Do not reuse historic card numbers, overwrite current owners or treat the archived proposals as accepted requirements.

## Acceptance

- Each potentially open finding is checked against current code and existing cards, with an explicit evidence-backed disposition and clear owner or linked follow-up if work is required.
- Preserve existing assignments and record any superseding work. This triage alone does not claim a product fix or release qualification.

## Required checks

- Validate Plan changes using the existing Plan validator. Product changes and their focused tests, if needed, belong to the relevant follow-up PR and must follow the current touched-scope CI policy; no full gate matrix is required for triage.

## Handoff

- Original task text and the initial independent assessment are preserved at [legacy task disposition](../evidence/2026-11-30/legacy-task-disposition/README.md). Product comparison used develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`; recheck the current head before action.

PO 2026-11-30: triage accepted and closed. Findings 1–2 are resolved by accepted 0428-200 / merged PR #1728; explicit v1 deployment records and registries are refused by current v2 loaders. Finding 3 confirms no OpenSSL prerequisite defect in the reviewed runtime cells; it is a historical documentation observation, so no follow-up card is warranted. Finding 4 remains classified absent contrary evidence. Full current-head evidence is linked.
