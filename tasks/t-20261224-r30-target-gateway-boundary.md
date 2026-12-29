---
id: t-20261224-r30-target-gateway-boundary
card_number: "0430-018"
card_short_title: "Target gateway ownership"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Avoid duplicate HTTP proxy layers only where the existing Target owner/security boundary safely permits one shared gateway.
kanban_title: 0430-018 · Target gateway ownership
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2285"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2285"]
merge_heads: ["mcpdev80/baseharbor#2285@ad6da20974480a4a64b8db4d0baa15b5490005d2"]
---

- [x] t-20261224-r30-target-gateway-boundary · Target gateway ownership boundary #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2285](https://github.com/mcpdev80/baseharbor/pull/2285)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2285)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md), [t-20261224-r30-target-gateway-abuse-trust](t-20261224-r30-target-gateway-abuse-trust.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2285](https://github.com/mcpdev80/baseharbor/pull/2285)  
**Source:** 
<!-- /generated:links -->

## Goal

Avoid duplicate HTTP proxy layers only where the existing Target owner/security boundary safely permits one shared gateway.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/devgateway/gateway.go, gateway_projection.go, render.go, management_urls.go and owner-route retirement tests; cmd/baha application_*_gateway_retirement.go only when needed. Preserve separate security networks/credentials, HA and protected management routes; no automatic public exposure.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Two isolated owners share only suitable gateway, exact routes remain reachable/authenticated; old route retires without affecting the other owner; admin bypass denied and noneligible protected service stays separate. Verify single/HA failure handling, never hide new SPOF.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- gateway_test.go, gateway_runtime_integration_test.go, retirement_test.go, gateway_writer_release_test.go and existing cmd/baha gateway retirement tests; native affected Docker/Podman route lifecycle only.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
