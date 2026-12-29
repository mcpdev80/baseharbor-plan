---
id: t-20261224-r30-keycloak-native-tls
card_number: "0430-013"
card_short_title: "Keycloak native TLS boundary"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Simplify only redundant Keycloak TLS termination while preserving public issuer, admin boundary and justified frontend routes."
kanban_title: 0430-013 · Keycloak native TLS boundary
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2286"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2286"]
merge_heads: ["mcpdev80/baseharbor#2286@573af5c2ea13641f301710c4eed452ba4bf98ce8"]
---

- [x] t-20261224-r30-keycloak-native-tls · Keycloak native TLS boundary #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2286](https://github.com/mcpdev80/baseharbor/pull/2286)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2286)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261224-r30-keycloak-login-abuse](t-20261224-r30-keycloak-login-abuse.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2286](https://github.com/mcpdev80/baseharbor/pull/2286)  
**Source:** 
<!-- /generated:links -->

## Goal

Simplify only redundant Keycloak TLS termination while preserving public issuer, admin boundary and justified frontend routes.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/identityprovider/keycloak_files.go, keycloak_single.go, keycloak_realization.go and Keycloak-specific TLS/route fixtures. Preserve public issuer URL and API/consumer contracts; preserve gateway when fixed host, admin access or HA requires it; no realm/lockout changes (021).
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Equivalent login/token issuer and JWKS, certificate trust/SAN/rotation, internal/admin protection, wrong trust/auth rejected, existing realm and client registration unchanged across single/HA. Document retained proxy function with evidence.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- keycloak_single_security_test.go, keycloak_single_native_ci_test.go, keycloak_ha_runtime_integration_test.go and keycloak_lifecycle_test.go; targeted identity Docker and rootless Podman.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
