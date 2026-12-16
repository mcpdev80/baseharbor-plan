---
id: t-20261216-bughunt-04281-stamped-build-runtime-image-tag
type: bug
areas: [cli, runtime, registry]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2087", "mcpdev80/baseharbor#2109"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990215", "https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c"]
---

- [x] t-20261216-bughunt-04281-stamped-build-runtime-image-tag · HF-14 · Correct developer runtime identity for stamped builds #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/registry #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2087](https://github.com/mcpdev80/baseharbor/pull/2087), [baseharbor#2109](https://github.com/mcpdev80/baseharbor/pull/2109)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990215), [proof 2](https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2087](https://github.com/mcpdev80/baseharbor/pull/2087), [baseharbor#2109](https://github.com/mcpdev80/baseharbor/pull/2109)  
**Source:** 
<!-- /generated:links -->

## Goal

Bug Hunt #14: a locally stamped 0.4.28.1-hf01+cbd5b9d binary derives its own nonexistent/invalid OCI tag and fails before Core setup with a generic ORAS error. Explicit edge override allowed the reported test to proceed; this is a workaround, not a safe candidate-identity solution. The report's registry listing is historical, not proof of current published tag availability.

## Scope and implementation entry points

- [`cmd/baha/main.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/main.go#L48-L56) initializes BASEHARBOR_RUNTIME_IMAGE when empty; [`cmd/baha/main.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/main.go#L121-L127) defaultRuntimeImage strips v and only recognizes empty/dev/dev-*/dirty. The reported stamp falls through (including +, invalid in an OCI tag). Even release-dev+SHA needs explicit classification, not a substring heuristic.
- [`cmd/baha/development_runtime_image.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/development_runtime_image.go): ensureMatchingDevelopmentRuntimeImage already packages the installed binary into a content-hash local image on the owning Linux runtime, preserving explicit overrides. It currently recognizes only defaultRuntimeImage == edge and valid full commit. Reuse this established path for explicitly recognized developer stamps or provide a precise actionable refusal; do not silently select unrelated moving edge/latest.
- [`cmd/baha/core_installation.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/core_installation.go) and [`cmd/baha/application_registry_source.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/cmd/baha/application_registry_source.go#L428-L484): review actual image ref selection, verified OCI resolve/pull, error redaction and override precedence. Also inspect update_mutation.go callers of defaultRuntimeImage to preserve release upgrade semantics.
- Do not change published release/RC mapping, immutable digest/attestation checks, endpoint policy, mutable-dev opt-in or public-default rejection. Missing exact release image must fail closed, never auto-fallback. Keep diagnostic ref free of credentials/query secrets; distinguish invalid ref, missing tag, unavailable registry and missing ORAS only when established.
- Historical 0427-118 runtime-broker ORAS/edge readiness and 0428-295 runtime prerequisite audit cover different failures. No dependency on HF-01 for resolver implementation; final real Core journey uses integrated HF-01 and HF-12 when needed.

## Acceptance

- Recognized stamped developer builds use the established matching-binary image flow or explicitly require exact compatible BASEHARBOR_RUNTIME_IMAGE override with safe actionable diagnostics, never infer an arbitrary release tag from build metadata.
- Stable v0.4.28/v0.4.28.1 and supported RC versions retain intended release image selection and immutable verification; explicit override respected; malformed stamp/ref, missing tag/tool, denied endpoint, unavailable registry cannot produce an unverified pull or start.
- Diagnostics state safe attempted reference, known failure class and actual remediation; no raw registry stderr, credentials or unsupported claim that the tag is absent. Existing matching-binary and update behavior preserved.
- Verify stamped Linux CLI + matching runtime on Docker rootless and Podman rootless, actual digest or exact local binary identity, no unrelated edge image, correct version metadata and successful bootstrap in integrated candidate. Release-mode tests must prove missing release tag fails closed.

## Required checks

- **Test binding:** contract — add exact acceptance test to scripts/pr-go-unit-shard.py REQUIRED_CLIENT_TESTS (or extend an already-required equivalent).
- Extend cmd/baha/main_version_test.go TestDefaultRuntimeImageUsesReleaseVersion, TestDefaultRuntimeImageTrimsVPrefix and TestDefaultRuntimeImageUsesEdgeForDevelopment; extend TestDevelopmentRuntimeImageUsesInstalledBinaryAndPreservesOverrides and TestDevelopmentRuntimeImageSupportsDynamicallyLinkedDeveloperBuilds; proposed TestStampedDevelopmentRuntimeImageIdentity and TestRuntimeImageResolutionDiagnosticNoUnverifiedPull. Cover reported stamp, release-dev+SHA, supported RC, malformed, explicit immutable override, denied resolver, zero pull on error, redaction and update selection. Reuse existing ORAS tests (TestPullWithMissingOrasStatesCauseAndZeroPulls) and TestRuntimeUpEnsuresRuntimeImageBeforeStartingCore.
- Existing cli-package-tests/CLI shards; main.go maps to atomic/docker/data/capabilities and atomic/podman/data/capabilities. For actual Core startup exercise atomic/docker/guided and atomic/podman/guided and existing release artifact checks. development_runtime_image.go/application_registry_source.go are not explicit map entries in inspected catalog; use actual affected surface binding and existing native gates in same fix PR, with positive/negative selector proof and no new gate unless demonstrably required.
- One card, one product PR, one selected CI flow; use existing checks, no blanket matrix or new framework. Record red baseline and green candidate SHA, exact test ID, check/gate, trigger and run URL/outcome. Prove relevant selection and unrelated non-selection; unresolved or skipped mandatory coverage blocks acceptance. Forward-port the applicable fix to develop through the established hotfix policy.

## Dependencies and scope

- Hotfix base: published v0.4.28; reproduce independently on the released line where reachable. If HF-01 masks the path, isolate the regression on the release source and demonstrate the real failure on the unpatched HF-01 candidate, rather than misclassifying a newly reachable path as absent.
- Do not duplicate or amend the currently running HF-01 implementation PRs [#2080](https://github.com/mcpdev80/baseharbor/pull/2080) (hotfix) and [#2076](https://github.com/mcpdev80/baseharbor/pull/2076) (develop). Reconcile their exact current state before starting. Coordinate any catalog changes with the active CI work, including [#2083](https://github.com/mcpdev80/baseharbor/pull/2083) and [#2085](https://github.com/mcpdev80/baseharbor/pull/2085).
- No release authorization or implementation claim.

## Public status history and evidence

- 2026-12-16: Baha-Bug-14-stamped-build-runtime-image-tag.md, candidate #2076 cbd5b9d97ff896bad76eb4797d1b20519b3982f6. Source corroborated on hotfix base 4b0a2f4a7da3ba69880b83e2ccb31311548dde7a. Registry observation and workaround supplied by report; no live registry/bootstrap retest performed during planning.

- 2026-12-16: Native rootless Podman reproduced a second failure on Core `279899d795ec4b9ed6393deb8ac92010f70ff0b4`: the standalone image build passed a relative Dockerfile to Quadlet, which selected the repository recipe instead of the binary recipe. The generated tag was the Quadlet service alias instead of the required content-addressed runtime tag. An isolated fixture loaded a verified image containing the exact binary so first-run verification could proceed. The standalone build remains part of HF-14 acceptance.

- 2026-12-16: The exact stamped binary at `5937a53729731cba383cd96b8339b99ad83dbf0a` SHA-256 `21dec79fbc3b97cbd340a2407f32f065af819c82ad3501ef6cccca653e362dbb` runs from the build's content-addressed image in Docker and Podman. The Podman readback explicitly used its local image. Both reported the same full Core SHA. Final integrated startup and protected checks remain pending.

- On 2026-12-16, TestStampedDevelopmentRuntimeImageIdentity passed in CLI shard 2. TestRuntimeImageResolutionDiagnosticNoUnverifiedPull passed in CLI shard 1. Both selected atomic guided/lifecycle and native data routes passed, alongside the prior native stamped-binary identity proof on each engine. Exact frozen reference startup remains part of preparation. The [exact shared CI](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457) checked `8e725dccca1b4bd4d05d11812a1b6ab220e17e29`. Technical self-review confirmed the accepted [merge tree](https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c) equals the tested tree and preserves the original product heads.

Both exact stock jobs built a stamped Core binary for `336dc6499b0fd438fc4079d29ebaa92fbcae84b3`, built the matching runtime from that binary, and bootstrapped Core with that build on their native engine. Both verified the managed first owner and passed the native Config Matrix. This supplies integrated startup in addition to the earlier standalone developer-image identity proof and protected CLI tests. [Docker stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050) · [Podman stock job](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719)
