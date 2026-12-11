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
kanban_status: closed
kanban_lane: closed
kanban_summary: "For synchronous runtime-resource HTTP endpoint error responses, replace the private RFC-7807-style envelope with BaseHarbor's…"
kanban_title: 0428-343 · unify runtime error envelope
priority: ""
depends_on: [t-20261125-hunt47-version-gate-error-surface, t-20261204-runtime-openapi-trusted-route, t-20261204-pr1914-planner-fixture]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1914"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: [mcpdev80/baseharbor#1914@1c7f1d7c0476a2e208ead18eeedeb7e3b36ab0cc]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46386762945", "https://github.com/mcpdev80/baseharbor/pull/1959", "https://github.com/mcpdev80/baseharbor/actions/runs/47341702150", "https://github.com/mcpdev80/baseharbor/commit/95f57dcf7f18d90bf786bb86de717755f548e85e", "https://github.com/mcpdev80/baseharbor/actions/runs/47348150455", "https://github.com/mcpdev80/baseharbor/pull/1960", "https://github.com/mcpdev80/baseharbor/actions/runs/47349595125", "https://github.com/mcpdev80/baseharbor/actions/runs/47353467666", "https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869641", "https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145112145382", "https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869397", "https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145112891731", "https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145122062614", "https://github.com/mcpdev80/baseharbor/commit/459770def8953f087bd995980016d498013a00b6"]
kanban_scope: [internal/runtimeresourceapi/handler.go, internal/runtimeresourceapi/handler_test.go, internal/apierror/error.go, spec/runtime-api/v1/openapi.yaml, docs/reference/runtime-resource-api.md, docs/de/reference/runtime-resource-api.md, scripts/pr-gate-coverage.json, contracts/runtime_resource_openapi_contract_test.go]
kanban_acceptance: ["For the existing #1914 PR, canonicalize synchronous runtime-resource endpoint HTTP errors across the two handler package files and three OpenAPI/EN/DE contract files in this card, with only the separately specified shared 422 taxonomy addition in apierror/error.go; preserve current HTTP statuses, public meanings and security boundaries.", "Keep the nested asynchronous Operation.error Problem payload and its OpenAPI schema unchanged; retain existing focused endpoint error coverage including the HTTP 422 unprocessable case, and cover a controlled, safe internal-failure HTTP 500 response.", "Add exactly one same-PR source coverage component for internal/runtimeresourceapi/handler.go on the existing integration/static/public-contracts surface, coordinated with the shared coverage owner; preserve the trusted internal/apierror/error.go catalog row and every gate it selects when that file is in the final diff. Do not add a separate apierror coverage row or native/runtime surface.", "Use the existing PR · Affected Go packages and PR · Public Contracts checks on the exact candidate head. For the verified handler+apierror source projection the current trusted planner selects atomic/docker/data-capabilities plus integration/static/public-contracts, with no native binding; calculate the actual final plan and retain precisely its selected checks. Do not suppress a selected check or add an unselected native route. No workflow/gate additions, acceptance or merge."]
---

- [x] t-20261128-hunt48-unify-runtime-error-envelope · 0428 hunt H-V48: canonicalize runtime-resource HTTP error responses #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1914](https://github.com/mcpdev80/baseharbor/pull/1914)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46386762945), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1959), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47341702150), [proof 4](https://github.com/mcpdev80/baseharbor/commit/95f57dcf7f18d90bf786bb86de717755f548e85e), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455), [proof 6](https://github.com/mcpdev80/baseharbor/pull/1960), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47349595125), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869641), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145112145382), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869397), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145112891731), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145122062614), [proof 14](https://github.com/mcpdev80/baseharbor/commit/459770def8953f087bd995980016d498013a00b6)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md), [t-20261204-runtime-openapi-trusted-route](t-20261204-runtime-openapi-trusted-route.md), [t-20261204-pr1914-planner-fixture](t-20261204-pr1914-planner-fixture.md)  
**Required by:** [t-20261128-hunt48-runtime-pagination-contract](t-20261128-hunt48-runtime-pagination-contract.md)  
**Owner:** unassigned  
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

- Product code and focused package tests: `internal/runtimeresourceapi/handler.go` and `internal/runtimeresourceapi/handler_test.go`.
- The only permitted shared-taxonomy exception is `internal/apierror/error.go`: add the existing HTTP-422 class as `CodeUnprocessableEntity` with wire value `unprocessable`, `defaultStatus` 422, and `defaultMessage` `unprocessable request`. Use this shared code in both existing unsupported-operation response paths; do not add a handler-local code or change any other `apierror` behavior.
- Contract: `spec/runtime-api/v1/openapi.yaml`, `docs/reference/runtime-resource-api.md`, and `docs/de/reference/runtime-resource-api.md`. Model synchronous endpoint errors with the canonical envelope while retaining the existing nested `Operation.error` Problem schema and payload. Add one focused Go contract test in `contracts/runtime_resource_openapi_contract_test.go` against the embedded specification.
- Update every synchronous runtime-resource handler error currently emitted through `writeProblem`; remove that helper if no longer used. Do not migrate persisted operation-error serialization.
- Coverage addition: exactly one source component for `internal/runtimeresourceapi/handler.go` with surface `source.gate.integration.static.public.contracts`, added to the same #1914 candidate and coordinated with the shared coverage owner. No native-check entries or runtime surfaces.
- Out of scope: any change to the trusted base catalog row for `internal/apierror/error.go` or its gate surfaces; application-runtime and application-secret API handlers, pagination, auth/authorization changes, `.github/**`, candidate manifests, workflow changes, other catalog/planner changes, and #1879/0428-346 source-transfer work.

## Acceptance

- Every synchronous runtime-resource endpoint error uses `{ "code": "...", "message": "..." }` and preserves its current HTTP status and public meaning. The nested asynchronous `Operation.error` Problem value, schema, and serialization remain unchanged.
- Error codes are stable and selected consistently by class. `CodeUnprocessableEntity` defaults to HTTP 422 and the safe message `unprocessable request`; the existing handler response preserves its documented `unprocessable` code, 422 status, and safe public message. Messages never expose internal causes, credentials, or implementation details.
- Focused package tests preserve the existing endpoint error classes/statuses, including malformed requests, missing idempotency key, forbidden, not-found, unsupported operation, and its HTTP 422 `unprocessable` response. A controlled storage/persistence failure proves HTTP 500 uses the canonical internal envelope without leaking the underlying cause or path. Tests assert status and JSON shape and prove `Cause`/`Status` are not serialized.
- OpenAPI and English/German docs describe synchronous endpoint envelopes, stable codes and statuses, while preserving the separately modeled nested `Operation.error` Problem contract.
- The single handler coverage row adds only the existing `integration/static/public-contracts` check. The existing `PR · Affected Go packages` check discovers and tests the changed Go packages. The trusted `internal/apierror/error.go` catalog row is unchanged; if that file is changed, retain exactly the existing checks selected by the trusted planner for that final diff, including its Docker/Podman data-capabilities gates when selected. Do not invent or suppress native checks. No local test execution, workflow/gate changes, or unrelated gate expansion.

## Required checks

- Hosted Go unit checks for `internal/runtimeresourceapi` and any changed `internal/apierror` package, exact test IDs recorded in the handoff.
- After [0428-426](t-20261204-runtime-openapi-trusted-route.md), the existing `PR · Public Contracts` check and its `./contracts/...` suite must execute the named OpenAPI contract test on the exact candidate. Verify the synchronous error response schema and the existing asynchronous `Operation.error` Problem reference. Run the existing documentation checks for the English and German changes.
- No Docker/Podman runtime gate is needed for this HTTP serialization-only change unless current trusted path selection requires it; do not suppress a trusted required check.

## Dependencies and file ownership

- Owned write set: the listed handler and taxonomy paths, contract document and test, English/German docs and the single authorized handler coverage row. The prerequisite owns the two planner files separately.
- `spec/runtime-api/v1/openapi.yaml` and `docs/reference/runtime-resource-api.md` are shared with 0428-344; 0428-344 depends on this card and must not dispatch until this contract lands.
- No overlap with 0428-324's `internal/apierror/scrub.go` and scrub tests.

## Handoff

Record exact candidate SHA, the changed paths, error/status-to-test mapping, Hosted run URLs/outcomes, and independent review result. Keep the PR open until all required evidence passes. Do not accept or merge as part of this follow-up authorization.

## Source evidence

Fresh inspection of develop `939dc6a9c3e49a0530309facbd9360aff9e22ea1` confirms `internal/runtimeresourceapi/handler.go` still emits the ad-hoc `writeProblem` envelope and `internal/apierror.Error` serializes only `code` and `message`. The existing H-V48 source inventory is `evidence/r28-welle6-2026-11-27/bughunt-hv48-api-surface/hunt-1.md` (BF-48-3). Owner decision 2026-11-25 permits intentional breaking contract changes before v1.0 and requires the specification, EN/DE documentation, and focused contract tests in the same change.

## Coverage dependency reconciliation — 2026-11-30

At #1901 head `028c299f9798a7a9da9dcef19c25ff84a11791ea`, its candidate catalog does not contain exact rows for `internal/apierror/error.go` or `internal/runtimeresourceapi/handler.go`; therefore the earlier assumption above that these two rows will necessarily land through that current #1901 candidate is not supported. Merged #1894 permits additive coverage for changed unowned paths in the same PR. Coordinate the two path-specific rows and their actual focused surfaces with the current shared-catalog owner, while preserving #1914 and #1901 work; review completeness and run the applicable focused checks at the final exact head. This is not a waiver, qualification, ownership transfer or merge. Recheck current heads and catalog before any edit because the worker pool is active.

## Coverage update — 2026-11-30

Since the earlier `028c299` observation, #1901 advanced to `89b9c755a6d2b04553d75d04074d09ef4ee62880`, and its candidate catalog now contains exact rows for `internal/apierror/error.go` and `internal/runtimeresourceapi/handler.go`. Those rows are not yet on develop; they declare Docker and Podman Data-Capabilities surfaces, whose relevance and cost for #1914 need review. Same-PR additive coverage remains technically possible if coordinated with the current catalog owner; do not assume that waiting for #1901 is the only route or trigger an unnecessary large run. This observation does not qualify either PR or alter ownership.

## Preserved dependency record

Keep the dependency on 0428-351 unchanged. On the current trusted develop snapshot, the merged `internal/apierror/error.go` row remains authoritative with its existing Docker/Podman data-capabilities surfaces; `internal/runtimeresourceapi/handler.go` has no trusted row. This follow-up adds only its exact same-PR Static Public Contracts row, coordinated with the shared coverage owner; do not restore the former handler lifecycle/data-capabilities proposal.

## Follow-up disposition — 2026-12-04

The completed read-only review is preserved above as its own round. The authorized follow-up is limited to the exact existing #1914 product and contract paths listed in `kanban_scope`, plus one same-PR coverage component for `internal/runtimeresourceapi/handler.go` mapped only to `source.gate.integration.static.public.contracts`. The mapping is additive and must be coordinated with the shared coverage owner. The ordinary `PR · Affected Go packages` check supplies Go-package execution; `PR · Public Contracts` supplies existing OpenAPI and EN/DE validation. The trusted `internal/apierror/error.go` component and its existing Docker/Podman data-capabilities requirements remain unchanged.

The endpoint-level HTTP envelope change does not alter the nested asynchronous `Operation.error` Problem shape or schema. The one `apierror/error.go` exception exists because exact Core develop `aba7d39c42822d1f66ab0711cbe6f446cbb742da` lacks the already-used `unprocessable` code, while the existing #1914 unsupported-operation responses, package test case, and OpenAPI contract use HTTP 422. Add the common constant with `defaultStatus` 422 and safe `defaultMessage` `unprocessable request`; keep both handler paths on that shared code. Do not alter the shared base catalog row: it declares Docker and Podman data-capabilities surfaces with `runtime_specific: false`. Exact current planner replay for the two changed source files selects `atomic/docker/data-capabilities` only, alongside `integration/static/public-contracts`; its Native bindings are empty. Use the actual final candidate plan to determine any additional selected checks and never suppress those. Preserve existing 422 test/spec behavior; add/retain the controlled internal-failure HTTP 500 regression without inventing a test identifier. Keep #1879/0428-346 separate. This disposition grants no acceptance, merge, workflow, runtime, or release action.

## Earlier qualification — 2026-12-04

The separate planner correction [#1959](https://github.com/mcpdev80/baseharbor/pull/1959) is integrated at `95f57dcf7f18d90bf786bb86de717755f548e85e`. On that Develop base, #1914 head `36f82571f31b0dec292f6978f55dcbd2ce342a3f` ended [run 47348150455](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455) in failure solely because `test_new_cmd_entrypoint_and_sensitive_runtime_api_stay_fail_closed` failed in [planner job 145093307297](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145093307297); dependent Required aggregate [145103665968](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145103665968) failed. The actual [Docker Data Capabilities job 145094301321](https://github.com/mcpdev80/baseharbor/actions/runs/47348150455/job/145094301321) passed, as did affected Go packages, Public Contracts and documentation checks. The integrated catalog correctly contained the handler mapping, which made it unsuitable as the negative test's unregistered-source fixture.

[0428-427](t-20261204-pr1914-planner-fixture.md) is accepted after [#1960](https://github.com/mcpdev80/baseharbor/pull/1960) isolated the fixture and passed all selected checks. The eight product paths retain their previously reviewed content in #1914 head `1c7f1d7c0476a2e208ead18eeedeb7e3b36ab0cc` on Develop `14bb6b983bec8e9ed8422e1daa4e1e7490eb5c81`. [Run 47353467666](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666) passed the previously failing [planner test](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869641) and [Public Contracts](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145112145382). The selected Docker and Go-package checks were still running at this update. Product review requires the successful terminal results and required aggregate on this head.


## Review evidence — 2026-12-04

The previous prerequisite [0428-427](t-20261204-pr1914-planner-fixture.md) is accepted and integrated. Core #1914 was protected-merged as `459770def8953f087bd995980016d498013a00b6`, with exact parents `14bb6b983bec8e9ed8422e1daa4e1e7490eb5c81` and reviewed head `1c7f1d7c0476a2e208ead18eeedeb7e3b36ab0cc`, tree `4ebbcd4d1753b95016cf400e6868916f4cf5430e`. Hosted run [47353467666](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666) passed on that exact head/base: planner [145111869641](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869641), Public Contracts [145112145382](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145112145382) with `Action: pass` for `TestRuntimeResourceOpenAPIErrorContract` and its subtests, Affected Go [145111869397](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145111869397), actual Docker Data Capabilities [145112891731](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145112891731), and Required App 15368 [145122062614](https://github.com/mcpdev80/baseharbor/actions/runs/47353467666/job/145122062614). The Go job ran unfiltered `go test -p 1 ... -count=1` for `internal/apierror` and `internal/runtimeresourceapi`; the six changed test functions did not skip: `TestRuntimeResourceErrorEnvelopePerClass`, `TestUnprocessableEntityDefaultTaxonomy`, `TestRuntimeResourceUnsupportedCapabilityDoesNotLeakCause`, `TestCanonicalEnvelopeBodyShape`, `TestCreateStorageFailureUsesCanonicalInternalEnvelope`, and `TestFailedOperationKeepsNestedProblemEnvelope`. The log reports package success, not per-test names. The card moves to Review for independent acceptance only. Its eight-path scope, endpoint-level HTTP semantics, 422/500 coverage and unchanged nested `Operation.error` contract remain as specified; this update does not claim product acceptance.

## Acceptance evidence — 2026-12-04

- Independent review confirmed the eight-path scope and the existing status and safe-message contracts, including the shared HTTP 422 taxonomy and controlled HTTP 500 response. Synchronous Runtime Resource API errors use the canonical `code` and `message` fields. The nested asynchronous `Operation.error` retains its existing `Problem` payload and schema.
- The exact PR run passed the four existing documentation checks for the English and German references and the checks listed above. The published review on `0b482085cd9bb9319575a2828108dac8e9c62479` passed [Validate planning](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47358917473). The merge witness binds the reviewed head to the protected Develop merge.
