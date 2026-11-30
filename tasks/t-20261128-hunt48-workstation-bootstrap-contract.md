---
id: t-20261128-hunt48-workstation-bootstrap-contract
card_number: "0428-341"
card_short_title: "workstation bootstrap route"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: Document the existing POST /api/v1/workstations/bootstrap operator API as a discrete contract in English and German.
kanban_title: 0428-341 · workstation bootstrap route
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261128-hunt48-workstation-bootstrap-contract · 0428 hunt H-V48: workstation bootstrap endpoint registered but undocumented as a discrete contract #task #release/v0-4-28 #status/planned #view/ready #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **Ready to assign** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->


## Goal

Document the existing `POST /api/v1/workstations/bootstrap` operator API as a discrete contract in English and German.

## Scope

- In scope: `docs/how-to/operator-api.md` and `docs/de/how-to/operator-api.md` only.
- Describe the endpoint, enablement condition, authenticated operator boundary, JSON fields, response, status/error behavior, and credential lifetime from the existing implementation.
- State that `installation_id` is not a tenant selector; tenant and scope come from authenticated context. The one-use bootstrap grant expires after 30 seconds. The response contains short-lived bootstrap credentials, not a device certificate or private key.
- Do not change endpoint behavior, authentication, authorization, OpenAPI, product code, or `.github/**`.

## Acceptance

- Both language documents describe the same current contract and security boundary.
- Document request fields `installation_id`, `station`, and `certificate_ttl_seconds`; identify the positive TTL limit as five years.
- Document response fields `bootstrap_id`, `token`, `nonce`, `expires_at`, and `certificate_ttl_seconds`, plus JSON error shape and applicable 400/403/405 responses; distinguish middleware authentication failures.
- Do not claim the endpoint is anonymous or that the response issues a certificate.
- Scope remains documentation-only; no runtime behavior changes.

## Required checks

- Hosted CI: existing strict MkDocs builds for English and German documentation.
- No product test changes or local test execution.

## Dependencies and file ownership

- Owned paths: `docs/how-to/operator-api.md`, `docs/de/how-to/operator-api.md`.
- Dependencies: none; document behavior as implemented in `internal/workstationenrollment/http/production_handler.go` and `internal/workstationenrollment/http/http.go`.

## Handoff

Implementation handoff must link the PR, exact head, and both Hosted documentation build runs and confirm no product or workflow files changed.

## Task

Source review confirmed the endpoint is registered only when `BASEHARBOR_WORKSTATION_ENROLLMENT_ENABLED=true`, behind the operator API TLS/OIDC/tenant/RBAC middleware. The production handler resolves tenant/scope from authenticated context and ignores `installation_id` as an authority selector. Keep this card aligned with code and tests; historical H-V48 intake notes describing anonymous access are stale.
