---
id: t-20261128-hunt48-workstation-bootstrap-contract
card_number: "0428-341"
card_short_title: "workstation bootstrap route"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w434-0428-341-wsbootdoc
kanban_status: active
kanban_lane: active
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

- [ ] t-20261128-hunt48-workstation-bootstrap-contract · 0428 hunt H-V48: workstation bootstrap endpoint registered but undocumented as a discrete contract #task #release/v0-4-28 #status/active #view/active #kind/task
    <!-- generated:card -->
    **Owner:** w434-0428-341-wsbootdoc  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w434-0428-341-wsbootdoc  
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

## PO disposition — reported amend/force-push and exact-head run (Handoff 682, 2026-11-30)

Flash reports that w434 disclosed an amend plus force-push on PR #1913. Force-push is prohibited. Current remote state is verified and preserved: PR #1913 is OPEN on `lane-0428-341-wsbootdoc`, base `develop` at `939dc6a9c3e49a0530309facbd9360aff9e22ea1`, head `e654dcb18c65208b8531f947910ccacc3571cc6f`; `ls-remote` agrees. Current commit parent is `86ffa424fb7b423d61c21ca264a73f1236e7ec5c`. Changed paths are the EN/DE operator docs and `evidence/0428-341-wsbootdoc.md`.

No further pushes, amend, reset, or cleanup until w434 supplies the prior head, the exact command/reason, whether any prior work was displaced, and preservation evidence. Keep the current branch and PR untouched. Run 46383211059 is still IN_PROGRESS on the exact head; w434 must observe it to terminal and provide SHA -> jobs -> runs. Earlier runs on cancelled or different heads do not qualify. Card remains active only for this run observation and accounting; no acceptance or merge. If correction is needed, use forward commits and preserve both histories.
