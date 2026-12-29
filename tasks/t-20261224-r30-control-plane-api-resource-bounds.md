---
id: t-20261224-r30-control-plane-api-resource-bounds
card_number: "0430-022"
card_short_title: "Core API/MCP resource bounds"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-903
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Make existing network control-plane request resource budgets explicit and test safe rejection without weakening auth.
kanban_title: 0430-022 · Core API/MCP resource bounds
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2284"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2284"]
merge_heads: ["mcpdev80/baseharbor#2284@530f5c3492930519d57d84afcf7b98ba675be3ab"]
---

- [x] t-20261224-r30-control-plane-api-resource-bounds · Control-plane API/MCP resource bounds #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2284](https://github.com/mcpdev80/baseharbor/pull/2284)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2284)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-903](../epics/core-903-attack-protection-ddos-boundaries.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2284](https://github.com/mcpdev80/baseharbor/pull/2284)  
**Source:** 
<!-- /generated:links -->

## Goal

Make existing network control-plane request resource budgets explicit and test safe rejection without weakening auth.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/controlplaneapi/handler.go, internal/controlplaneruntime/server_run.go (HTTP server options only), existing network API/MCP transport admission handler and focused tests after inventory. Preserve existing MaxBytesReader in app secret/runtime APIs; no tool-specific business/auth redesign, no Connector stream handling (023).
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Inventory actual binds, bounded header/body/read/idle/concurrency/expensive request handling where supported; small authenticated/unauthorized/oversize/slow tests, legitimate request after rejection, shutdown/stream behavior; never add a public listener or expose monitoring.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- Existing server_integration_test.go, server_operator_trust_test.go, server_readiness_test.go, relevant API handlers and new TestControlPlaneResourceBounds; targeted required Go package checks; native gate only if uniquely uncovered risk.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
