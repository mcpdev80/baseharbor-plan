---
id: t-20261216-bughunt-04281-local-tenant-owner-membership
type: bug
areas: [cli, access]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-fresh-host-auth-deadend]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2095", "mcpdev80/baseharbor#2109"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990540", "https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-local-tenant-owner-membership · HF-15 · Authorize the first tenant owner on the local managed Core #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2095](https://github.com/mcpdev80/baseharbor/pull/2095), [baseharbor#2109](https://github.com/mcpdev80/baseharbor/pull/2109)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990540), [proof 2](https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2095](https://github.com/mcpdev80/baseharbor/pull/2095), [baseharbor#2109](https://github.com/mcpdev80/baseharbor/pull/2109)  
**Source:** 
<!-- /generated:links -->

## Goal

The first verified tenant owner can run operations allowed by the persisted membership policy on the owning local Core after standard first-tenant setup.

## Reproduction

- Run clean managed Core startup on a native rootless Docker or Podman Target. Observe ready.
- Run `baha access tenant init -e dev` with managed Keycloak and complete real self-registration and OAuth PKCE. First tenant creation returns `created=true`. `baha access whoami -e dev` verifies the stored session.
- Immediately run `baha platform local doctor --plain` against the same Target. It exits 1 with the claim-based tenant membership denial for `control-plane.doctor`. Reproduced on both engines on merged Core `279899d795ec4b9ed6393deb8ac92010f70ff0b4`.

## Scope

Inspect the CLI membership provider binding and compare it to the existing owner-verified local PostgreSQL binding used by initial tenant creation. The CLI currently requires the API database URL to construct its resolver. Establish whether the stored identity and membership authorize the same principal through the correct authoritative connection. Preserve validated OIDC, membership checks, target binding, protected credentials, database TLS, explicit external configuration and existing fail-closed behavior.

## Acceptance

- Prove the red and green first-owner journey on clean native rootless Docker and Podman with standard onboarding and no manually supplied database URL.
- Verify that the persisted owner can diagnose the same local Core and proceed with the expected post-onboarding CLI operation. Verify membership lookup failure, missing or revoked membership, remote or foreign Targets, and mismatched claims remain denied.
- Attach the exact regression test to existing coverage and record the precise source SHA and native run evidence. Keep diagnostic output free of credential material.

- 2026-12-16: Retained real Docker and Podman fixture owners initially failed authorization. Candidate `77a2d20eaad873f84d8afe87570067f6376f904b` repeated managed Keycloak PKCE with the same subject and existing tenant. On both engines the authorized local Core doctor then returned ready, without a manual database URL. Docker also returned successful authenticated app list. Fresh first-enrollment and protected CI remain pending.

- 2026-12-16: A new first tenant owner registered through real managed Keycloak on the recovered clean rootless Docker installation. The same combined Core `ab37fa80a28534d2391f7117ea365bb5d93c1e5a` returned a ready doctor report and authenticated app list without a configured API database URL. Podman recovery of the original affected test owner also passed.

- On 2026-12-16, Managed owner mapping tests passed in the identity provider package and the exact native Keycloak/Core and lifecycle jobs passed on Docker and Podman. The earlier managed first-enrollment evidence was fresh on Docker, and Podman proved recovery of an existing owner. The final clean Podman owner enrollment remains a readiness requirement. The [exact shared CI](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457) checked `8e725dccca1b4bd4d05d11812a1b6ab220e17e29`. Technical self-review confirmed the accepted [merge tree](https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c) equals the tested tree and preserves the original product heads.

Both exact hosted engines now have fresh managed first-owner and succeeding authenticated native Config Matrix evidence for Core `336dc6499b0fd438fc4079d29ebaa92fbcae84b3` and Demo `c841c385b50d5af4e8a7a07cd6c7cc94baa84a17`. The documented HF-01 dependency remains pending its broader acceptance. [Docker stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050) · [Podman stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719)

## Exact native acceptance

Fresh managed first-owner setup and subsequent authenticated application operations completed on each engine, including Podman. The shared protected CI and earlier native Doctor evidence cover the local membership binding; the final stock fixtures exercised it without a manually supplied API database URL.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
