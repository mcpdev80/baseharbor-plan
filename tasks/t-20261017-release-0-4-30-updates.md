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
kanban_lane: active
kanban_summary: "Complete dependency intake in parallel with product development, before Prepare."
kanban_status: active
kanban_title: "0430-005 · integrate Renovate updates"
priority: high
depends_on: [t-20261017-release-0-4-30-cleanup]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo, mcpdev80/baseharbor-console, mcpdev80/baseharbor-node-connector]
prs: ["mcpdev80/baseharbor#2248"]
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/issues/889", "https://github.com/mcpdev80/baseharbor/actions/runs/52101344145", "https://github.com/mcpdev80/baseharbor/actions/runs/52103295206", "https://github.com/mcpdev80/baseharbor/actions/runs/52106895349"]
---

- [ ] t-20261017-release-0-4-30-updates · v0.4.30 · Release start: integrate Renovate updates in parallel #task #release/v0-4-30 #status/active #view/active #area/release #kind/maintenance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2248](https://github.com/mcpdev80/baseharbor/pull/2248)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/issues/889), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/52101344145), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/52103295206), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/52106895349)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.30](../releases/v0.4.30.md) (v0.4.30)  
**Depends on:** [t-20261017-release-0-4-30-cleanup](t-20261017-release-0-4-30-cleanup.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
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

## Verification in progress

The repository inventory found one open grouped dependency PR, Core #2248. No open update PRs were present in Demo, archived Console, archived Node Connector, or Plan at the inventory point. Core and Demo are the active product repositories. The Core dashboard also records an optional configuration migration notice.

Core #2248 was refreshed against protected Develop. The exact Go module lockfiles, runtime image digests, amd64 and arm64 manifests and workflow/toolchain pins were reviewed. Protected Core #2279 classifies the existing HA data requirements in their release stage. Core #2280 preserves both native lifecycle routes for the updated MCP adapter. The MCP SDK change retains typed authorization, approval and validation errors through the existing transport. [Dependency PR](https://github.com/mcpdev80/baseharbor/pull/2248) · [HA routing](https://github.com/mcpdev80/baseharbor/pull/2279) · [MCP routing](https://github.com/mcpdev80/baseharbor/pull/2280)

The bundled OpenBao 2.7.3 image update failed source contracts and native bootstrap. The verification candidate retains the currently shipped 2.7.1 image. The final disposition of 2.7.3 remains open, with separate immutable Core upgrade and recovery qualification recommended. Core #2248 head `c6cae456409181dc37014d22384af34eebd282b7` is green on Develop `32591456d2dd7e3296134b2d9c68b18cd9859159`. The Caddy test asserts the verified digest, and the previous MCP and source-contract failures pass. GitHub recorded 65 successful checks, including all nine native jobs and the required aggregate, with 79 expected skips. The PR remains open pending the OpenBao disposition. [OpenBao diagnosis](https://github.com/mcpdev80/baseharbor/actions/runs/52101344145/job/161102914277) · [Successful protected CI](https://github.com/mcpdev80/baseharbor/actions/runs/52106895349)

Product development continues in parallel. This intake must be accepted before Prepare.
