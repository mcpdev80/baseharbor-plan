---
id: t-20261213-r28-oci-revision-label
card_number: "0428-433"
card_short_title: "bind OCI revision to source"
type: bug
areas: [release]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Bind the Core runtime image's OCI revision label to its packaged source SHA. The v0.4.27 image reported the workflow SHA in this…"
kanban_title: 0428-433 · bind OCI revision to source
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2005"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2005", "https://github.com/mcpdev80/baseharbor/commit/f964c536e6607e696529d74120b2a54cb221b830", "https://github.com/mcpdev80/baseharbor/actions/runs/49051176465"]
merge_heads: [mcpdev80/baseharbor#2005@cdf59a578215f08c2ebad8bd07c6521e9c116459]
---

- [x] t-20261213-r28-oci-revision-label · Release: bind the OCI revision label to packaged source #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/release #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#2005](https://github.com/mcpdev80/baseharbor/pull/2005)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2005), [proof 2](https://github.com/mcpdev80/baseharbor/commit/f964c536e6607e696529d74120b2a54cb221b830), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49051176465)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#2005](https://github.com/mcpdev80/baseharbor/pull/2005)  
**Source:** 
<!-- /generated:links -->

## Goal

Bind the Core runtime image's OCI revision label to its packaged source SHA. The v0.4.27 image reported the workflow SHA in this label. [0427-010 documents the discrepancy](t-20261017-release-0-4-27-verify.md#live-two-platform-label-reconciliation--2026-12-03).

## Scope

- Target Core v0.4.28 on `release/v0.4.28` from `6c40fab4de9a611bc8da2e834417427a83c01ca5`, the commit behind the unchanged `refs/tags/v0.4.27` (tag object `d940246080791d926780da0b0df32114603b119b`). Use this commit as the sole branch point. Keep v0.4.27 and its published artifacts unchanged.
- Limit implementation to `.github/workflows/pre-release.yml` and `.github/workflows/release.yml` plus required regressions in one Core PR.
- Branch creation, product work, release qualification, promotion, tagging and publication each require separate Owner authorization.

## Acceptance

- Verify the signed attestation's signer, issuer and ref. Bind the checkout and qualified candidate SHA to the source actually packaged. If the attestation cannot explicitly verify the candidate source, add signed source evidence.
- Resolve exactly `linux/amd64` and `linux/arm64` from the OCI index. For each platform, verify that the provenance subject digest matches the indexed manifest and that the BuildKit source revision, OCI revision label and embedded `baha` commit match the packaged candidate SHA.
- Require the regular promotion path to enforce preservation of the qualified OCI index digest. Verify that digest on the signed published image during post-publication verification. A diagnostic run alone cannot satisfy promotion acceptance.
- Fail closed on missing, ambiguous or mismatched identity, source, subject, builder or digest.

## Required checks

- Prove that the changed workflow paths select `ci-executor-tests`, `pr-planner-tests`, `receipt-execution-tests`, `ci-policy` and `ci-actionlint`, with `PR Selected Checks` passing on the exact candidate SHA.
- **Test binding (contract/REQUIRED-set).** Register the regression tests for these invariants in the existing selected check's required test set (the script suite equivalent of `REQUIRED_CLIENT_TESTS`) in the Core PR. Record each exact test, its fixture, the selected check or existing release gate, the trigger and the run result on the exact candidate SHA. Missing, skipped or failing required tests block acceptance.
