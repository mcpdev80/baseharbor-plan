---
id: t-20261128-hunt48-unify-runtime-error-envelope
card_number: "0428-343"
card_short_title: "unify runtime error envelope"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: "Replace the runtime-resource API's private RFC-7807-style error object with BaseHarbor's canonical apierror.Error JSON envelope…"
kanban_title: 0428-343 · unify runtime error envelope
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

- [ ] t-20261128-hunt48-unify-runtime-error-envelope · 0428 hunt H-V48: canonicalize runtime-resource HTTP error responses #task #release/v0-4-28 #status/planned #view/ready #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **Ready to assign** · prerequisites accepted  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261128-hunt48-runtime-pagination-contract](t-20261128-hunt48-runtime-pagination-contract.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Owner decision — 2026-11-25

Before v1.0, BaseHarbor may make breaking API-contract changes; no migration or backward-compatibility shim is required. If implementation unifies the error envelopes, define one intentional canonical shape and update the specification, EN/DE documentation, and focused contract tests in the same change.

## Goal

Replace the runtime-resource API's private RFC-7807-style error object with BaseHarbor's canonical `apierror.Error` JSON envelope (`code`, `message`) before v1.0. Preserve the current status codes and security boundaries.

## Scope

- Product code: `internal/runtimeresourceapi/handler.go` and its focused package tests. Add a narrowly scoped `apierror` code only if the existing taxonomy cannot represent a response correctly; do not alter unrelated API handlers.
- Contract: `spec/runtime-api/v1/openapi.yaml`, `docs/reference/runtime-resource-api.md`, and `docs/de/reference/runtime-resource-api.md`.
- Update every runtime-resource handler error currently emitted through `writeProblem`; remove that helper if no longer used.
- Out of scope: application-runtime and application-secret API handlers, pagination, auth/authorization changes, `.github/**`, CI workflow or shared coverage-catalog changes.

## Acceptance

- Every runtime-resource error response uses the canonical `{ "code": "...", "message": "..." }` shape; retain its existing HTTP status and intended public meaning.
- Error codes are stable and selected consistently by class. Messages are safe for clients; internal causes, credentials, and implementation details remain unexposed.
- Focused tests cover each distinct error class/status, including malformed requests, missing idempotency key, forbidden, not-found, unsupported operation, and internal failure. Tests assert both HTTP status and JSON envelope and prove `Cause`/`Status` are not serialized.
- OpenAPI and English/German docs describe the same envelope, code semantics, and status behavior; no RFC-7807 response remains documented for this API.
- Existing package tests are selected by Hosted CI for these Go paths; documentation/OpenAPI validation runs through existing Hosted jobs. No local test execution, workflow changes, or unrelated gate expansion.

## Required checks

- Hosted Go unit checks for `internal/runtimeresourceapi` and any changed `internal/apierror` package, exact test IDs recorded in the handoff.
- Existing Hosted OpenAPI and English/German documentation checks for the changed contract paths.
- No Docker/Podman runtime gate is needed for this HTTP serialization-only change unless current trusted path selection requires it; do not suppress a trusted required check.

## Dependencies and file ownership

- Owned write set: the two code/test package paths and three contract/documentation paths listed above.
- `spec/runtime-api/v1/openapi.yaml` and `docs/reference/runtime-resource-api.md` are shared with 0428-344; 0428-344 depends on this card and must not dispatch until this contract lands.
- No overlap with 0428-324's `internal/apierror/scrub.go` and scrub tests.

## Handoff

Record exact candidate SHA, the changed paths, error/status-to-test mapping, Hosted run URLs/outcomes, and independent review result. Keep the PR open until all required evidence passes.

## Source evidence

Fresh inspection of develop `939dc6a9c3e49a0530309facbd9360aff9e22ea1` confirms `internal/runtimeresourceapi/handler.go` still emits the ad-hoc `writeProblem` envelope and `internal/apierror.Error` serializes only `code` and `message`. The existing H-V48 source inventory is `evidence/r28-welle6-2026-11-27/bughunt-hv48-api-surface/hunt-1.md` (BF-48-3). Owner decision 2026-11-25 permits intentional breaking contract changes before v1.0 and requires the specification, EN/DE documentation, and focused contract tests in the same change.
