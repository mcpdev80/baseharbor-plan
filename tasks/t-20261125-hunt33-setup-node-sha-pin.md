---
id: t-20261125-hunt33-setup-node-sha-pin
card_number: "0428-297"
card_short_title: "hunt33-setup-node-sha-pin"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w416-0428-297-shapinfinding (session 655a7402-dc08-479b-95ce-9a9cc0a2cbcb)
kanban_status: active
kanban_lane: active
kanban_summary: "Record the exact owner-scope setup-node pin finding and verify a full-SHA recommendation without editing workflow files."
kanban_title: 0428-297 · hunt33-setup-node-sha-pin
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261125-hunt33-setup-node-sha-pin · 0428 hunt H-V33: hunt33-setup-node-sha-pin #task #release/v0-4-28 #status/active #view/active #kind/task
    <!-- generated:card -->
    **Owner:** w416-0428-297-shapinfinding (session 655a7402-dc08-479b-95ce-9a9cc0a2cbcb)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w416-0428-297-shapinfinding (session 655a7402-dc08-479b-95ce-9a9cc0a2cbcb)  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

One or two sentences: the observable outcome.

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

- Owned files or areas:
- Shared files: coordinate through the owning task.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Hunt H-V33 fund: pre-release.yml l.1503/1720/1937 uses actions/setup-node@v6 (tag not SHA-pinned). Owner workflow-scope finding -> propose SHA pinning; do not edit .github in-lane.
