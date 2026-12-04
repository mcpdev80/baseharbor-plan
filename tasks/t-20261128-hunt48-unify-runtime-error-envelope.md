---
id: t-20261128-hunt48-unify-runtime-error-envelope
card_number: 0428-343
card_short_title: unify runtime error envelope
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: "For synchronous runtime-resource HTTP endpoint error responses, replace the private RFC-7807-style envelope with BaseHarbor's…"
kanban_title: 0428-343 · unify runtime error envelope
priority: ""
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1914"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46386762945"]
kanban_scope: [internal/runtimeresourceapi/handler.go, internal/runtimeresourceapi/handler_test.go, spec/runtime-api/v1/openapi.yaml, docs/reference/runtime-resource-api.md, docs/de/reference/runtime-resource-api.md, scripts/pr-gate-coverage.json]
kanban_acceptance: ["For the existing #1914 PR, canonicalize synchronous runtime-resource endpoint HTTP errors across the exact two package files and three OpenAPI/EN/DE contract files in this card; preserve current HTTP statuses, public meanings and security boundaries.", "Keep the nested asynchronous Operation.error Problem payload and its OpenAPI schema unchanged; add or retain focused coverage for endpoint error classes and a controlled, safe internal-failure HTTP 500 response.", "Add exactly one same-PR source coverage component for internal/runtimeresourceapi/handler.go on the existing integration/static/public-contracts surface, coordinated with the shared coverage owner; do not add native/runtime surfaces or change trusted internal/apierror/error.go coverage.", "Use the existing PR · Affected Go packages and PR · Public Contracts checks on the exact candidate head; retain all trusted checks required by the unchanged internal/apierror/error.go row. No workflow/gate additions, acceptance or merge."]
kanban_followup_needed: ""
active_pr: 1914
head_sha: 381f937f3305f314a414cc3df97ac8080c3cfd06
---

- [ ] t-20261128-hunt48-unify-runtime-error-envelope · 0428 hunt H-V48: canonicalize runtime-resource HTTP error responses #task #release/v0-4-28 #status/planned #view/ready #kind/task
    <!-- generated:card -->
    **PR:** [baseharbor#1914](https://github.com/mcpdev80/baseharbor/pull/1914)  
    **Prerequisites accepted**  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46386762945)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Required by:** [t-20261128-hunt48-runtime-pagination-contract](t-20261128-hunt48-runtime-pagination-contract.md)  
**Priority:** not set  
**PRs:** [baseharbor#1914](https://github.com/mcpdev80/baseharbor/pull/1914)  
**Source:** 
<!-- /generated:links -->

## Completed read-only review round — Handoff 699 (2026-11-30)

The completed read-only round inspected PR [#1914](https://github.com/mcpdev80/baseharbor/pull/1914) at head `381f937f3305f314a414cc3df97ac8080c3cfd06`. Exact Hosted run [46386762945](https://github.com/mcpdev80/baseharbor/actions/runs/46386762945) failed Trusted Plan and PR Selected Checks because `internal/apierror/error.go` and `internal/runtimeresourceapi/handler.go` lacked source rows. The separate unregistered `develop` files `cmd/baha/dev_hosts.go` and `internal/development/pinned_git_archive.go` were not named in that diagnostic. That review round is complete and retained here; its proposed runtime surfaces are not carried forward. The follow-up below uses the existing Static Public Contracts surface for the handler and the existing affected-package check for Go behavior.

## Owner decision — 2026-11-25

Before v1.0, BaseHarbor may make breaking API-contract changes; no migration or backward-compatibility shim is required. If implementation unifies the error envelopes, define one intentional canonical shape and update the specification, EN/DE documentation, and focused contract tests in the same change.

## Goal

For synchronous runtime-resource HTTP endpoint error responses, replace the private RFC-7807-style envelope with BaseHarbor's canonical `apierror.Error` JSON envelope (`code`, `message`) before v1.0. Preserve current HTTP status codes, public meanings and security boundaries. The nested asynchronous `Operation.error` value is a separate persisted Problem contract and remains unchanged.

## Scope

- Product code and focused package tests: only `internal/runtimeresourceapi/handler.go` and `internal/runtimeresourceapi/handler_test.go`.
- Contract: only `spec/runtime-api/v1/openapi.yaml`, `docs/reference/runtime-resource-api.md`, and `docs/de/reference/runtime-resource-api.md`. Model synchronous endpoint errors with the canonical envelope while retaining the existing nested `Operation.error` Problem schema and payload.
- Update every synchronous runtime-resource handler error currently emitted through `writeProblem`; remove that helper if no longer used. Do not migrate persisted operation-error serialization.
- Coverage addition: exactly one source component for `internal/runtimeresourceapi/handler.go` with surface `source.gate.integration.static.public.contracts`, added to the same #1914 candidate and coordinated with the shared coverage owner. No native-check entries or runtime surfaces.
- Out of scope: `internal/apierror/error.go` (retain its trusted base row and all selected Docker/Podman data-capabilities checks), application-runtime and application-secret API handlers, pagination, auth/authorization changes, `.github/**`, candidate manifests, workflow changes, other catalog/planner changes, and #1879/0428-346 source-transfer work.

## Acceptance

- Every synchronous runtime-resource endpoint error uses `{ "code": "...", "message": "..." }` and preserves its current HTTP status and public meaning. The nested asynchronous `Operation.error` Problem value, schema, and serialization remain unchanged.
- Error codes are stable and selected consistently by class. Messages are safe; internal causes, credentials, and implementation details remain unexposed.
- Focused package tests cover existing endpoint error classes/statuses, including malformed requests, missing idempotency key, forbidden, not-found, and unsupported operation. A controlled storage/persistence failure proves HTTP 500 uses the canonical internal envelope without leaking the underlying cause or path. Tests assert status and JSON shape and prove `Cause`/`Status` are not serialized.
- OpenAPI and English/German docs describe synchronous endpoint envelopes, stable codes and statuses, while preserving the separately modeled nested `Operation.error` Problem contract.
- The single handler coverage row adds only the existing `integration/static/public-contracts` check. The existing `PR · Affected Go packages` check discovers and tests the changed Go packages. The unchanged trusted `internal/apierror/error.go` row continues selecting all its existing Docker/Podman data-capabilities checks. No local test execution, workflow/gate changes, or unrelated gate expansion.

## Required checks

- Hosted Go unit checks for `internal/runtimeresourceapi` and any changed `internal/apierror` package, exact test IDs recorded in the handoff.
- Existing Hosted OpenAPI and English/German documentation checks for the changed contract paths.
- No Docker/Podman runtime gate is needed for this HTTP serialization-only change unless current trusted path selection requires it; do not suppress a trusted required check.

## Dependencies and file ownership

- Owned write set: the two code/test package paths and three contract/documentation paths listed above.
- `spec/runtime-api/v1/openapi.yaml` and `docs/reference/runtime-resource-api.md` are shared with 0428-344; 0428-344 depends on this card and must not dispatch until this contract lands.
- No overlap with 0428-324's `internal/apierror/scrub.go` and scrub tests.

## Handoff

Record exact candidate SHA, the changed paths, error/status-to-test mapping, Hosted run URLs/outcomes, and independent review result. Keep the PR open until all required evidence passes. Do not accept or merge as part of this follow-up authorization.

## Source evidence

Fresh inspection of develop `939dc6a9c3e49a0530309facbd9360aff9e22ea1` confirms `internal/runtimeresourceapi/handler.go` still emits the ad-hoc `writeProblem` envelope and `internal/apierror.Error` serializes only `code` and `message`. The existing H-V48 source inventory is `evidence/r28-welle6-2026-11-27/bughunt-hv48-api-surface/hunt-1.md` (BF-48-3). Owner decision 2026-11-25 permits intentional breaking contract changes before v1.0 and requires the specification, EN/DE documentation, and focused contract tests in the same change.

## Coverage dependency reconciliation — 2026-11-30

At #1901 head `028c299f9798a7a9da9dcef19c25ff84a11791ea`, its candidate catalog does not contain exact rows for `internal/apierror/error.go` or `internal/runtimeresourceapi/handler.go`; therefore the earlier assumption above that these two rows will necessarily land through that current #1901 candidate is not supported. Merged #1894 permits additive coverage for changed unowned paths in the same PR. Coordinate the two path-specific rows and their actual focused surfaces with the current shared-catalog owner, while preserving #1914 and #1901 work; review completeness and run the applicable focused checks at the final exact head. This is not a waiver, qualification, ownership transfer or merge. Recheck current heads and catalog before any edit because Codeman is active.

## Coverage update — 2026-11-30

Since the earlier `028c299` observation, #1901 advanced to `89b9c755a6d2b04553d75d04074d09ef4ee62880`, and its candidate catalog now contains exact rows for `internal/apierror/error.go` and `internal/runtimeresourceapi/handler.go`. Those rows are not yet on develop; they declare Docker and Podman Data-Capabilities surfaces, whose relevance and cost for #1914 need review. Same-PR additive coverage remains technically possible if coordinated with the current catalog owner; do not assume that waiting for #1901 is the only route or trigger an unnecessary large run. This observation does not qualify either PR or alter ownership.

## Preserved dependency record

Keep the dependency on 0428-351 unchanged. On the current trusted develop snapshot, the merged `internal/apierror/error.go` row remains authoritative with its existing Docker/Podman data-capabilities surfaces; `internal/runtimeresourceapi/handler.go` has no trusted row. This follow-up adds only its exact same-PR Static Public Contracts row, coordinated with the shared coverage owner; do not restore the former handler lifecycle/data-capabilities proposal.

## Follow-up disposition — 2026-12-04

The completed read-only review is preserved above as its own round. The authorized follow-up is limited to the exact existing #1914 product and contract paths listed in `kanban_scope`, plus one same-PR coverage component for `internal/runtimeresourceapi/handler.go` mapped only to `source.gate.integration.static.public.contracts`. The mapping is additive and must be coordinated with the shared coverage owner. The ordinary `PR · Affected Go packages` check supplies Go-package execution; `PR · Public Contracts` supplies existing OpenAPI and EN/DE validation. The trusted `internal/apierror/error.go` component and its existing Docker/Podman data-capabilities requirements remain unchanged.

The endpoint-level HTTP envelope change does not alter the nested asynchronous `Operation.error` Problem shape or schema. Add or retain the controlled internal-failure HTTP 500 regression within the existing runtime-resource package tests; name it from the actual implementation rather than preassigning a test identifier. Keep #1879/0428-346 separate. This disposition grants no acceptance, merge, workflow, runtime, or release action.
