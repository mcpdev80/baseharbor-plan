---
id: t-20261224-r30-service-http-bounds
card_number: "0430-019"
card_short_title: "Service HTTP proxy budgets"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-903
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Enforce bounded request/connection resources on existing protected service HTTP gateways without breaking real provider protocols.
kanban_title: 0430-019 · Service HTTP proxy budgets
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2287"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2287"]
merge_heads: ["mcpdev80/baseharbor#2287@c6b95318da2fd74a79337af2fd1cf020b9bf56d7"]
---

- [x] t-20261224-r30-service-http-bounds · Service HTTP proxy finite budgets #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2287](https://github.com/mcpdev80/baseharbor/pull/2287)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2287)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-903](../epics/core-903-attack-protection-ddos-boundaries.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2287](https://github.com/mcpdev80/baseharbor/pull/2287)  
**Source:** 
<!-- /generated:links -->

## Goal

Enforce bounded request/connection resources on existing protected service HTTP gateways without breaking real provider protocols.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/serviceaccess/http_gateway.go and http_gateway_test.go exclusively shared service gateway renderer/budget; read actual provider profiles and pinned Caddy capability. No public Target gateway renderer, auth weakening, unneeded module or WAF.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Implement finite defensible header/body/read/handshake/idle/backend budgets only for applicable routes; preserve real streaming, upload and websocket needs; small local oversize/slow/concurrency rejection and legitimate recovery tests; effective per-instance scope and redacted reason. If a desired limit unsupported by current image, document owner/limit and do not claim it.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- Extend http_gateway_test.go and existing gateway runtime fixtures: TestServiceHTTPGatewayFiniteLimits, auth negatives, normal upload/stream if applicable; targeted native gateway gates for selected protocols.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
