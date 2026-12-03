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
kanban_status: planned
kanban_lane: planned
kanban_summary: ""
kanban_title: 0428-344 · runtime list pagination
priority: ""
depends_on: [t-20261128-hunt48-unify-runtime-error-envelope]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md", "https://github.com/mcpdev80/baseharbor/pull/1871", "https://github.com/mcpdev80/baseharbor/pull/1872"]
kanban_scope: ["@read-only"]
kanban_acceptance: ["Independent prework for 0428-344 only: inspect current runtime list endpoints, response types and tests for pagination behavior. Inventory which endpoints return complete collections versus implicit limits, identify a bounded pagination shape and the exact code/spec/doc/test paths that 0428-344 would need after prerequisite 0428-343 lands.", "Keep dependency on 0428-343 unchanged. Treat shared OpenAPI and EN/DE runtime-resource API docs as reserved until 0428-343 lands; make no edits or proposed parallel write. Read-only inspection only; do not run tests or CI, accept, or merge."]
codeman_claim: 7c36a13f-f32c-439c-9035-15b538cdbd56
---

- [ ] t-20261128-hunt48-runtime-pagination-contract · 0428 hunt H-V48: runtime API list endpoints have no pagination contract #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **Waiting for prerequisites**  
    **Needs:** [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1871), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1872)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** none  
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
