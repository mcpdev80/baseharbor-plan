---
id: t-20261017-release-0-4-30-updates
card_number: "0430-005"
card_short_title: "integrate Renovate updates"
type: maintenance
areas: [release]
release: v0.4.30
version: v0.4.30
release_stage: updates
parent: v0.4.30
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: "Complete dependency intake in parallel with product development, before Prepare."
kanban_status: closed
kanban_title: "0430-005 · integrate Renovate updates"
priority: high
depends_on: [t-20261017-release-0-4-30-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo, mcpdev80/baseharbor-console, mcpdev80/baseharbor-node-connector]
prs: ["mcpdev80/baseharbor#2248"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/issues/889", "https://github.com/mcpdev80/baseharbor/actions/runs/52101344145", "https://github.com/mcpdev80/baseharbor/actions/runs/52103295206", "https://github.com/mcpdev80/baseharbor/actions/runs/52106895349", "https://github.com/mcpdev80/baseharbor/commit/b60bd196453a2ef419dc4ec3b0c2e6ab63e90d5f"]
---

- [x] t-20261017-release-0-4-30-updates · v0.4.30 · Release start: integrate Renovate updates in parallel #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2248](https://github.com/mcpdev80/baseharbor/pull/2248)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/issues/889), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/52101344145), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/52103295206), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/52106895349), [proof 5](https://github.com/mcpdev80/baseharbor/commit/b60bd196453a2ef419dc4ec3b0c2e6ab63e90d5f)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md) (v0.4.30)  
**Depends on:** [t-20261017-release-0-4-30-cleanup](t-20261017-release-0-4-30-cleanup.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261227-r30-openbao-upgrade-recovery](t-20261227-r30-openbao-upgrade-recovery.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2248](https://github.com/mcpdev80/baseharbor/pull/2248)  
**Source:** 
<!-- /generated:links -->

## Goal

Complete dependency intake in parallel with product development, before Prepare.

## Scope and acceptance

- Immediately inventory all open Renovate PRs, dependency-dashboard entries, grouped updates and lockfile/container/action/toolchain pins in all four product repositories; include this plan repository when applicable.
- Process and integrate all applicable pending updates alongside product development through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- Never merge unverified or incompatible updates blindly. An update that cannot safely land is an explicit blocker until fixed or the Maintainer explicitly decides its documented exclusion; remaining unresolved updates do not silently count as done.
- Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

## Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance

The repository inventory found one open grouped dependency PR, Core #2248. No open update PRs were present in Demo, archived Console, archived Node Connector, or Plan at the inventory point. Core and Demo are the active product repositories. The Core dashboard also records an optional configuration migration notice.

Core #2248 was refreshed against protected Develop. The exact Go module lockfiles, runtime image digests, amd64 and arm64 manifests and workflow/toolchain pins were reviewed. Protected Core #2279 classifies the existing HA data requirements in their release stage. Core #2280 preserves both native lifecycle routes for the updated MCP adapter. The MCP SDK change retains typed authorization, approval and validation errors through the existing transport. [Dependency PR](https://github.com/mcpdev80/baseharbor/pull/2248) · [HA routing](https://github.com/mcpdev80/baseharbor/pull/2279) · [MCP routing](https://github.com/mcpdev80/baseharbor/pull/2280)

Core #2248 merged through the protected Develop path at `b60bd196453a2ef419dc4ec3b0c2e6ab63e90d5f`. Reviewed head `c6cae456409181dc37014d22384af34eebd282b7` and integrated tree `d5234f04dec89fc86393501e8ef2d6fbad055c3a` match the successful qualification on base `32591456d2dd7e3296134b2d9c68b18cd9859159`. GitHub recorded 65 successful checks, including all nine native jobs and the required aggregate, with 79 expected skips. The verified set includes the digest-pinned Caddy assertion, typed MCP error and source contracts. [Merged dependency PR](https://github.com/mcpdev80/baseharbor/pull/2248) · [Successful protected CI](https://github.com/mcpdev80/baseharbor/actions/runs/52106895349)

The delegated Maintainer approved excluding OpenBao 2.7.3 from this grouped PR after reproducible source contract and native Core bootstrap failures. The merged baseline retains OpenBao 2.7.1. The upstream security fixes in [2.7.2](https://github.com/openbao/openbao/releases/tag/v2.7.2) and [2.7.3](https://github.com/openbao/openbao/releases/tag/v2.7.3) are tracked in [0430-025](t-20261227-r30-openbao-upgrade-recovery.md), which requires native bootstrap, upgrade and recovery before Prepare. [Bootstrap failure](https://github.com/mcpdev80/baseharbor/actions/runs/52101344145/job/161103011299)
