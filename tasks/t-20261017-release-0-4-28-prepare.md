---
id: t-20261017-release-0-4-28-prepare
card_number: "0428-003"
card_short_title: "complete ecosystem readiness"
type: acceptance
areas: [release]
release: v0.4.28
version: v0.4.28
release_stage: prepare
parent: v0.4.28
owner: ""
kanban_lane: active
kanban_summary: Finish every prerequisite for complete-ecosystem pre-release readiness.
kanban_status: active
kanban_title: "0428-003 · complete ecosystem readiness"
priority: normal
depends_on: [t-20261017-release-0-4-28-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/pull/414", "https://github.com/mcpdev80/baseharbor-plan/pull/415", "https://github.com/mcpdev80/baseharbor-plan/pull/416", "https://github.com/mcpdev80/baseharbor/commit/7442787753fd82a58a8f89968e1cc47c68eec6bb"]
early: true
---

- [ ] t-20261017-release-0-4-28-prepare · v0.4.28 · Pre-release: complete ecosystem readiness and candidate preparation #task #release/v0-4-28 #status/active #view/active #area/release #kind/acceptance
    <!-- generated:card -->
    **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/pull/414), [proof 2](https://github.com/mcpdev80/baseharbor-plan/pull/415), [proof 3](https://github.com/mcpdev80/baseharbor-plan/pull/416), [proof 4](https://github.com/mcpdev80/baseharbor/commit/7442787753fd82a58a8f89968e1cc47c68eec6bb)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-updates](t-20261017-release-0-4-28-updates.md)  
**Required by:** [t-20261017-release-0-4-28-qualify](t-20261017-release-0-4-28-qualify.md)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Finish every prerequisite for complete-ecosystem pre-release readiness.

## Scope and acceptance

- Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- Accept all assigned implementation/CI/docs/consumer tasks and verify release-note/epic criteria, even when no executable children have been cut. Accepted cards alone do not prove release readiness; inspect deferred or waived test debts explicitly.
- Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor and Demo compatibility; archived Console and Node Connector are excluded; real supported developer journeys, auth/mTLS and cleanup tests.
- Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Candidate handoff

- Reconcile open scoped cards with their current merged heads and evidence. Close already accepted work without reopening a product PR. A still-open task may leave the release only with a documented disposition, intact evidence and no loss of a required product guarantee. Never report a deferred or failed check as passed.
- Verify that the exact Core candidate declares v0.4.28 in the gate map **and** coverage catalog, agrees with the canonical release requirements, contains the intended Demo pin and has no unresolved shared-file owner conflict. Record the full Core and Demo SHAs. A newer Demo commit is not acceptance without compatibility evidence.
- Check the candidate's actual Qualify and Publish workflow contract before any full run. The proposed path is one promotion PR with one full qualification; publication must consume the exact tree-bound outputs, not repeat the matrix or use older evidence. If the workflow lacks either per-platform BuildKit provenance or the required signed index evidence, repair and prove the candidate build/verification route first using targeted checks. Do not change previously published tags or relax required provenance.
- Handoff: candidate tree and ordered remaining prerequisites with their actual owners. No promotion, tag, public image push or release publication belongs to Prepare.

## Observed pre-freeze blockers

- Complete the [release runtime source history repair](t-20261215-release-runtime-source-history.md) and obtain successful affected runtime results on the release port before freezing the promotion candidate.

- The current [Core requirements](https://github.com/mcpdev80/baseharbor/blob/4a0b85fbfcc27014275c48a0a9ca171b834c7d60/scripts/release-requirements.json) give v0.4.28 its own gates and inherit affected coverage from v0.4.27. A label-only rollover fails catalog validation. Preserve the inherited affected gates and prove both validation and selection for the version pair; do not erase entries merely to make validation green.
- The [runtime archive build](https://github.com/mcpdev80/baseharbor/blob/4a0b85fbfcc27014275c48a0a9ca171b834c7d60/.github/workflows/pre-release.yml#L658-L674) disables BuildKit provenance; the [index signature](https://github.com/mcpdev80/baseharbor/blob/4a0b85fbfcc27014275c48a0a9ca171b834c7d60/.github/workflows/release.yml#L221-L242) is created in publication. Neither satisfies pre-promotion evidence. Before full qualification, use a small representative OCI rehearsal to verify both platform subject digests, `vcs:revision`, BuildKit's `COMMIT` and the candidate-bound signed index digest. The targeted rehearsal is not a full release qualification.
- The Core development Demo pin [`1424693feab626a2f9ad813a90054e5014558bbd`](https://github.com/mcpdev80/baseharbor-demo/commit/1424693feab626a2f9ad813a90054e5014558bbd) contains the consent fix from [Demo #189](https://github.com/mcpdev80/baseharbor-demo/pull/189). The [Demo acceptance card](t-20261129-full-destroy-candidate-consent.md) records the historical Docker result, the missing Podman result and the execution hold. The development pin and its historical run do not establish the final release pairing.

## Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Preparation is in progress on the accepted [dependency baseline](https://github.com/mcpdev80/baseharbor/commit/7442787753fd82a58a8f89968e1cc47c68eec6bb). The [triage reconciliation](https://github.com/mcpdev80/baseharbor-plan/pull/414) records five verified integrated fixes. The [installation destroy authority record](https://github.com/mcpdev80/baseharbor-plan/pull/416) links the integrated product changes and passing test evidence.

A local release rehearsal validates both v0.4.28 gate labels and resolves the historical changed paths through existing checks. It shows the v0.4.27 release-tree comparison and preservation of the Main-only evidence files. A representative local OCI archive verified the source revision and platform subjects for `linux/amd64` and `linux/arm64`. Both interactive shell wrapper tests executed locally with the shell packages used by the hosted PR job. The frozen candidate still needs its exact Demo input, hosted provenance and complete qualification.

The [runtime target ownership](t-20261120-r28-runtimetarget-failclosed.md)
and [signal rollback](t-20261120-r28-registerprovider-signal-failclosed.md)
cards are accepted. Both integrations are in
[Core Develop](https://github.com/mcpdev80/baseharbor/commit/49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49).
A refreshed local comparison against the published v0.4.27 baseline
retained both Main-only historical evidence files. Gate selection agreed
on 45 checks with the historical Demo input. Final qualification still
requires the actual paired Demo input.

The next scheduled [dependency proposal](https://github.com/mcpdev80/baseharbor/pull/2019)
failed the [required Trusted Plan](https://github.com/mcpdev80/baseharbor/actions/runs/49206269011/job/151375276479)
on six uncataloged production or runtime paths. The accepted update
baseline remains Core #2017. The newer proposal has no integration or
release evidence.

The [local checkout attachment](t-20261202-shared-app-checkout-attachment.md),
[app-data changes](t-20261114-r28-cli2-app-data.md),
[environment wizards](t-20261114-r28-cli2-wizard-env.md),
[consent gate binding](t-20261211-impact-consent-gate-source-mapping.md),
and [trusted unified CLI admission](t-20261214-unified-cli-trusted-admission.md)
are accepted and merged into Develop. [Mixed provider detection](t-20261116-r28-bug-provider-discovery.md)
is also merged and retains its exact release candidate runtime check.

## Earlier preparation evidence

The earlier readiness assessment accepted the [Demo execution scope](t-20261129-full-destroy-candidate-consent.md), the then-current [unified CLI integration](t-20261114-r28-cli2-cli-integration.md), [trusted HA registration](t-20261214-trusted-ha-native-registration.md), [exact HA path coverage](t-20261129-trusted-plan-additive-coverage.md), and [remote checkout attachment](t-20261214-remote-checkout-attachment.md). The [two-client acceptance](t-20261018-r27-team-proof.md) records Demo #198 at `c141630c28bcba885508baf287990d6d5f66ad4e`, Core Develop `e607b94b98f4b894646a9b950ceb70e18c32b0b0`, and the tested Demo tree now on Develop at `803b6acab2f3365ba4ab944d37db27e18d2b32bc`. [Demo merge](https://github.com/mcpdev80/baseharbor-demo/pull/198) · [Paired Docker and rootless Podman checks](https://github.com/mcpdev80/baseharbor/actions/runs/49408618078) · [Acceptance record](https://github.com/mcpdev80/baseharbor-plan/pull/498)

The local release rehearsal selected 48 affected checks against the merged Demo tree, including the Team Authority checks for both runtimes. Strict English and German documentation builds passed. Both local Linux archives passed checksum verification and the extracted binaries reported v0.4.28 with the rehearsal source revision on amd64 and arm64. These are preparation results. The release pin, promotion commit, hosted provenance and release qualification are pending.

The Owner lifted the hold on the [historical Podman diagnostic](t-20261130-0428-292-podman-consent-readiness.md) and dropped it from v0.4.28. The Node Connector is archived and excluded from this release. The diagnostic remains historical evidence and the existing Docker and Podman qualification gates still apply to the release candidate.

## Promotion candidate and qualification handoff

The [promotion PR](https://github.com/mcpdev80/baseharbor/pull/2044) remains a draft. The superseded preparation head was `1dd445f119899c5beaced00010134f7008a697c5`, tree `aabb26d8b056d09b534fa25073c0a43b5ad824f8`, on Main base `cddc81b34fe13d8befdde4c487b365a0309ba428` with Demo pin `803b6acab2f3365ba4ab944d37db27e18d2b32bc`. The [first qualification run](https://github.com/mcpdev80/baseharbor/actions/runs/49412626649) stopped after a release-catalog test failure. [Core #2046](https://github.com/mcpdev80/baseharbor/pull/2046) corrected the historical catalog test and the fixture checkout.

The canonical command and machine API requirements under [0428-069](t-20261114-r28-cli2-cli-integration.md) supersede that candidate. [Core #2049](https://github.com/mcpdev80/baseharbor/pull/2049) and [Demo #199](https://github.com/mcpdev80/baseharbor-demo/pull/199) carry the required changes. Verify the canonical CLI paths and public machine operation IDs in the English and German Pages builds, the generated read-model schemas, and the published release notes. Freeze the successor after the Core changes clear the required checks and the corresponding Demo revision is pinned and verified. Qualification proceeds through the existing promotion PR and must produce the exact candidate archive, per-platform BuildKit provenance and signed index evidence. Promotion, tagging and publication depend on the qualified outputs.
