---
id: t-20261109-r27-local-delta-delivery
card_number: "0427-187"
card_short_title: "Dirty + OCI delta delivery"
type: feature
areas: [remote, delivery]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Implement the approved local delta delivery, as scoped by issue #1513. Existing snapshot/candidate-ingress and OCI-native…"
kanban_title: 0427-187 · Dirty + OCI delta delivery
priority: high
depends_on: [t-20261017-release-0-4-27-updates, t-20261018-r27-connection-client]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/decisions/2026-11-14-owner-close-inherited-work.md"]
early: true
---

- [x] t-20261109-r27-local-delta-delivery · Remote: dirty source snapshot and OCI delta delivery #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/delivery #area/remote #kind/feature
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/decisions/2026-11-14-owner-close-inherited-work.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261017-release-0-4-27-updates](t-20261017-release-0-4-27-updates.md), [t-20261018-r27-connection-client](t-20261018-r27-connection-client.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Implement the approved [local delta delivery](../decisions/2026-11-09-r27-local-delta-delivery-and-target-presets.md), as scoped by [issue #1513](https://github.com/mcpdev80/baseharbor/issues/1513). Existing snapshot/candidate-ingress and OCI-native transfer primitives must be reused rather than recreated.

## Acceptance

- Developer workstation with dirty and suitable untracked changes can perform `baha app apply` without mandatory commit, push or remote Git credentials.
- Bounded, immutable source snapshot with safe exclusions, integrity hashes, deletions and mode changes. First transfer full; next apply transfers only relevant changes using a chosen established standard rather than inventing an unauthenticated protocol.
- Existing OCI images reused; digest/platform checked; avoid unnecessary layer transfer, rebuilding and restarts.
- Independent workstation -> authenticated Core -> Core-owned Docker/Podman READY, second changed-only apply, update and destroy, preserving Target/App/environment identity, consent and last good deployment.
- Negative trust/tenant, symlink/secret, tamper, source-concurrency, dirty/policy cases; real hosted/native proof and CI mapping.
- Planned and unassigned as of 2026-11-09; no PR, no completion claim. No release/tag.

## Explicit scope transfer to v0.4.28 — 2026-11-13

Deferred from v0.4.27 release: local dirty/untracked delta transfer and repeat apply are separate unfinished enhancements. v0.4.27 release docs must not claim these as supported.

Preserve original card ID/number, prior PR and test history. This is a release-scope move, not acceptance or implementation completion. The Coordinator must inspect current merged Core code, first-party provider contracts, real selected CI, and the existing task before dispatch; review worker independently reviews/merges. Release v0.4.27 cannot claim the deferred feature as complete.

## Public Connector scope correction (2026-11-14)

The archived public Node Connector is outside release scope; this Core task must not require Connector development or qualification. Existing historical evidence remains unchanged. Validate the supported workstation-to-Core-owned runtime route instead.

## Owner-directed closure — 2026-11-14

The Owner stated that this work was already performed and explicitly directed acceptance. See the [Owner decision](../decisions/2026-11-14-owner-close-inherited-work.md). This closure does not claim independently reproduced tests or newly verified CI evidence.

## Historical dependency clarification — 2026-12-04

This task was accepted as historical feature work; v0.4.28 release intake 0428-006 remains open but is not a prerequisite for this independently accepted scope. Removing that stale edge does not claim release readiness or accept 0428-006.
The Owner decision of 2026-11-14 explicitly accepted 0427-187 while directing that 0427-186 remain open. The later Owner disposition dated 2026-11-21, recorded in Plan commit [`3178a7c301a0897cafee584779dc25cb9417efa0`](https://github.com/mcpdev80/baseharbor-plan/commit/3178a7c301a0897cafee584779dc25cb9417efa0), deferred 0427-186; PR #1588 closed without merge and 0427-186 is now dropped. Removing the old edge records this chronology. It does not erase or narrow 0427-187’s original policy-related acceptance criteria. It also does not use 0427-187 to mark any of 0427-186’s deferred source-provenance, remote-policy-edit, or protected-remote-apply requirements as delivered; #1514 remains only the bounded foundation recorded in 0427-186.
