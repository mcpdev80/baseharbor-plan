---
id: t-20261216-hotfix-release-metadata-ci-routing
type: bug
areas: [ci, release]
release: v0.4.28.1
version: ""
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2105", "mcpdev80/baseharbor#2113", "mcpdev80/baseharbor#2114"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49721012232/job/153164453213", "https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c"]
early: true
---

- [x] t-20261216-hotfix-release-metadata-ci-routing · Validate the first hotfix release catalog and Demo source pin #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #area/release #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2105](https://github.com/mcpdev80/baseharbor/pull/2105), [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113), [baseharbor#2114](https://github.com/mcpdev80/baseharbor/pull/2114)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232/job/153164453213), [proof 2](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2105](https://github.com/mcpdev80/baseharbor/pull/2105), [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113), [baseharbor#2114](https://github.com/mcpdev80/baseharbor/pull/2114)  
**Source:** 
<!-- /generated:links -->

## Goal

Allow the required release-preparation metadata for a four-part hotfix to pass protected CI with the real immutable Demo pin checked by the existing verifier.

## Reproduction and scope

- The protected v0.4.28.1 line inherits the v0.4.28 active mapping. A local preview of the required v0.4.28.1 catalog and its first Demo pin fails because the planner only accepts a standalone modified pin.
- Removing the pin leaves a second reproducible failure. The native planner rejects an otherwise identical source coverage catalog when its release label changes to the registered hotfix.
- Limit rollover to the exact child release and trusted inherited catalog. Keep existing mappings, validators and required gates. Dropping, changing or adding runtime ownership through the metadata rollover must stay blocked. Reject stale, forged and unrelated candidates.
- The first hotfix pin still requires one immutable, resolvable commit from the Demo repository. Existing release pins retain the normal standalone modify policy. This task does not start pre-release qualification.

## Required checks

- **Test binding:** existing PR planner and native executor regression checks. Cover the exact catalog-label rollover, an altered coverage row, a wrong release branch, an unrelated product change, and initial metadata routing with mandatory Demo pin validation.
- Verify protected CI on the later release-preparation candidate for the actual Core/Demo pair and record the precise result.

## Public status history and evidence

- 2026-12-16: Two independent planner rejections reproduced in local policy previews while preparing the exact v0.4.28.1 release metadata. Track the correction alongside, but separately from, the [hotfix CI efficiency card](t-20261216-hotfix-ci-integration-efficiency.md).

- 2026-12-16: [Core #2105](https://github.com/mcpdev80/baseharbor/pull/2105) routes the registered initial hotfix pin to exact Demo validation and verifies unchanged inherited coverage before a release-label rollover. The local scope preview selects documentation, CI policy and pin validation without runtime jobs. The protected policy and exact metadata candidate are still pending.

- 2026-12-16: [Core #2105](https://github.com/mcpdev80/baseharbor/pull/2105) passed the protected [planner and workflow checks](https://github.com/mcpdev80/baseharbor/actions/runs/49708407117) and merged at `26c8b8ce5449a0e10e66dfa0c6b98e122aa08c85`. The real Demo pin and catalog metadata will be tested together after the product candidate is complete.

- On 2026-12-16, the [hosted trusted PR planner](https://github.com/mcpdev80/baseharbor/actions/runs/49719100102/job/153158024673) rejected the first metadata candidate because it reads the protected v0.4.28 mapping while the supplied exact integration catalog carries v0.4.28.1. The native exception alone could not admit the candidate.
- [Core #2114](https://github.com/mcpdev80/baseharbor/pull/2114) adds the durable transition in the existing trusted planner. Technical self-review replayed the actual integration tree with the protected parent mapping and exact candidate coverage. The planner selected the immutable Demo pin, strict EN/DE docs and candidate Pages. The native matrix was empty. Regression tests reject unrelated paths and altered mapping or coverage. The protected policy and updated metadata run are tracked separately.

- On 2026-12-16, the [hosted planner fix](https://github.com/mcpdev80/baseharbor/actions/runs/49719807813) passed and [merged](https://github.com/mcpdev80/baseharbor/commit/4e7992e5d9776d62c2df4ae6ea7d3d046db154f8). The rerun passed the trusted planner, native planner, strict EN/DE documentation and Pages candidate checks. The dedicated pin job exposed a separate lost matrix field. That issue is tracked in [validation release scope](t-20261216-hotfix-ci-validation-matrix-scope.md). The exact Demo SHA resolves through a direct invocation of the same validator.

- On 2026-12-16, The exact metadata candidate passed. The dedicated verifier received `v0.4.28.1` from the trusted matrix and successfully resolved Demo `7322fa6ee21f4c74f549c4243581bd5b5a28a750`. [Protected metadata checks](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232) · [Core witness](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c)
