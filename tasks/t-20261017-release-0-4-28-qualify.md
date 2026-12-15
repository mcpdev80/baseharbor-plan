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
kanban_lane: closed
kanban_summary: Obtain complete release-boundary validation for the frozen candidate.
kanban_status: closed
kanban_title: "0428-005 · complete required candidate"
priority: normal
depends_on: [t-20261017-release-0-4-28-prepare]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49486185667", "https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152376908767", "https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152377200877"]
---

- [x] t-20261017-release-0-4-28-qualify · v0.4.28 · Pre-release: complete required candidate checks #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152376908767), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152377200877)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-prepare](t-20261017-release-0-4-28-prepare.md)  
**Required by:** [t-20261017-release-0-4-28-publish](t-20261017-release-0-4-28-publish.md)  
**Owner:** unassigned  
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

## Verified qualification and recovery

- Original qualification run [49486185667](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667) passed the selected product checks including Docker and Podman bootstrap, lifecycle and recovery. The packaged source is `1e50fd9e560758daa01632b22583ebf7b77e130c`, tree `df006c51ae1f8b647413a09c13d233f6113e656c`. The signed qualifying integration is `673bb114b0774e217f8491621f5eac2277fe0258`. Demo is `1dbe4f036a9fa15d9d67ae4c4b80aff75f450fa4`.
- The approved recovery passed the [hosted artifact and tree verification](https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152376908767) and [protected Main check](https://github.com/mcpdev80/baseharbor/actions/runs/49496843515/job/152377200877) for promotion head `daf69e9b81b15ab10fc5cfb07e0b93d4a0a79726`, recovery tree `1e449a39df10b4755d8e80e516903730d512d504`. The five changed paths are limited to the two workflows, verifier and focused tests. The product qualification was preserved and the full qualification job was not repeated.
- The original archive checklist SHA-256 is `58fd7ac212a9c46cd2bacfa1e815f93fe288dfdb81f909540047e7b29be4d280`. The OCI archive SHA-256 is `bc6d12eca5bccd10ac9ef91874812c549db185aa2ec7298c7ab37e9104d9603e`. Both Linux CLI archives reported version `0.4.28` and the qualified source commit.
- The signed OCI index digest is `sha256:c22f1c0c11e73af81bdb2e2f87549763dfaed42910413d8a629cc7af305f0e0f`. BuildKit provenance binds the Linux amd64 manifest `sha256:807cdb21bf8d347260fa19b75989e5d12cbaf6be21241515d6ef1d9bcb3aabc3` and arm64 manifest `sha256:ea63230ce25c807a48750b7619691531fa6bbbf12b88beabaf4fb07d627e7c04` to the same qualified source.
