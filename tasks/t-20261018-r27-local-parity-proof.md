---
id: t-20261018-r27-local-parity-proof
card_number: "0427-032"
card_short_title: "prove unchanged no-login local"
areas: [acceptance]
type: acceptance
release: v0.4.27
version: ""
parent: v0.4.27
priority: normal
owner: ""
kanban_lane: closed
kanban_summary: Same init/up/status semantics on local Docker and Podman without login/server/bundle; no compulsory services beyond…
kanban_status: closed
kanban_title: "0427-032 · prove unchanged no-login local"
depends_on: [t-20261017-release-0-4-27-updates, t-20261018-r27-public-surfaces, t-20261022-r27-ci-authority]
repos: [mcpdev80/baseharbor-demo]
prs: []
sources: ["mcpdev80/baseharbor#777"]
aliases: []
early: false
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-local-parity-0427-032-2026-11-13.md"]
---

- [x] t-20261018-r27-local-parity-proof · Acceptance: prove unchanged no-login local operation #task #release/v0-4-27 #status/closed #view/closed #board/planned #area/acceptance #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-local-parity-0427-032-2026-11-13.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.27](../releases/v0.4.27.md)  
**Depends on:** [t-20261017-release-0-4-27-updates](t-20261017-release-0-4-27-updates.md), [t-20261018-r27-public-surfaces](t-20261018-r27-public-surfaces.md), [t-20261022-r27-ci-authority](t-20261022-r27-ci-authority.md)  
**Required by:** [t-20261018-r27-video-proof](t-20261018-r27-video-proof.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** none  
**Source:** [baseharbor#777](https://github.com/mcpdev80/baseharbor/issues/777)
<!-- /generated:links -->

## Outcome and acceptance

Same init/up/status semantics on local Docker and Podman without login/server/bundle; no compulsory services beyond requirements. Existing Git auth/checkouts unchanged. Prove local API/direct owner cannot race over same state; collect actual IDs, consumers and cleanup evidence.

## Resolution

2026-11-13: Maintainer narrowed this card's acceptance to proving that the local Docker and Podman application lifecycle works without creating a BaseHarbor user or logging in. The corrected native test passed on both supplied rootless VMs; see the linked runtime report. This acceptance does not claim a separate managed `prod` OIDC flow or a local API/direct-owner concurrency race.

## Inputs and output

Use only accepted predecessor interfaces and the existing authorities identified in [the release plan](../releases/v0.4.27.md). Output: the callable production path described above plus executable positive/negative regressions; a standalone unused adapter is not complete. Refresh actual remote SHAs before implementation.

## Dependencies and file ownership

Demo tests/local-authority-parity/ bounded fixture and test scripts only. These are bounded write reservations, not assertions that proposed files already exist. New interface/type paths are fixed by the contract predecessor before assignment. Never edit another slice's files or use its draft branch. Shared indexes/registrations belong only to `t-20261018-r27-public-surfaces` (documentation navigation belongs to the docs task). If an additional shared write is necessary, update dependencies/ownership before work; do not reconcile competing copies later.

## Required checks

Reuse unaffected verifier-valid local gates; run only changed owner/dispatch cases plus bounded Docker/Podman local smokes. Predecessor CI readiness must identify actual selected test commands, discovery and native fixtures before assignment. Owner implements, runs sufficient selected checks, diagnoses real failures and hands off exact-SHA evidence; no self-qualification or automatic full matrix. Reuse green evidence only through the existing verifier; failed/skipped/missing requirements remain open.

## Standards boundary

[Native delivery and stages](../decisions/2026-10-18-r27-native-delivery-and-stages.md) constrains this slice: reuse native tools/owners, no private release/registry/build/pipeline/controller framework; no default CI or GitOps prerequisite for local work. Runtime-specific unsupported behavior remains explicit.

## Handoff

2026-11-13: Completed by Maintainer acceptance of the bounded no-user, no-login local lifecycle proof. The corrected `TestCorelessFreshWorkloadRuntimeLifecycle` passed on rootless Docker and Podman, with verified cleanup. See the [native VM report](../evidence/v0.4.27-local-parity-0427-032-2026-11-13.md). Managed `prod` OIDC and local API/direct-owner concurrency are outside this accepted card scope.
