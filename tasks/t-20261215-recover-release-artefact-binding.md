---
id: t-20261215-recover-release-artefact-binding
card_number: "0428-458"
card_short_title: "Recover artifact binding"
type: task
areas: [ci]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: Recover the missing release artifact binding from successful run 49486185667. Keep the existing tested artifact bytes and use…
kanban_title: 0428-458 · Recover artifact binding
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2069"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49486185667/job/152361555110", "https://github.com/mcpdev80/baseharbor/actions/runs/49486185667/job/152361556603"]
---

- [ ] t-20261215-recover-release-artefact-binding · Recover the v0.4.28 release artifact binding #task #release/v0-4-28 #status/active #view/active #area/ci #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2069](https://github.com/mcpdev80/baseharbor/pull/2069)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667/job/152361555110), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667/job/152361556603)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Priority:** high  
**PRs:** [baseharbor#2069](https://github.com/mcpdev80/baseharbor/pull/2069)  
**Source:** 
<!-- /generated:links -->

## Goal

Recover the missing release artifact binding from successful run 49486185667. Keep the existing tested artifact bytes and use the single protected promotion PR.

## Acceptance

- The protected Main release check verifies the original PR, candidate and integration, successful required jobs and the exact recovery-only tree delta.
- Independently verify the original archives, checksums, signed OCI index and per-platform BuildKit provenance. The tag workflow verifies the new protected Main check and original artifact evidence before publishing.
- Fail closed on a product change, wrong candidate or Demo pin, missing or failed qualification, changed artifact or invalid signature.

## Required checks

- **Test binding:** Existing CI executor and workflow routing checks. The focused regression runs in `test_frozen_candidate_promotion.py`. The promotion additionally executes the recovery verifier on the actual run and artifacts. No additional product runtime matrix is needed for this workflow-only delta.
