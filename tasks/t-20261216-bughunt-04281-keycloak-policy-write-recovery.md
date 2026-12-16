---
id: t-20261216-bughunt-04281-keycloak-policy-write-recovery
type: bug
areas: [runtime, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2158", "mcpdev80/baseharbor#2160"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-38 · Recover a managed Keycloak client-policy write after HTTP 500
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49844283158/job/153587511740", "https://github.com/mcpdev80/baseharbor/actions/runs/49849099451", "https://github.com/mcpdev80/baseharbor/actions/runs/49849610646", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-keycloak-policy-write-recovery · HF-38 · Recover a managed Keycloak client-policy write after HTTP 500 #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158), [baseharbor#2160](https://github.com/mcpdev80/baseharbor/pull/2160)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49844283158/job/153587511740), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49849099451), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49849610646), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158), [baseharbor#2160](https://github.com/mcpdev80/baseharbor/pull/2160)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The protected Docker identity gate began the native Guided application on Core `7a60338e899143efe26d2b13d1d1ddcf293afc0e`. The real Keycloak server returned HTTP 500 while writing the managed client-secret rotation profile. Its trace reported a closed PostgreSQL JDBC connection in the same request. The application apply terminated before READY and the required identity gate failed. [Exact failed job](https://github.com/mcpdev80/baseharbor/actions/runs/49844283158/job/153587511740)

The focused regression reproduces the client-visible server failure for both an unapplied write and a write that committed before the error response. Recovery rechecks enabled realm ownership and reads the current list before the single follow-up attempt. It preserves any unrelated policy from that new read and treats an already-converged state as success. The regression also verifies an unexpected replacement realm, access denial and a continuing HTTP 500 stay failures.

The focused regression failed against the earlier implementation. The corrected test passed all five cases on the Docker VM over a TLS-protected test endpoint. The existing generic write test still refused to resume an ambiguous transport failure. The hotfix preview selects the existing Docker identity scope and affected Go and CLI checks. [Hotfix](https://github.com/mcpdev80/baseharbor/pull/2160) · [Develop](https://github.com/mcpdev80/baseharbor/pull/2158)

## Acceptance

- Keep realm ownership and authorization checks, including during failure recovery.
- Verify the actual state before a follow-up write and preserve other client profiles and policies.
- Keep generic ambiguous transport writes and access denials fail closed.
- Pass the exact protected identity scope and integrate the fix on the hotfix and develop branches.

## Test binding

`TestKeycloakClientPolicyReadsBackAfterInternalServerError` verifies the recovery against a TLS-protected Keycloak test interface. The Docker identity gate exercises the normal Guided lifecycle and its real managed client rotation policy.

## Exact native acceptance

The focused TLS tests and exact protected Docker Identity scope verified the owned Keycloak client-policy recovery after HTTP 500. Both final stock journeys reconverged the managed identity provider using the corrected Core.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
