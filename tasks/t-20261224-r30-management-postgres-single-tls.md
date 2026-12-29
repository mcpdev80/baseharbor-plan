---
id: t-20261224-r30-management-postgres-single-tls
card_number: "0430-011"
card_short_title: "Management PostgreSQL TLS"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: "mcpdev80"
kanban_status: review
kanban_lane: review
kanban_summary: Simplify the management PostgreSQL single realization to its native TLS endpoint where no routing function requires HAProxy.
kanban_title: 0430-011 · Management PostgreSQL TLS
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2282"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r30-management-postgres-single-tls · Management PostgreSQL single TLS #task #release/v0-4-30 #status/review #view/review #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2282](https://github.com/mcpdev80/baseharbor/pull/2282)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261224-r30-management-openbao-single-tls](t-20261224-r30-management-openbao-single-tls.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2282](https://github.com/mcpdev80/baseharbor/pull/2282)  
**Source:** 
<!-- /generated:links -->

## Goal

Simplify the management PostgreSQL single realization to its native TLS endpoint where no routing function requires HAProxy.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/runtime/assets/compose-single.yaml postgres services/aliases/init only; internal/runtime/bootstrap_postgres_tls.go and related PostgreSQL single runtime tests. Do not edit OpenBao service blocks, app-local PostgreSQL, HA compose, backup format or portable API.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Stable management DSN with verified CA/SAN, auth and loopback bind; PostgreSQL bootstrap and OpenBao database initialization still pass; invalid CA/auth denied, volume retained across upgrade/restart/restore. Existing HA proxy remains; no plaintext fallback.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- Existing runtime/provider conformance, bootstrap and coreupdate PostgreSQL archive/restore tests; extend HA proxy continuity only regression side; focused Docker/rootless Podman single lifecycle SQL/identity boundary.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
