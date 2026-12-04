---
id: t-20261128-hunt48-source-transfers-contract
card_number: 0428-346
card_short_title: source-transfer contract
aliases: []
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: review
kanban_lane: review
kanban_summary: "Correct the source-transfer contract on existing PR #1879 in both English and German so its authentication statuses match the…"
kanban_title: 0428-346 · source-transfer contract
priority: normal
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1879"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
merge_heads: ["mcpdev80/baseharbor#1879@6e1bdff5680b8cb78d1bbfdec729d8fdc943148a"]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1879", "https://github.com/mcpdev80/baseharbor/actions/runs/46886067661", "https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31", "https://github.com/mcpdev80/baseharbor/actions/runs/47326193598", "https://github.com/mcpdev80/baseharbor/commit/2559ee8126b0970a4b3624cc0f8941b568759ac3"]
---

- [ ] t-20261128-hunt48-source-transfers-contract · 0428 hunt H-V48: machine source-transfers routes registered but absent from machine-http-v1 contract #task #release/v0-4-28 #status/review #view/review #kind/task
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor#1879](https://github.com/mcpdev80/baseharbor/pull/1879)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1879), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46886067661), [proof 3](https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598), [proof 5](https://github.com/mcpdev80/baseharbor/commit/2559ee8126b0970a4b3624cc0f8941b568759ac3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Priority:** normal  
**PRs:** [baseharbor#1879](https://github.com/mcpdev80/baseharbor/pull/1879)  
**Source:** 
<!-- /generated:links -->


## Goal

Correct the source-transfer contract on existing PR #1879 in both English and German so its authentication statuses match the current handler, and add an executable regression for a TLS request without a verified operator identity.

## Scope

- In scope: `docs/spec/machine-http-v1.md`, its paired German mirror `docs/de/spec/machine-http-v1.md`, and `internal/machinehttp/source_transfer_test.go` only.
- Preserve the current handler behavior: plaintext HTTP returns 426; TLS without a verified identity returns 401; policy denial remains 403. Correct both paired contracts without losing required literal technical details, and add a handler-level regression for the TLS/no-identity case.
- Do not change production handler behavior unless the regression proves the measured contract wrong; any such finding returns to Luna for a separate scope decision.
- Out of scope: `scripts/pr-gate-coverage.json`, `.github/**`, other product files, broader source-transfer behavior, runtime changes, merge or acceptance. Keep PR #1879's existing coverage row untouched; it remains part of that same PR and is coordinated with 0428-351's catalog reservation.

## Acceptance

- Both paired contracts state distinct results for plaintext (426), TLS without verified identity (401), and policy denial (403), and pass the documentation integrity audit.
- `TestSourceTransferHTTPSRequiresVerifiedIdentity` sends a TLS request with a valid source-transfer manifest and no identity, and asserts HTTP 401; the existing plaintext assertion remains 426.
- Changes are committed to the existing PR #1879 branch without modifying its catalog row or overlapping the separate 0428-343 product worktree.
- Focused Hosted `PR · Go unit · packages` executes `go test ./internal/machinehttp` on the exact new head after the shared catalog row is available from the trusted base. Record exact head, run and result; do not trigger a full CI matrix.

## Required checks

- Test binding: normal package discovery, `internal/machinehttp.TestSourceTransferHTTPSRequiresVerifiedIdentity` and existing `TestSourceTransferAuthenticatedHTTPSDeltaAndHashGate` -> `PR · Go unit · packages` -> changed Go package path on PR -> exact-head Hosted result.
- No local test runs. Do not trigger Hosted CI before the base catalog dependency is resolved; implementation may proceed while 0428-351 owns the shared catalog integration.

## Dependencies and file ownership

- Owned files or areas: `docs/spec/machine-http-v1.md`, `docs/de/spec/machine-http-v1.md`, `internal/machinehttp/source_transfer_test.go`
- Shared files: `scripts/pr-gate-coverage.json` remains reserved to 0428-351 until it lands; do not edit or reset it.
- Active claims checked 2026-12-02: no live w392 session and no worktree for PR #1879's branch. The separate `lane-0428-343-product` worktree is preserved; its changed files are disjoint from this scope.

## Handoff

- Existing PR #1879 is OPEN at head `692efd1ea8e97acc335f5bdd8ea0c0a71812327a`; its latest run `46880827912` failed required `documentation-audit`, `PR · Candidate-added checks`, and `PR Selected Checks`. The German mirror is now in scope to fix the audit failure. `scripts/pr-gate-coverage.json` is inherited from 0428-343 and remains shared/reserved to 0428-351; do not edit or revert it. Keep the existing branch and wait for 0428-351 to make the row available from trusted base before focused Go qualification. No merge or acceptance.


## Goal

Correct the source-transfer contract on existing PR #1879 so its authentication statuses match the current handler, and add an executable regression for a TLS request without a verified operator identity.

## Scope

- In scope: `docs/spec/machine-http-v1.md`, `docs/de/spec/machine-http-v1.md`, and `internal/machinehttp/source_transfer_test.go` only.
- Preserve current handler behavior: plaintext HTTP returns 426; TLS without verified identity returns 401; policy denial remains 403. Correct the contract's conflation and add a handler-level regression for TLS without identity.
- Do not change production handler behavior unless the regression disproves the measured behavior; return any such finding to Luna for a separate scope decision.
- Out of scope: `scripts/pr-gate-coverage.json`, `.github/**`, other product files, runtime changes, merge or acceptance. Keep PR #1879's existing coverage row untouched; it remains part of that same PR and is coordinated with 0428-351's catalog reservation.

## Acceptance

- Both paired contracts state distinct results for plaintext (426), TLS without verified identity (401), and policy denial (403), and pass the documentation integrity audit.
- `TestSourceTransferHTTPSRequiresVerifiedIdentity` sends a TLS request with a valid source-transfer manifest and no identity, and asserts HTTP 401; the existing plaintext assertion remains 426.
- Commit to the existing PR #1879 branch, changing only the two owned paths and preserving its coverage row.
- The focused Hosted `PR · Go unit · packages` check executes `go test ./internal/machinehttp` on the exact new head after the shared catalog row is available from trusted base. Record exact head, run and result; no full CI matrix.

## Required checks

- Test binding: `internal/machinehttp.TestSourceTransferHTTPSRequiresVerifiedIdentity` and existing `TestSourceTransferAuthenticatedHTTPSDeltaAndHashGate` -> `PR · Go unit · packages` -> changed Go package path on PR -> exact-head Hosted result.
- No local tests. Do not trigger Hosted CI before the trusted base can resolve the existing catalog row; implementation proceeds independently while 0428-351 owns the shared file.

## Dependencies and file ownership

- Owned files or areas: `docs/spec/machine-http-v1.md`, `docs/de/spec/machine-http-v1.md`, `internal/machinehttp/source_transfer_test.go`
- Shared files: `scripts/pr-gate-coverage.json` remains reserved to 0428-351; do not edit or reset it.
- Live-claim check 2026-12-02: no w392 session and no worktree for PR #1879's branch. The separate `lane-0428-343-product` worktree is preserved; its changed files are disjoint from this scope.

## Handoff

- Existing PR #1879 is OPEN at head `7d3ca40a485cdc1162c41dd98736aa33a448777b`, base `ea5218d72e263f21e79853b679af50074dab8c25`. Work only in the two listed paths, preserve the existing branch and catalog row, and report exact diff plus focused Hosted result when eligible.


## Historical PO disposition — V2 3233/3236 (2026-12-02; catalog hold superseded)

The German mirror correction is complete on PR #1879 head `ad4db5cd6b090a408f79f90195cfb6eeaed8e286`. Terminal run `46886067661` confirms `documentation-audit` SUCCESS and `PR · Affected Go packages` SUCCESS; `PR · Candidate-added checks` and `PR Selected Checks` fail only because trusted-base declarations for `atomic/docker/data-capabilities` remain unresolved under 0428-351/#1901. Worker evidence and END_BLOCKED record are preserved at `coordinator/evidence/handoff-2026-12-02/w626-346-source-transfer-de-mirror.md` and `w626-346-endblocked-record.md`; w626 is released.

Decision: keep PR #1879 open and unaccepted. Clear the released worker owner and set 0428-346 to `wait` with dependency on 0428-351. Once 0428-351 is accepted and the trusted-base declaration is present, the existing dependency will promote 0428-346 back to Ready; rerun the focused package gate against the then-current exact head. Do not edit the shared catalog row from this card.

## Resolved catalog hold; remaining qualification — 2026-12-04

The 2026-12-02 wait for 0428-351/#1901 is historical and resolved. #1901 merged as `e2d6abec6ee343a7acb40c553b129eba4c58620b` and its Core and Plan runs passed. Earlier #1879 run `46886067661` passed documentation and affected Go packages and failed candidate and required checks before the routing work.

Core #1940 and #1958 integrated the 0428-422 route. [PR #1879](https://github.com/mcpdev80/baseharbor/pull/1879) merged to Develop at `2559ee8126b0970a4b3624cc0f8941b568759ac3` after [run 47326193598](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598) passed on exact head `6e1bdff5680b8cb78d1bbfdec729d8fdc943148a`. Independent review confirmed the English and German contracts and the handler-level assertions for 426 transport, 401 identity and 403 policy denial. The affected `internal/machinehttp` package passed, including its source-transfer tests. Both the actual trusted Docker and actual candidate rootless Podman Data Capabilities jobs passed, as did the required aggregate. This Review records the exact product head for the merge witness.
