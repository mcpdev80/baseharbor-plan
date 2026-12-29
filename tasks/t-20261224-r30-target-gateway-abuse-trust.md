---
id: t-20261224-r30-target-gateway-abuse-trust
card_number: "0430-020"
card_short_title: "Target gateway trust/budgets"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-903
owner: "mcpdev80"
kanban_status: active
kanban_lane: active
kanban_summary: Bound public/selected Target gateway request handling and prevent untrusted forwarded headers from affecting security decisions.
kanban_title: 0430-020 · Target gateway trust/budgets
priority: high
depends_on: [t-20261224-r30-target-gateway-boundary]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2302"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r30-target-gateway-abuse-trust · Target gateway budgets and client-IP trust #task #release/v0-4-30 #status/active #view/active #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2302](https://github.com/mcpdev80/baseharbor/pull/2302)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-903](../epics/core-903-attack-protection-ddos-boundaries.md)  
**Depends on:** [t-20261224-r30-target-gateway-boundary](t-20261224-r30-target-gateway-boundary.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2302](https://github.com/mcpdev80/baseharbor/pull/2302)  
**Source:** 
<!-- /generated:links -->

## Goal

Bound public/selected Target gateway request handling and prevent untrusted forwarded headers from affecting security decisions.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/devgateway/render.go and gateway bind/context/projection only for the budget/trust policy; follows 018 because same authoritative renderer. Verify actual direct/upstream boundary, do not accept arbitrary proxy trust headers or introduce an external service.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Small disposable burst/oversize/slow request tests, bounded concurrent handling with successful post-rejection request; forged forwarded/client-IP headers not trusted; only explicitly verified upstream trust; legitimate uploads/streaming/websockets and existing mTLS/routing unaffected. Redacted rejection evidence and per-instance limit semantics.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- Existing gateway_test.go, gateway_runtime_integration_test.go, gateway_domain_bind_test.go; TestTargetGatewayTrustedClientAddress and TestTargetGatewayBoundedRequests; targeted native routing/auth gates.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
