---
id: t-20261224-caddy-image-pin
card_number: "0429-049"
card_short_title: "Update exposure Caddy image"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Update exposure Caddy image pin to 2.11.9-alpine. The scoped change is compatible with the current release and passes the…
kanban_title: 0429-049 · Update exposure Caddy image
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2225"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2225"]
merge_heads: ["mcpdev80/baseharbor#2225@954e9eb0d57be5114bde2eda202e6aa321c53aca"]
---

- [x] t-20261224-caddy-image-pin · Update exposure Caddy image pin to 2.11.9-alpine #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2225](https://github.com/mcpdev80/baseharbor/pull/2225)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2225)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2225](https://github.com/mcpdev80/baseharbor/pull/2225)  
**Source:** 
<!-- /generated:links -->

## Goal

Update exposure Caddy image pin to 2.11.9-alpine. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Bump caddyImage in internal/exposure/caddy.go (2.11.4-alpine->2.11.9-alpine) and caddy_test.go; management_ui/http_gateway await Maintainer minima.
- Allowed implementation paths: `internal/exposure/caddy.go`, `internal/exposure/caddy_test.go`.
- Out of scope: No management_ui/http_gateway mapping changes, unrelated runtime images or shared CI helper PR.

## Acceptance

- Trusted Plan resolves; source-contracts, internal/exposure tests, atomic/docker/lifecycle + atomic/podman/lifecycle pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Verify Caddy 2.11.9-alpine is available and compatible; update expected exposure tests; run internal/exposure tests, source-contracts and independent atomic Docker and rootless Podman lifecycle tests. No management_ui/http_gateway changes.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
