---
id: t-20261224-r30-surface-threat-owner-matrix
card_number: "0430-024"
card_short_title: "Threat and owner matrix"
type: task
areas: [security]
release: v0.4.30
version: ""
parent: core-903
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Document the actual exposed/internal/local surfaces, threat/control/owner/evidence/limit matrix and upstream DDoS boundary in…"
kanban_title: 0430-024 · Threat and owner matrix
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2289"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2289"]
merge_heads: ["mcpdev80/baseharbor#2289@f15ab73c53929322872fc02375401c7db21fe5f8"]
---

- [x] t-20261224-r30-surface-threat-owner-matrix · Threat and protection owner matrix #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/security #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2289](https://github.com/mcpdev80/baseharbor/pull/2289)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2289)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-903](../epics/core-903-attack-protection-ddos-boundaries.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2289](https://github.com/mcpdev80/baseharbor/pull/2289)  
**Source:** 
<!-- /generated:links -->

## Goal

Document the actual exposed/internal/local surfaces, threat/control/owner/evidence/limit matrix and upstream DDoS boundary in existing EN/DE security docs.

## Scope

- Source inventory checked against BaseHarbor develop `ac352038a16ea44dbdca061f147801ffcc60d9f3`; re-read the current reconciled Develop baseline before changing code; revalidate affected contracts/tests after concurrent dependency updates.
- Write ownership and exclusions: docs/explanation/security.md and docs/de/explanation/security.md only plus relevant references; read product sources and Console/Connector main architecture. No edits to service-access normative spec (007), no security-feature implementation or attack simulation. Console main 7925cb37 has client transport tests; Connector main 0e16bd1a outbound sessions; do not invent public listeners.
- One card, one scoped product PR against develop; if existing behavior already satisfies the criterion, add only missing regression or normative evidence, never rewrite a proven implementation. If native TLS is insufficient, keep the justified proxy and prove its function in this same scope.
- Do not use blanket new policy/profile, runtime provider changes, untrusted bypass, helper PRs or overlapping file ownership. Coordinate changes to existing test mapping in this same PR and with other owners.

## Acceptance

- Identify gateway/login/OIDC/Core API/MCP/Console/Connector/provider/admin actual bind and ownership boundaries; distinguish BaseHarbor/app/provider/host/upstream controls and unqualified claims; document saturated-uplink limitation, no asserted WAF/DDoS guarantee. Link planned exact evidence and refresh final outcomes during Prepare.
- Record exact source, applicable native or justified proxy function, positive and negative outcomes, preserved ownership, and explicit limits; never claim an untested security property.

## Required checks

- Existing EN/DE docs audit and strict MkDocs; verify source-backed bind inventory and links; bounded tests belong to separate scoped cards, never production traffic.
- Existing exact-head Trusted Plan, Source format, PR Selected Checks and all selected existing affected gates; prove test ID → package or mapped gate → trigger → actual run URL and result. If new or altered coverage requires mapping, implement and validate it in this same PR under the existing trusted policy (no new CI framework, no disabled checks, no parallel helper PR). Reuse unaffected evidence rather than full matrix.
- Affected native Docker/rootless Podman must run separately where specified. Missing or skipped required execution blocks acceptance. Only local disposable bounded negative cases, no production or external load tests. Synthetic Git SHA tests use invocation-local `GIT_NO_LAZY_FETCH=1`.

## Dependencies and scope

- Ready from the accepted previous-release handoff and active v0.4.30 with the listed concrete product prerequisites. Before product worktree admission, verify the published v0.4.29 source reconciliation in Develop has merged; Renovate proceeds in parallel and is required before Prepare.
- Explicit non-goals: no full prerelease, candidate promotion, tag, publication, later-release scope, or broad provider/contract redesign.

## Public status history and evidence

Planned from source inventory; no implementation or qualification claimed.
