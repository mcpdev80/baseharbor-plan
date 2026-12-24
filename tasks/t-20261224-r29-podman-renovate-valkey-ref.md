---
id: t-20261224-r29-podman-renovate-valkey-ref
card_number: "0429-058"
card_short_title: "Renovate Valkey image ref"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Remove the demonstrated native Renovate volume-recovery test harness's noninteractive Podman short-name failure while preserving…"
kanban_title: "0429-058 · Renovate Valkey image ref"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2236"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2236"]
merge_heads: ["mcpdev80/baseharbor#2236@0904e2cbc5d867032af059f4a369df8f6a4a7fd2"]
---

- [x] t-20261224-r29-podman-renovate-valkey-ref · Renovate Valkey image ref #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2236](https://github.com/mcpdev80/baseharbor/pull/2236)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2236)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2236](https://github.com/mcpdev80/baseharbor/pull/2236)  
**Source:** 
<!-- /generated:links -->

## Goal

Remove the demonstrated native Renovate volume-recovery test harness's noninteractive Podman short-name failure while preserving exact Valkey 8 multiarchitecture image digest and all prior recovery/ownership assertions.

## Scope and ownership

- The sole permitted initial write path is [internal/runtime/renovate_recovery_integration_test.go:141–142](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/runtime/renovate_recovery_integration_test.go#L141-L142). At exact observed Core ac352038, the direct engine run invokes valkey/valkey:8@sha256:640c5e62cea04b6d6f2084232651d0cc70362d31f4f805e7be94dbed6855e8f2. On native rootless Podman 5.7.0 the noninteractive short-name prompt fails. Explicitly qualify this existing fixture reference as docker.io/valkey/valkey:8@sha256:640c5e62cea04b6d6f2084232651d0cc70362d31f4f805e7be94dbed6855e8f2; do not change tag or digest. Other recovery helper reference is already fully qualified.
- Direct raw runtime shell invocation is proven, not a product application adoption/realization failure. No changes to product normalization, adoption/unrelated fixture formats, registry config or short-name policy, runtime provider, global security, actual volume workflow, shared source, workflows, image pin, or acceptance assertions. No second CI/helper PR; no registry fallback or pre-pull trick substituting for noninteractive native execution.

## Acceptance and required checks

- Reproduce the original failure on current develop or retain exact reproducible original-source native evidence; then execute the corrected fixture on isolated real rootless Podman with noninteractive image resolution, exact unchanged digest, Valkey 8 version output, retain all existing volume restoration, original/foreign sentinels, active shared-volume rejection, ownership/quiescence and cleanup assertions. The Docker comparator for this exact test was pending at intake; prove it now as a regression, not claim prior PASS.
- **Test binding:** contract — existing TestRenovateVolumeRecoveryRuntimeAcceptance in registered ordinary/runtime test paths, activated explicitly with BASEHARBOR_RENOVATE_RECOVERY_ACCEPTANCE=1 and BASEHARBOR_TEST_RUNTIME=docker or podman. Existing [targeted-integration.yml:519–524](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/.github/workflows/targeted-integration.yml#L519-L524) and [pre-release-integration.py:25–43](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/scripts/pre-release-integration.py#L25-L43) bind it into existing Docker and Podman coreless-lifecycle routes. Require exact candidate actual RUN/PASS for the activated test on both engines, retain all ordinary selected source/unit checks. If normal trusted selection omits the already existing native test, use its existing authorized exact-head targeted route or report exact issue to Architect; no weakening, skipped tests or duplicate helper PR.
- Demonstrate no change to adoption digest or other fixture behavior, source SHA → test → selected check/gate → trigger → actual outcome. Do not equate aggregate green with native execution.

## Evidence and dependencies

See [native provider deadline and fixture evidence](../evidence/v0.4.29-native-provider-deadlines-2026-12-24.md). This one-file test ownership is independent of 045 and 050–057. Native fixtures require a separately authorized exclusive disposable-host lease or existing lease schedule, never overlap other QA. 014 release coordination requires accepted result; no back-edge. One owning product PR, ordinary protected review and merge.
