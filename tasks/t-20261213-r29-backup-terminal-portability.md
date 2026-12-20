---
id: t-20261213-r29-backup-terminal-portability
card_number: "0429-027"
card_short_title: "Portable backup terminal"
areas: [platform]
type: bug
release: v0.4.29
version: ""
parent: core-818
owner: mcpdev80
kanban_status: closed
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2186"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2186"]
kanban_title: 0429-027 · Portable backup terminal
merge_heads: ["mcpdev80/baseharbor#2186@90315e2e431901e0602bce23b803464b310fddb5"]
---

- [x] t-20261213-r29-backup-terminal-portability · Portable backup terminal control #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/platform #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2186](https://github.com/mcpdev80/baseharbor/pull/2186)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2186)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [core-882](core-882-macos-fix-darwin-builds-build-vet.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2186](https://github.com/mcpdev80/baseharbor/pull/2186)  
**Source:** 
<!-- /generated:links -->

## Goal

Guided backup/restore hides input and restores terminal state through a platform-specific adapter.

## Scope and ownership

Extract only terminal interaction from cmd/baha/app_backup_restore_guided.go into a narrow platform-specific seam. Linux terminal behavior stays unchanged; Darwin uses its native terminal controls. Do not edit memfd/password sources, packaging or workflows. Merge this before the password-source card touches the shared caller.

## Acceptance and required checks

Terminal restoration runs on success, error and cancellation and does not replace the original error. Existing Linux regression plus a focused Darwin adapter build/test in the existing GitHub Actions route; do not require the entire Darwin CLI to build while the separate password-source issue is still open.

## Handoff

Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules). Own one implementation PR and its existing CI flow.
