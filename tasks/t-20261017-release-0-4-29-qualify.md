---
id: t-20261017-release-0-4-29-qualify
card_number: "0429-013"
card_short_title: "complete required candidate"
type: acceptance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: qualify
parent: v0.4.29
owner: ""
kanban_lane: planned
kanban_summary: Obtain complete release-boundary validation for the frozen candidate.
kanban_status: planned
kanban_title: "0429-013 · complete required candidate"
priority: normal
depends_on: [core-817, t-20261017-release-0-4-29-prepare, t-20261122-r29-target-policy-source-ingress-attestation-design]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-29-qualify · v0.4.29 · Pre-release: complete required candidate checks #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [core-817](core-817-audit-host-portability-architecture.md), [t-20261017-release-0-4-29-prepare](t-20261017-release-0-4-29-prepare.md), [t-20261122-r29-target-policy-source-ingress-attestation-design](t-20261122-r29-target-policy-source-ingress-attestation-design.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [core-817](core-817-audit-host-portability-architecture.md), [t-20261017-release-0-4-29-prepare](t-20261017-release-0-4-29-prepare.md), [t-20261122-r29-target-policy-source-ingress-attestation-design](t-20261122-r29-target-policy-source-ingress-attestation-design.md)  
**Required by:** [t-20261017-release-0-4-29-publish](t-20261017-release-0-4-29-publish.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Obtain complete release-boundary validation for the frozen candidate.

## Scope and acceptance

- Require accepted preparation, the platform audit, the scoped design deliverable and explicit Maintainer authorization for the complete pre-release. Record that authorization and exact candidate/ecosystem matrix before dispatch.
- Use the existing pre-release workflow, canonical release requirements and original test owners. Inspect queued/running equivalent runs first; do not create a duplicate full run or a new proof system.
- Fix demonstrated failures and rerun only the failed or affected checks during diagnosis. Normal job results determine success; no manifests, evidence reuse or completed-run/job re-verification.
- Targeted/selected runs cover only their chosen scope. Complete validation executes every required test on the frozen ecosystem sources through normal workflow dependencies. No release-approved.json or other approval payload is required.
- Deliver exact approval origin, candidate/consumer SHAs, complete coverage, accepted exceptions if any and remaining failures. Do not claim release-ready with required coverage missing. No promotion or tagging under this card.

## Required checks

Normal required-job result checks and actual Docker/rootless Podman/consumer test execution. Not-required is justified, never synthetic PASS; no repeat whole matrix merely because one gate failed.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#qualify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Run the one existing full candidate qualification only once for a frozen candidate. Use its actual job outcomes; use targeted diagnosis for affected failures, never another helper PR. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.
