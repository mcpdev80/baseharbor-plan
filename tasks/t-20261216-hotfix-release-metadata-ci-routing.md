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
prs: [mcpdev80/baseharbor#2105]
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
early: true
---

- [ ] t-20261216-hotfix-release-metadata-ci-routing · Validate the first hotfix release catalog and Demo source pin #task #release/v0-4-28-1 #status/active #view/active #area/ci #area/release #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2105](https://github.com/mcpdev80/baseharbor/pull/2105)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2105](https://github.com/mcpdev80/baseharbor/pull/2105)  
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
