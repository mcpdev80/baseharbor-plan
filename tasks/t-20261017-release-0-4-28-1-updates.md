---
id: t-20261017-release-0-4-28-1-updates
type: maintenance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: updates
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-28-1-updates · v0.4.28.1 · Release start: reconcile applicable dependency updates #task #release/v0-4-28-1 #status/planned

## Goal

Complete dependency intake before feature development.

## Scope and acceptance

- Immediately inventory all open Renovate PRs, dependency-dashboard entries, grouped updates and lockfile/container/action/toolchain pins in the active BaseHarbor and Demo product repositories; include this plan repository when applicable.
- Process and integrate all applicable pending updates first through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- Never merge unverified or incompatible updates blindly. An update that cannot safely land is an explicit blocker until fixed or the Maintainer explicitly decides its documented exclusion; remaining unresolved updates do not silently count as done.
- Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

## Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. Inventory pending updates but only integrate a dependency correction essential to this hotfix. Record explicit Maintainer disposition of unrelated updates; do not silently broaden scope.
