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
kanban_lane: planned
kanban_summary: "Replace the runtime-resource API's private RFC-7807-style error object with BaseHarbor's canonical apierror.Error JSON envelope…"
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
codeman_claim: ""
kanban_scope: ["@read-only"]
kanban_acceptance: ["Inspect exact open PR #1914 head 381f937f3305f314a414cc3df97ac8080c3cfd06 against card 0428-343. Review the error-envelope implementation and its tests/spec/docs against the card requirements; report concrete correctness, compatibility, or contract gaps to Planning, and identify any out-of-scope paths.", "Keep dependency on 0428-351 unchanged and distinguish product findings from the existing Trusted Plan/coverage failure. Read-only source/Plan/GitHub inspection only; do not edit files, run tests or CI, accept, or merge."]
kanban_followup_needed: ""
active_pr: 1914
head_sha: 381f937f3305f314a414cc3df97ac8080c3cfd06
---

- [ ] t-20261128-hunt48-unify-runtime-error-envelope · 0428 hunt H-V48: canonicalize runtime-resource HTTP error responses #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1914](https://github.com/mcpdev80/baseharbor/pull/1914)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46386762945)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Required by:** [t-20261128-hunt48-runtime-pagination-contract](t-20261128-hunt48-runtime-pagination-contract.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1914](https://github.com/mcpdev80/baseharbor/pull/1914)  
**Source:** 
<!-- /generated:links -->

## PO disposition — wait for shared source coverage (Handoff 699, 2026-11-30)

PR [#1914](https://github.com/mcpdev80/baseharbor/pull/1914) is open at `381f937f3305f314a414cc3df97ac8080c3cfd06`. Exact Hosted run [46386762945](https://github.com/mcpdev80/baseharbor/actions/runs/46386762945) fails Trusted Plan and PR Selected Checks because its changed `internal/apierror/error.go` and `internal/runtimeresourceapi/handler.go` sources lack catalog rows. It does not fail because of the separate unregistered `develop` files `cmd/baha/dev_hosts.go` or `internal/development/pinned_git_archive.go`; those were not named in the run diagnostic. Wait for the exact two path-specific rows to land through the shared catalog owner PR #1901; then rebase/merge current develop normally, rerun affected Hosted gates on the exact candidate, and obtain independent review before acceptance. No package wildcard, merge, or acceptance.

## Owner decision — 2026-11-25

Before v1.0, BaseHarbor may make breaking API-contract changes; no migration or backward-compatibility shim is required. If implementation unifies the error envelopes, define one intentional canonical shape and update the specification, EN/DE documentation, and focused contract tests in the same change.

## Goal

Replace the runtime-resource API's private RFC-7807-style error object with BaseHarbor's canonical `apierror.Error` JSON envelope (`code`, `message`) before v1.0. Preserve the current status codes and security boundaries.

## Scope

- Product code: `internal/runtimeresourceapi/handler.go` and its focused package tests. Add a narrowly scoped `apierror` code only if the existing taxonomy cannot represent a response correctly; do not alter unrelated API handlers.
- Contract: `spec/runtime-api/v1/openapi.yaml`, `docs/reference/runtime-resource-api.md`, and `docs/de/reference/runtime-resource-api.md`.
- Update every runtime-resource handler error currently emitted through `writeProblem`; remove that helper if no longer used.
- Out of scope: application-runtime and application-secret API handlers, pagination, auth/authorization changes, `.github/**`, and unrelated CI workflow or catalog changes. Exact coverage rows required for this PR may be included in the same PR, coordinated with the shared-catalog owner and reviewed against the touched paths.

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

## Coverage dependency reconciliation — 2026-11-30

At #1901 head `028c299f9798a7a9da9dcef19c25ff84a11791ea`, its candidate catalog does not contain exact rows for `internal/apierror/error.go` or `internal/runtimeresourceapi/handler.go`; therefore the earlier assumption above that these two rows will necessarily land through that current #1901 candidate is not supported. Merged #1894 permits additive coverage for changed unowned paths in the same PR. Coordinate the two path-specific rows and their actual focused surfaces with the current shared-catalog owner, while preserving #1914 and #1901 work; review completeness and run the applicable focused checks at the final exact head. This is not a waiver, qualification, ownership transfer or merge. Recheck current heads and catalog before any edit because Codeman is active.

## Coverage update — 2026-11-30

Since the earlier `028c299` observation, #1901 advanced to `89b9c755a6d2b04553d75d04074d09ef4ee62880`, and its candidate catalog now contains exact rows for `internal/apierror/error.go` and `internal/runtimeresourceapi/handler.go`. Those rows are not yet on develop; they declare Docker and Podman Data-Capabilities surfaces, whose relevance and cost for #1914 need review. Same-PR additive coverage remains technically possible if coordinated with the current catalog owner; do not assume that waiting for #1901 is the only route or trigger an unnecessary large run. This observation does not qualify either PR or alter ownership.

## Preserved dependency record

PR #1914 needs two coverage rows, a reviewed focused selection and exact-head checks. #1901 now carries proposed rows but they are not merged; coordinate without unnecessary serialization.
