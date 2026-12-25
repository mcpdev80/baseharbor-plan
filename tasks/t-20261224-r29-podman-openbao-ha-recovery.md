---
id: t-20261224-r29-podman-openbao-ha-recovery
card_number: "0429-056"
card_short_title: "Podman OpenBao HA recovery"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Identify the cause of the native Podman OpenBao HA rolling-credential recovery failure and deliver a bounded correction that…
kanban_title: "0429-056 · Podman OpenBao HA recovery"
priority: high
depends_on: [t-20261225-r29-trusted-atomic-native-family]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2237"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2237"]
merge_heads: ["mcpdev80/baseharbor#2237@77008657f706313372d50a880e0e88443140ad1f"]
---

- [x] t-20261224-r29-podman-openbao-ha-recovery · Podman OpenBao HA recovery #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2237](https://github.com/mcpdev80/baseharbor/pull/2237)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2237)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261225-r29-trusted-atomic-native-family](t-20261225-r29-trusted-atomic-native-family.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-native-restart-failure-cleanup](t-20261224-r29-native-restart-failure-cleanup.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2237](https://github.com/mcpdev80/baseharbor/pull/2237)  
**Source:** 
<!-- /generated:links -->


## Goal

Identify the cause of the native Podman OpenBao HA rolling-credential recovery failure and deliver a bounded correction that completes actual authorized rotation/recovery. The timeout is the observed failure, not proof of a product defect or grounds to indiscriminately enlarge budgets.

## Scope and ownership

- Start from exact observed Core [ac352038](https://github.com/mcpdev80/baseharbor/commit/ac352038a16ea44dbdca061f147801ffcc60d9f3) and retest current develop. The failing path is [runtime_credential_rotation.go:123–134](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/runtime_credential_rotation.go#L123-L134), waiting for the existing OpenBao members to become unsealed via [the 60 s retry / 8 s full-member probe](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/runtime_credential_rotation.go#L285-L297) and [Unseal](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/internal/openbao/bootstrap.go#L393). Investigate exact member execution/inspect, remaining outer deadline, quorum/etcd/storage/roll phases and contention; distinguish a slow supported host, failure to converge, or cumulative per-member probe budget. Measure rather than assume.
- Initial permitted write paths: cmd/baha/runtime_credential_rotation.go, existing narrowly relevant cmd/baha/runtime_credential_profile_test.go, cmd/baha/runtime_openbao_readiness_test.go; if reproduced failing phase proves it owns the fault, internal/openbao/bootstrap.go and existing focused bootstrap_test.go / bootstrap_recovery_path_test.go. Establish exact final paths before edits. If a distinct lower-level runtime defect is demonstrated, route concrete evidence to Architect for bounded ownership coordination before touching shared files (especially Podman provider owned by 052). Do not duplicate its workload fix.
- Do not change cmd/baha/runtime_restart_integration_test.go (055 owns authenticated failure cleanup), unrelated operator identity/grants/consent/security policy, recovery-file handling, credential overlap/retirement invariant, quorum, PostgreSQL/etcd/image pins, Go toolchain, workflows or Loki. No force-delete, fabricated success, weakened unseal checks, blind global/per-phase timeout inflation, extra helper PR, or fixed sleeps as a substitute for state proof. If a finite budget correction is objectively justified, show before/after measured phase behavior and bounded cancellation, and preserve the original failure category.

## Acceptance and required checks

- Reproduce or bracket the exact Podman 5.7.0 rootless failure using isolated native Podman/Quadlet fixture, exact source and image identities and measured host profile. Record phase/member durations, finite deadlines remaining, runtime state and sanitized error classification before cleanup. Check idle and representative supported slow-I/O conditions; compare Docker with equivalent inputs and distinguish I/O contribution from a proven root. If current baseline passes, repeat a bounded reproduction under documented comparable load and retain evidence; do not claim a code fix unless cause or specific defect is demonstrated.
- Focused existing Go regressions cover slow/transient member observation, genuine unseal failure, overall finite timeout and cancellation, and preserve positive recovery. Verify all authorized members unsealed, manager/UI checks, replacement DB credential usable and prior credential retired only after established verification, external recovery-file boundary intact, legitimate teardown and no unauthorized destructive action. No change to credentials or operator permissions for testing.
- **Test binding:** contract — preserve existing registration and actual trusted planner selection. Existing gates atomic/podman/control-plane-recovery and atomic/docker/control-plane-recovery invoke BASEHARBOR_RUNTIME_RESTART_ACCEPTANCE=true + BASEHARBOR_RUNTIME_SINGLE_ACCEPTANCE=true, go test -p 1 ./cmd/baha -count=1 -timeout 40m -run '^(TestExistingControlPlaneRestartRequiresAndUsesRecoveryFile|TestSingleControlPlaneRestartRotationAndCleanup)$' -v within [pre-release-runtime-suite.yml:666–676](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/.github/workflows/pre-release-runtime-suite.yml#L666-L676). Both actual RUN/PASS receipts on real supported engines mandatory at exact candidate. Assess actual trusted selection for final changed sources; merely green aggregate or missing/filtered Podman matrix entry cannot satisfy this card. If the normal PR selector omits an already required native gate, use only its existing authorized exact-head targeted route with ordinary CI evidence; if unavailable report exact coverage defect to Architect, do not invent helper PR or weaken checks.
- Retain all selected source/unit/quality checks, the genuine primary recovery result, separately identify 055 cleanup failure if encountered, and prove no residue turns a subsequent run into a misleading secondary failure. The original failing Podman native recovery must actually pass with the correction; Docker must not regress. Preserve exact SHA → test → selected gate/trigger → actual result. Skipped/absent or I/O-only inference is not PASS.

## Evidence and dependencies

See [native provider deadline evidence](../evidence/v0.4.29-native-provider-deadlines-2026-12-24.md). Separate from 055 test-only authenticated cleanup: no dependency on its merge to diagnose or write disjoint product source; if running the same fixture, use a separately authorized exclusive disposable-host lease and fresh clean resources, never overlap other QA. 055 remains a separate release requirement with final native acceptance gated on accepted, integrated 056 primary recovery. This is a one-way acceptance dependency; 056 does not wait on 055 and neither task may accept the other on its behalf. 057 uses disjoint Loki sources. Initial work independent of 045 and 050–054; coordinate exact runtime provider ownership if a shared lower-level fault is proven rather than serialize unrelated sources. Release coordination 014 waits for accepted evidence from this card; no back-edge. One owning product PR, normal protected review and merge.

Final acceptance dependency: 069 corrects the demonstrated independent protected native-family routing limitation; retain the existing 056 PR and disjoint product work. Do not waive actual native acceptance before 069 is accepted, current develop integrated and both original named native recovery tests verified. Bound each operation by actual remaining deadline (no minimum that can overshoot), retain existing outer deadline and cancellation.
