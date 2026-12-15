---
id: t-20261017-release-0-4-29-updates
card_number: "0429-014"
card_short_title: "integrate Renovate updates"
type: maintenance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: updates
parent: v0.4.29
owner: ""
kanban_lane: planned
kanban_summary: Complete dependency intake before feature development.
kanban_status: planned
kanban_title: "0429-014 · integrate Renovate updates"
priority: high
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-29-updates · v0.4.29 · Release start: integrate Renovate updates before candidate preparation #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-prepare](t-20261017-release-0-4-29-prepare.md), [t-20261215-bughunt-0428-ancestor-manifest-init-hijack](t-20261215-bughunt-0428-ancestor-manifest-init-hijack.md), [t-20261215-bughunt-0428-env-show-always-json](t-20261215-bughunt-0428-env-show-always-json.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md), [t-20261215-bughunt-0428-inspect-env-port-wrong](t-20261215-bughunt-0428-inspect-env-port-wrong.md), [t-20261215-bughunt-0428-inspect-yaml-error-raw](t-20261215-bughunt-0428-inspect-yaml-error-raw.md), [t-20261215-bughunt-0428-podman-host-docker-default](t-20261215-bughunt-0428-podman-host-docker-default.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Complete dependency intake before feature development.

## Scope and acceptance

- Immediately inventory all open Renovate PRs, dependency-dashboard entries, grouped updates and lockfile/container/action/toolchain pins in the active BaseHarbor and Demo repositories; include this plan repository when applicable.
- Process and integrate all applicable pending updates before Prepare through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- Never merge unverified or incompatible updates blindly. An update that cannot safely land blocks Prepare until fixed or deliberately excluded by the Maintainer. It blocks individual development only where there is a concrete technical dependency. Unresolved updates do not silently count as done.
- Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

## Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Record the exact affected card and dependency when an update prevents development. Independent increments remain available; the release baseline must still be reviewed before Prepare. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.
