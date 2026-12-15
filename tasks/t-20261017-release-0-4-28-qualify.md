---
id: t-20261017-release-0-4-28-qualify
card_number: "0428-005"
card_short_title: "complete required candidate"
type: acceptance
areas: [release]
release: v0.4.28
version: v0.4.28
release_stage: qualify
parent: v0.4.28
owner: ""
kanban_lane: ready
kanban_summary: Obtain complete release-boundary validation for the frozen candidate.
kanban_status: planned
kanban_title: "0428-005 · complete required candidate"
priority: normal
depends_on: [t-20261017-release-0-4-28-prepare]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-28-qualify · v0.4.28 · Pre-release: complete required candidate checks #task #release/v0-4-28 #status/planned #view/ready #area/release #kind/acceptance
    <!-- generated:card -->
    **Priority:** normal  
    **Prerequisites accepted**  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-prepare](t-20261017-release-0-4-28-prepare.md)  
**Required by:** [t-20261017-release-0-4-28-publish](t-20261017-release-0-4-28-publish.md)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Obtain complete release-boundary validation for the frozen candidate.

## Scope and acceptance

- Require accepted preparation and explicit Maintainer authorization for the complete pre-release. Record that authorization and exact candidate/ecosystem matrix before dispatch.
- Use one regular `release/v0.4.28` → `main` promotion PR. A draft can hold the frozen candidate; only make it ready after explicit full-run authorization. The existing `PR · Main release checks` job must pass on its exact head. Inspect existing runs; do not dispatch a second full run beside that PR.
- Diagnose actual failures with affected checks only. The final qualification proves all required checks for one frozen candidate. Retain the output bundle the selected workflow already produces: archives, OCI archive and the same-run identity containing the tag, PR, head, target, tree, Demo SHA and archive hashes. This proves artifact identity, not authorization, and cannot substitute for missing CI or provenance.
- Targeted/selected runs cover only their chosen scope. Complete validation executes every required test on the frozen ecosystem sources through normal workflow dependencies; no separate approval payload is generated. A changed candidate, pin or tree invalidates the previous handoff; retest affected work before submitting the newly frozen candidate.
- Deliver exact approval origin, candidate/consumer SHAs, complete coverage, accepted exceptions if any and remaining failures. Do not claim release-ready with required coverage missing. No promotion or tagging under this card.

### Versioned runtime image correction

- Before qualification, the responsible Core release workflow owner must provide evidence in the regular Core release PR that the pre-release candidate build produces BuildKit provenance for each platform, bound to its manifest digest, and a signed SLSA attestation bound to the candidate OCI index digest. Use evidence from the immutable candidate build itself, before the separately authorized publication and package tagging.
- Record the immutable v0.4.28 candidate's full Core source SHA and runtime OCI index digest. Resolve the `linux/amd64` and `linux/arm64` manifests from that index and record their digests.
- Verify that both platforms' `org.opencontainers.image.revision` labels and packaged `baha` commits equal the candidate source SHA.
- Verify the signed SLSA attestation against the expected Core runtime workflow identity for the candidate, including its signer, issuer and ref. The attestation's subject digest must equal the candidate OCI index digest.
- Verify each platform's BuildKit provenance. Its subject digest must equal that platform's manifest digest from the index, and its source revision must equal the same candidate source SHA.
- Fail qualification if any required identity, digest or source value is missing, ambiguous or mismatched. Record the results against the immutable candidate for [0427-010 closeout](t-20261017-release-0-4-27-verify.md). Promotion, tagging and publication require separate authorization.

## Required checks

Normal required-job result checks and actual Docker/rootless Podman/consumer test execution. Not-required is justified, never synthetic PASS; no repeat whole matrix merely because one gate failed.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#qualify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Approved binding recovery

The [v0.4.28 recovery rule](../RELEASE_WORKFLOW.md#v0428-artifact-binding-recovery) applies to the green exact-source qualification run whose final artifact-binding job was skipped. [0428-458](t-20261215-recover-release-artefact-binding.md) tracks the focused verifier. This recovery requires the original successful qualification and the real Main release check on the exact recovery-only promotion tree.
