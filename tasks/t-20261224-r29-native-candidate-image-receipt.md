---
id: t-20261224-r29-native-candidate-image-receipt
card_number: "0429-050"
card_short_title: "Native candidate image handoff"
type: bug
areas: [ci, runtime, registry]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Carry exact locally built CI candidate images through the trusted runtime-image handoff without a registry lookup for a…
kanban_title: "0429-050 · Native candidate image handoff"
priority: high
depends_on: [t-20261224-go-toolchain-127]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2246"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2246"]
merge_heads: ["mcpdev80/baseharbor#2246@fadfc7eaf727374d2563dc9bb6c0086add85db84"]
---

- [x] t-20261224-r29-native-candidate-image-receipt · Native candidate image handoff #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/ci #area/registry #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2246](https://github.com/mcpdev80/baseharbor/pull/2246)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2246)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261224-go-toolchain-127](t-20261224-go-toolchain-127.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-demo-current-core-compatibility](t-20261224-r29-demo-current-core-compatibility.md), [t-20261224-r29-docker-native-doctor-contract](t-20261224-r29-docker-native-doctor-contract.md), [t-20261226-r29-repository-probe-image-refs](t-20261226-r29-repository-probe-image-refs.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2246](https://github.com/mcpdev80/baseharbor/pull/2246)  
**Source:** 
<!-- /generated:links -->

## Goal

Carry exact locally built CI candidate images through the trusted runtime-image handoff without a registry lookup for a nonexistent localhost registry. The four Docker trust-plane failures share this single cause; one correction and one product PR own it.

## Scope and write ownership

- Allowed implementation paths: `cmd/baha/development_runtime_image.go`, `cmd/baha/development_runtime_image_test.go`, `cmd/baha/application_registry_source.go`, existing `cmd/baha/application_registry_source*_test.go`, `cmd/baha/core_installation.go` and its existing focused runtime-image tests, `scripts/ci-native-pr-gate.sh`, `.github/workflows/docker-runtime-acceptance.yml` (candidate image/receipt stanza only). Use the existing exact-candidate and contract tests; if a shared test-to-gate file is necessary, coordinate a single writer before editing. Do not edit the unrelated Docker doctor stanza (0429-051) or Go pins (0429-045).
- Reproduce the exact `docker-<40hex>` workflow tag and `ci-native-<runtime>-<40hex>` native-gate producer rather than silently treating either as `dev-<64hex>`; ordinary developer stamps and protected release resolution remain as already accepted (HF-14/HF-45 are distinct prior work).
- Design a narrow trusted, receipt-bound handoff for a preloaded candidate: exact source SHA, verified binary hash/commit and engine image identity, same selected runtime/context, no trust in arbitrary mutable localhost tags or unverifiable self-reported data. Use existing producer/consumer identity machinery where possible. If a necessary file lies outside the bounded write set, obtain an explicit coordinated scope decision before writing it.
- Preserve immutable OCI/digest verification, explicit developer override policy, remote endpoint denial, unknown image failure, credential redaction and zero-pull on denied/unverified results. Never globally enable `BASEHARBOR_ALLOW_MUTABLE_DEVELOPMENT_IMAGE`, skip checks, widen local trust by prefix, or substitute a moving release image. No helper PR.

## Acceptance

- Baseline reproduced on exact current develop. The same verified, actual local candidate in Docker and Podman can bootstrap its selected native test runtime following an authenticated, exact-build receipt; an absent, replaced, wrong-commit/digest/binary, other-context, stale/untrusted receipt or ordinary release image cannot be accepted from local cache on tag alone. Verify no remote fallback unless already explicitly authorized by unchanged policy.
- Retain the current native gate's explicit host and in-container version/commit checks and the Docker workflow's candidate binary hash/revision assertions. No change to native test scope or skip/fail policy. Existing artifact selection for stable/RC/approved development routes remains covered.
- Four observed Docker repository lifecycle tests reach their actual application assertions on the corrected candidate. Prove the narrow shared bootstrap fix by a real relevant native case, then execute these four existing named tests in the existing runtime flow at exact final candidate (no four duplicate fixes). The separate doctor failure is tracked in 0429-051; verify this correction with independently proven native preflight if that separate issue remains, and do not claim intact full workflow green.

## Required checks

- **Test binding:** contract — extend an existing required runtime-image selection/negative-path test or register the exact new contract in the existing `REQUIRED_CLIENT_TESTS` route in this PR. Existing candidate verification, Go unit/contract/build, affected native gate, CI policy and planner flow; no new parallel CI pipeline.
- Existing `TestDevelopmentRuntimeImageUsesInstalledBinaryAndPreservesOverrides`, `TestStampedDevelopmentRuntimeImageIdentity` and ORAS resolver negative-path tests; focused receipt/image-swap/same-engine tests. Actual Docker `TestRepositoryWorkflowRealLifecycle`, `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI`, `TestRepositoryComposeWorkloadOnlyLifecycleInCI`, `TestRepositoryBuildWorkloadRebuildsSourceChangesInCI`; actual relevant Podman/Core-less case for the shared `ci-native-pr-gate.sh` producer. The four are not the distinct six Core-less PR tests. Record exact candidate SHA → check/gate → trigger → execution/outcome and positive/negative route proof. No skipped acceptance.

## Evidence and dependencies

See [native bug hunt](../evidence/v0.4.29-native-runtime-bughunt-2026-12-24.md). `0429-045` exclusively owns the currently active shared workflow; start only after that existing card is accepted. `0429-051` will follow this card's shared workflow edits. No dependency back on release coordination 0429-014. One card, one PR, one CI flow; regular review/merge.
