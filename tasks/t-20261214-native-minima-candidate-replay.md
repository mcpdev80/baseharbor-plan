---
id: t-20261214-native-minima-candidate-replay
card_number: "0428-435"
card_short_title: "retain exact native minima"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Candidate validation uses the exact native coverage additions already admitted by the Trusted Plan. The required candidate check…
kanban_title: "0428-435 · retain exact native minima"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2020]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2020@deb52a1b6a401476590c82df63b5f05c3d74bafb"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49270521887", "https://github.com/mcpdev80/baseharbor/commit/d5219321ddc8c42a6155e0c10b7f00bb74306b9f"]
---

- [x] t-20261214-native-minima-candidate-replay · CI retains exact native minima in candidate validation #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2020](https://github.com/mcpdev80/baseharbor/pull/2020)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49270521887), [proof 2](https://github.com/mcpdev80/baseharbor/commit/d5219321ddc8c42a6155e0c10b7f00bb74306b9f)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261116-r28-bug-provider-discovery](t-20261116-r28-bug-provider-discovery.md), [t-20261211-impact-consent-gate-source-mapping](t-20261211-impact-consent-gate-source-mapping.md), [t-20261214-app-secret-native-qualification](t-20261214-app-secret-native-qualification.md), [t-20261214-environment-wizard-native-admission](t-20261214-environment-wizard-native-admission.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2020](https://github.com/mcpdev80/baseharbor/pull/2020)  
**Source:** 
<!-- /generated:links -->

## Goal

Candidate validation uses the exact native coverage additions already admitted by the Trusted Plan. The required candidate check can validate an admitted change while preserving every trusted gate and executor obligation.

## Scope

- Update the existing candidate validation driver, the PR gate planner and their focused regression tests in a single BaseHarbor PR.
- Use the existing Trusted Plan artifact and verified Git revisions. The existing independent admission rule, required workflow jobs, gate definitions, product source and release workflows stay as published.
- The affected consumers are [BaseHarbor #1880](https://github.com/mcpdev80/baseharbor/pull/1880) and [BaseHarbor #2003](https://github.com/mcpdev80/baseharbor/pull/2003). Their independent reviews and native coverage requirements apply to their own exact candidates.

## Acceptance

- Candidate validation matches the Trusted Plan's base, head and integration revisions. Replay only the exact additions admitted for the changed production paths by the Trusted Plan.
- Reject missing, stale or altered admissions and candidate snapshots that differ from the verified integration. Preserve all trusted coverage and the existing behavior for PRs without additions.
- Reproduce the failing advisory check and verify that the corrected path keeps the selected Docker data-capabilities route for #1880 and both Docker and rootless Podman coreless-lifecycle routes for #2003. The focused CI-only correction requires no native qualification of its own. Runtime verification remains on the two product cards.
- Record the exact correction head, successful required hosted checks and acceptance under the Core repository’s delegated Maintainer policy.

## Required checks

- **Test binding** — Existing required planner suite. `ApprovedSamePRAdvisoryContract.test_exact_native_minima_are_replayed_from_committed_snapshots` and `ApprovedSamePRAdvisoryContract.test_advisory_rejects_divergent_trusted_head_before_reading_sources` in `scripts/test_pr_ci_fallback.py` run through `PR · Validation · pr-planner-tests` on a ready PR that changes the candidate driver or planner.
- Verify `PR · Trusted Plan`, the existing same-PR gate contract where selected, and `PR Selected Checks` for the exact correction head. Record the test, selecting path, check, run link and terminal result.

## Public evidence

The candidate validation failure was reproduced locally on the current Develop planner after replaying the inputs both product PRs would have following exact admission. The reproduction is planning evidence. Each product PR still requires its own live admission, CI and review.

The correction in [BaseHarbor #2020](https://github.com/mcpdev80/baseharbor/pull/2020) passed the [selected PR run](https://github.com/mcpdev80/baseharbor/actions/runs/49270521887) at exact head `deb52a1b6a401476590c82df63b5f05c3d74bafb` against Develop `49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49`. Acceptance follows the [Core development process](https://github.com/mcpdev80/baseharbor/blob/49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49/docs/DEVELOPMENT_GUIDELINES.md#development-process).

The delegated Maintainer accepted the green correction and merged it as [Develop commit d5219321](https://github.com/mcpdev80/baseharbor/commit/d5219321ddc8c42a6155e0c10b7f00bb74306b9f). The merge tree matches the tested integration tree. The two consuming PRs continue through their own exact-candidate checks and admissions.
