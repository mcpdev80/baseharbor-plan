---
id: t-20261216-bughunt-04281-managed-openbao-unseal
type: bug
areas: [runtime, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2159", "mcpdev80/baseharbor#2158"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-37 · Authorize OpenBao unseal with existing managed Keycloak trust
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49844319338", "https://github.com/mcpdev80/baseharbor/actions/runs/49844283158", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-managed-openbao-unseal · HF-37 · Authorize OpenBao unseal with existing managed Keycloak trust #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49844319338), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49844283158), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158)  
**Source:** 
<!-- /generated:links -->

## Reproduction

After a rootless Podman restart on the retained Demo Target, the OpenBao member reported initialized and sealed. Keycloak was healthy and verified a fresh session for the original managed operator. The ordinary `baha platform secrets unseal --recovery-file PATH` command still returned an authentication error. The authorization path tried to reconcile Keycloak PKI through the very OpenBao member that needed recovery. Application convergence could not proceed while it was sealed.

The corrected CLI inspected the existing protected Keycloak material. It accepted the same verified owner on the retained Target and succeeded with the ordinary recovery command. A separate native status read confirmed that the same initialized member was unsealed. The regression verifies that only the owned realm can have registration closed.

[HF-12](t-20261216-bughunt-04281-openbao-probe-timeout-podman.md) covers bounded attempts to reach the member during transient startup delays. This case starts with a reachable sealed member and concerns managed operator authorization.

## Acceptance

- Verify the managed operator and the exact Keycloak realm ownership before authorizing recovery.
- Use existing protected Keycloak trust during authorization and keep closing self-registration on the owned realm.
- Verify the regular CLI command after a native restart and continue the existing Demo lifecycle.
- Integrate the focused fix and regression on the hotfix and develop branches through the existing protected checks.

## Test binding

`TestFinalizeManagedOperatorUsesExistingTrust` uses protected Keycloak files and a verified TLS endpoint. It checks successful finalization on the owned realm and an unmodified foreign realm. The native Podman recovery verifies the complete authenticated CLI entry point against a real sealed member.

## Exact native acceptance

The same retained native Podman member was initialized and sealed before the authenticated CLI recovery. The corrected CLI unsealed it using the previously verified managed owner. Independent member status confirmed success. The focused TLS regression retained the owned-realm guard. Both exact protected Demo journeys then passed.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
