---
id: t-20261125-hunt33-setup-node-sha-pin
card_number: "0428-297"
card_short_title: "hunt33-setup-node-sha-pin"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Identify every tag-based actions/setup-node workflow reference on the current origin/develop head and provide an independently…
kanban_title: 0428-297 · hunt33-setup-node-sha-pin
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-29/0428-297/setup-node-owner-finding.md"]
---

- [x] t-20261125-hunt33-setup-node-sha-pin · 0428 hunt H-V33: identify unpinned setup-node references and verify a full-SHA recommendation #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-29/0428-297/setup-node-owner-finding.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Identify every tag-based `actions/setup-node` workflow reference on the current `origin/develop` head and provide an independently verified full-SHA recommendation for the Owner. The lane makes no workflow or product change.

## Scope

- In scope: read-only census of every `actions/setup-node` reference in `.github/workflows` at the current `origin/develop` head; record exact file, line, job and context; verify a full-SHA pin proposal against both Git refs and GitHub API; publish the finding as Plan evidence.
- Out of scope: edits to `.github/**`, product files, CI configuration or release workflows. The Owner applies any workflow change.

## Acceptance

- The exact current source commit and complete workflow census are recorded; every unpinned occurrence has a file:line and job.
- The full-SHA recommendation resolves to the stated setup-node release commit by independent Git and GitHub API lookups.
- The evidence is published in baseharbor-plan; no product or workflow file is changed by this lane.

## Required checks

This is an evidence-only Owner-scope finding. No product test or product Hosted-CI run is required. The closeout Plan PR must pass Hosted Plan validation.

## Dependencies and file ownership

- Owned files or areas: this Plan evidence record only.
- Shared files: `.github/workflows/pre-release.yml` is Owner-owned and must not be edited by this card.

## Handoff

Accepted as an evidence-only finding. Verified source: `origin/develop` `6944e8761af6f07b801f55e39bb9a5409226c10b`; exact pin recommendation and census: [closeout evidence](../evidence/2026-11-29/0428-297/setup-node-owner-finding.md). The Owner owns any workflow edit.

## Task

Hunt H-V33 fund: pre-release.yml l.1503/1720/1937 uses actions/setup-node@v6 (tag not SHA-pinned). Owner workflow-scope finding -> propose SHA pinning; do not edit .github in-lane.
