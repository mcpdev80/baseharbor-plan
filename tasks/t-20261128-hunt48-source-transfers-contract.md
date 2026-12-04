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
kanban_status: closed
kanban_lane: closed
kanban_summary: Document the source-transfer authentication statuses in English and German and prove the handler behavior with focused…
kanban_title: 0428-346 · source-transfer contract
priority: normal
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1879"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1879@6e1bdff5680b8cb78d1bbfdec729d8fdc943148a"]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1879", "https://github.com/mcpdev80/baseharbor/actions/runs/46886067661", "https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31", "https://github.com/mcpdev80/baseharbor/actions/runs/47326193598", "https://github.com/mcpdev80/baseharbor/commit/2559ee8126b0970a4b3624cc0f8941b568759ac3"]
---

- [x] t-20261128-hunt48-source-transfers-contract · 0428 hunt H-V48: machine source-transfers routes registered but absent from machine-http-v1 contract #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1879](https://github.com/mcpdev80/baseharbor/pull/1879)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1879), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46886067661), [proof 3](https://github.com/mcpdev80/baseharbor/commit/09247746d7d78f7caff18541440e3451cdc0cc31), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598), [proof 5](https://github.com/mcpdev80/baseharbor/commit/2559ee8126b0970a4b3624cc0f8941b568759ac3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1879](https://github.com/mcpdev80/baseharbor/pull/1879)  
**Source:** 
<!-- /generated:links -->



## Goal

Document the source-transfer authentication statuses in English and German and prove the handler behavior with focused regressions in the existing Core PR #1879.

## Scope

- Update `docs/spec/machine-http-v1.md`, `docs/de/spec/machine-http-v1.md`, and `internal/machinehttp/source_transfer_test.go`.
- Preserve production behavior, the existing PR's coverage row, and the separate 0428-343 worktree. Keep shared routing and workflow changes under 0428-422.

## Acceptance and checks

- The English and German contracts distinguish HTTP 426 for plaintext, HTTP 401 for TLS without a verified operator identity, and HTTP 403 for a verified identity denied by policy.
- `TestSourceTransferTransportAndIdentityCodes` exercises those handler paths. `TestSourceTransferAuthenticatedHTTPSDeltaAndHashGate` covers the authenticated transfer and digest contract, and `TestSourceTransferRoutesContracted` checks the documented routes.
- The documentation audit, normal affected-Go discovery for `internal/machinehttp`, and the selected Docker and rootless Podman Data Capabilities checks pass on the same PR head. Use the existing focused CI routes.

## Historical implementation handoffs — 2026-12-02

At head `692efd1ea8e97acc335f5bdd8ea0c0a71812327a`, [run 46880827912](https://github.com/mcpdev80/baseharbor/actions/runs/46880827912) failed documentation audit, candidate checks and the required aggregate. The German mirror entered scope to fix the audit. Earlier head `7d3ca40a485cdc1162c41dd98736aa33a448777b` targeted `ea5218d72e263f21e79853b679af50074dab8c25`. The branch and same-PR coverage row were preserved during implementation, while 0428-351 owned the shared catalog reservation. The earlier live-claim check found no w392 session or worktree for that branch; the distinct 0428-343 worktree was preserved.

## Historical PO disposition — V2 3233/3236 (2026-12-02; catalog hold superseded)

The German mirror correction is complete on PR #1879 head `ad4db5cd6b090a408f79f90195cfb6eeaed8e286`. Terminal run `46886067661` confirms `documentation-audit` SUCCESS and `PR · Affected Go packages` SUCCESS; `PR · Candidate-added checks` and `PR Selected Checks` fail only because trusted-base declarations for `atomic/docker/data-capabilities` remain unresolved under 0428-351/#1901. Worker evidence and END_BLOCKED record are preserved at `coordinator/evidence/handoff-2026-12-02/w626-346-source-transfer-de-mirror.md` and `w626-346-endblocked-record.md`; w626 is released.

Decision: keep PR #1879 open and unaccepted. Clear the released worker owner and set 0428-346 to `wait` with dependency on 0428-351. Once 0428-351 is accepted and the trusted-base declaration is present, the existing dependency will promote 0428-346 back to Ready; rerun the focused package gate against the then-current exact head. Do not edit the shared catalog row from this card.

## Catalog resolution and protected merge — 2026-12-04

The 2026-12-02 wait for 0428-351/#1901 is historical and resolved. #1901 merged as `e2d6abec6ee343a7acb40c553b129eba4c58620b` and its Core and Plan runs passed. Earlier #1879 run `46886067661` passed documentation and affected Go packages and failed candidate and required checks before the routing work.

Core #1940 and #1958 integrated the 0428-422 route. [PR #1879](https://github.com/mcpdev80/baseharbor/pull/1879) merged to Develop at `2559ee8126b0970a4b3624cc0f8941b568759ac3` after [run 47326193598](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598) passed on exact head `6e1bdff5680b8cb78d1bbfdec729d8fdc943148a`. Independent review confirmed the English and German contracts and the handler-level assertions for 426 transport, 401 identity and 403 policy denial. The [affected Go check](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598/job/145017959523) passed for `internal/machinehttp`, including its source-transfer tests. The `Run runtime gate` step passed in the [trusted Docker Data Capabilities job](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598/job/145018913870) and the [candidate rootless Podman Data Capabilities job](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598/job/145018913677). The [required aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/47326193598/job/145028901983) passed.

The [published review validation](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47330910469) passed. The live merge witness confirms the exact reviewed head and Develop merge. This accepts the English and German source-transfer contract and the focused handler regressions under 0428-346.
