---
id: t-20261224-r29-podman-multi-capability-observation
card_number: "0429-053"
card_short_title: "Podman capability evidence"
type: bug
areas: [testing, runtime, security]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Resolve the real native Podman multi-instance capability-observation failure without relaxing any security property. The test…
kanban_title: "0429-053 · Podman capability evidence"
priority: high
depends_on: [core-819, t-20261213-r29-podman-local-executor]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2233"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2233"]
merge_heads: ["mcpdev80/baseharbor#2233@db93816c6c14628d097c3dbaf5f427490ed42554"]
---

- [x] t-20261224-r29-podman-multi-capability-observation · Podman multi-instance capability evidence #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2233](https://github.com/mcpdev80/baseharbor/pull/2233)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2233)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md), [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-demo-current-core-compatibility](t-20261224-r29-demo-current-core-compatibility.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2233](https://github.com/mcpdev80/baseharbor/pull/2233)  
**Source:** 
<!-- /generated:links -->

## Goal

Resolve the real native Podman multi-instance capability-observation failure without relaxing any security property. The test stops on `HostConfig.CapAdd`, before verifying effective capabilities/process identity; no confirmed security hole has been shown.

## Scope and ownership

- Allowed initial write set: `internal/testsupport/containersecurity/security.go`, `internal/testsupport/containersecurity/security_test.go`, `internal/application/runtime_multi_integration_test.go` and their existing focused fixture tests. Lay out the exact observed Podman inspect contract and effective capability evidence. Read the actual generated PostgreSQL cap_drop/cap_add and Podman Quadlet conversion. If actual unit/configuration or workload process violates the intended policy instead of an observation mismatch, coordinate the exact provider/product path before mutation; do not change unrelated repository workload code (0429-052) or image/Doctor workflows.
- Baseline on rootless Podman 5.7.0 observed `HostConfig.CapAdd=[CAP_DAC_READ_SEARCH]` versus `[CHOWN DAC_READ_SEARCH FOWNER SETGID SETUID]`, while current source declares all five, cap_drop ALL and no-new-privileges. Capture the full non-sensitive effective/configured cap fields, exact generated Quadlet `AddCapability`/`DropCapability`, running postgres UID and `/proc/.../status CapEff` checks **before** cleanup on a fresh targeted multi-instance run. Validate what the engine actually exposes, not what the fixture assumes.
- Distinguish configured delta versus effective capability set and runtime version semantics. Never accept arbitrary subsets or extra declared/effective capabilities without positive proof, loosen security requirements, add privileges, disable read-only rootfs/NNP or skip inspection. Prove the existing engine-specific intended entrypoint bound and the non-root server with zero effective capabilities. Keep Docker exact HostConfig assertions and fail-closed behavior intact.

## Acceptance and required checks

- Exact mismatch reproduced and classified using genuine native evidence, with the original desired capability/security properties upheld at configured, effective and workload-process layers. Correct observation/fixture only when that evidence proves semantic difference; otherwise fix actual realization within coordinated scope and verify no security regression. No pass on absent/unknown evidence.
- **Test binding:** contract — keep `TestSameCapabilitiesRequiresExactCapabilitySet`, `TestValidateEffectiveCapabilitiesAllowsOnlyExplicitPodmanEntrypointSet` and the existing `TestMultiInstanceComposeLifecycleInCI` native contract, add targeted positive and forbidden-extra/missing-observation regressions using actual verified engine semantics. Existing native Podman test with fully captured security proof, corresponding native Docker test if shared helper changes. Exact SHA → selected checks/gates → trigger → run/outcome and unaffected-path selection proof. No helper PR or security-gate relaxation.

## Evidence and dependencies

See [native bug hunt](../evidence/v0.4.29-native-runtime-bughunt-2026-12-24.md). Accepted local Quadlet executor and shared host contract prerequisites; independent code scope from 0429-052. Exclusive native Podman VM tests serialize through the same lease only, not the investigation. No dependency back on 0429-014; one owning product PR and ordinary review/merge.

- **Native execution coordination:** code/fixture investigation and hosted PR checks may run independently. Do not enter or reset a disposable test host leased by the ongoing broader QA or another test; use a separately authorized disposable fixture or wait for the real exclusive host lease to be released, then acquire it. No parallel test process on the same host, no arbitrary inter-card serialization.
