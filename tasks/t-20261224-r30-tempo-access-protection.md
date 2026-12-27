---
id: t-20261224-r30-tempo-access-protection
card_number: "0430-017"
card_short_title: "Tempo protected access"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-902
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Retain or simplify Tempo proxy only with proven equivalent access controls, protected trace ingestion/query and no unintended…"
kanban_title: 0430-017 · Tempo protected access
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2292"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2292"]
merge_heads: ["mcpdev80/baseharbor#2292@b01b6562929884a55006fff2392b10326f5f898d"]
---

- [x] t-20261224-r30-tempo-access-protection · Tempo protected access #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2292](https://github.com/mcpdev80/baseharbor/pull/2292)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2292)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-902](../epics/core-902-native-tls-justified-proxies.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2292](https://github.com/mcpdev80/baseharbor/pull/2292)  
**Source:** 
<!-- /generated:links -->

## Goal

Retain or simplify Tempo proxy only with proven equivalent access controls, protected trace ingestion/query and no unintended admin routes.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: internal/traces/tempo.go, realization.go, tempo_ha.go and Tempo-specific tests; do not edit Loki, OTLP common renderer or shared Perses gateway code.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Authenticated scoped ingest/query and legitimate existing consumer work; wrong identity/CA, direct/admin or cross-project access denied; TLS trust/rotation and retained data across single/HA lifecycle. Justified proxy remains.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- tempo_test.go, tempo_integration_test.go, tempo_ha_runtime_integration_test.go, pki_reload_test.go; focused traces Docker/rootless Podman.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
