---
id: t-20261224-r30-rabbitmq-native-tls
card_number: "0430-010"
card_short_title: "RabbitMQ native TLS"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: Use native TLS on eligible single RabbitMQ rather than a TLS-only proxy; preserve HA routing and management access protection.
kanban_title: 0430-010 · RabbitMQ native TLS
priority: high
depends_on: [t-20261224-r30-valkey-app-native-tls]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r30-rabbitmq-native-tls · RabbitMQ native TLS #task #release/v0-4-30 #status/planned #view/waiting #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261224-r30-valkey-app-native-tls](t-20261224-r30-valkey-app-native-tls.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** [t-20261224-r30-valkey-app-native-tls](t-20261224-r30-valkey-app-native-tls.md)  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Use native TLS on eligible single RabbitMQ rather than a TLS-only proxy; preserve HA routing and management access protection.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/application/backend_tls.go RabbitMQ-specific branch and RabbitMQ runtime/credential/HA projection files. Shared helper integration follows 008 to avoid simultaneous edits of the same preparation function; do not touch Valkey or remove HA routing.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- AMQPS consumer binding unchanged, valid CA/SAN and credential authenticate, plaintext/wrong CA/foreign credential rejected; certificate/credential rotation and existing message/data recovery proven; management UI protection and multi-member route retained.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- rabbitmq_tls_binding_test.go, rabbitmq_runtime_integration_test.go, rabbitmq_ha_runtime_integration_test.go relevant cases; exact Docker/rootless Podman RabbitMQ gates.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
