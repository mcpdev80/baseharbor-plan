---
id: t-20261128-hunt48-runtime-pagination-contract
card_number: 0428-344
card_short_title: runtime list pagination
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-344 · runtime list pagination
priority: ""
depends_on: [t-20261128-hunt48-unify-runtime-error-envelope]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1986"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md", "https://github.com/mcpdev80/baseharbor/pull/1871", "https://github.com/mcpdev80/baseharbor/pull/1872"]
kanban_scope: ["spec/runtime-api/v1/openapi.yaml", "docs/reference/runtime-resource-api.md", "EN/DE API reference and focused pagination contract checks"]
kanban_acceptance: ["Finish the existing bounded pagination contract for GET /runtime/v1/capabilities. Check the current develop handler, tests and docs/spec/runtime-list-pagination-v1.md first; do not reimplement runtime behavior that already exists.", "Align the OpenAPI and EN/DE runtime-resource API reference with the observed page and page_size parameters and pagination response object. Add or adjust focused contract coverage as needed. Do not edit unrelated endpoints or CI policy.", "Keep 0428-343 as the prerequisite. Its accepted #1914 precedes this implementation. Use one PR for this card after checking that no current implementation PR owns it; independent review and required CI remain mandatory."]
merge_heads: [mcpdev80/baseharbor#1986@75b193cf395bc6810125c4e6bb439b0d0bc5aa0f]
---

- [x] t-20261128-hunt48-runtime-pagination-contract · 0428 hunt H-V48: runtime API list endpoints have no pagination contract #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1986](https://github.com/mcpdev80/baseharbor/pull/1986)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1871), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1872)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1986](https://github.com/mcpdev80/baseharbor/pull/1986)  
**Source:** 
<!-- /generated:links -->

## Owner decision — 2026-11-25

Before v1.0, BaseHarbor may make breaking API-contract changes; no migration or backward-compatibility shim is required. Define an explicit bounded pagination contract for runtime list endpoints and update the specification, EN/DE documentation, and focused contract tests in the same change.

## Claim-gap receipt (2026-11-27)

- At the 2026-11-27 receipt, Plan PR #156 was open at head 607e98e8aebd72b6f1d3cce8b19b2cdc51d3769d; it contributes the baseline Akte file only. The task’s prior blocked reason referred to an earlier failed #1872 run; #1871 and #1872 are now merged, but this card is not being marked accepted from those merges alone. That historical receipt did not close #156.


## Dependency and readiness correction — 2026-11-30

This card shares `spec/runtime-api/v1/openapi.yaml` and `docs/reference/runtime-resource-api.md` with 0428-343. It is therefore not dispatchable until 0428-343 has landed and its shared contract files are available on `develop`. The linked PRs #1871/#1872 and Plan #156 are historical source context, not this card's implementation PRs.

## Historical evidence preserved — 2026-11-30

Historical Plan #156 catalog investigation is preserved at [w347 evidence](../evidence/2026-11-26/w347-0428-344-baseline/akte.md). Product #1871/#1872 are historical catalog context, not completion of this pagination card; the existing dependency and status remain unchanged.

## Superseded Plan PR disposition — 2026-11-30

Plan PR [#156](https://github.com/mcpdev80/baseharbor-plan/pull/156) was closed after independent review: its original report is preserved on main, and its later catalog work and runs are documented in the w343/w355 reports. The PR head `607e98e8aebd72b6f1d3cce8b19b2cdc51d3769d` and branch history remain available. This was historical catalog work and does not complete this pagination card; its dependency and planned status are unchanged.

## Implementation follow-up

The read-only restriction above was for the prework while 0428-343 owned the shared contract files. 0428-343 is now accepted and [#1914](https://github.com/mcpdev80/baseharbor/pull/1914) is merged. Implement only the remaining pagination contract under the acceptance criteria above.

## Completion evidence

- [PR #1986](https://github.com/mcpdev80/baseharbor/pull/1986) reviewed and accepted at `75b193cf395bc6810125c4e6bb439b0d0bc5aa0f`.
- [Required CI](https://github.com/mcpdev80/baseharbor/actions/runs/48047796974) passed on the reviewed candidate.
- Verified squash merge into develop: [`33d607fd`](https://github.com/mcpdev80/baseharbor/commit/33d607fdb6791f4dc245acd2f55943685508e589).
