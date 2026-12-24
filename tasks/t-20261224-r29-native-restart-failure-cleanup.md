---
id: t-20261224-r29-native-restart-failure-cleanup
card_number: "0429-055"
card_short_title: "Native restart cleanup"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: active
kanban_lane: active
kanban_summary: "Prevent an early native control-plane recovery acceptance failure from losing the fixture's existing authenticated operator and…"
kanban_title: "0429-055 · Native restart cleanup"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2235"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-r29-native-restart-failure-cleanup · Preserve recovery fixture cleanup authority after failure #task #release/v0-4-29 #status/active #view/active #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2235](https://github.com/mcpdev80/baseharbor/pull/2235)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2235](https://github.com/mcpdev80/baseharbor/pull/2235)  
**Source:** 
<!-- /generated:links -->

## Goal

Prevent an early native control-plane recovery acceptance failure from losing the fixture's existing authenticated operator and leaving its owned runtime resources behind for the next test. Retain the original assertion failure and the ordinary authorization/consent boundary.

## Scope and ownership

- The single permitted initial write path is `cmd/baha/runtime_restart_integration_test.go`, including a focused ordinary-Go failure-path regression in that file. At exact observed Core [ac352038](https://github.com/mcpdev80/baseharbor/commit/ac352038a16ea44dbdca061f147801ffcc60d9f3), [lines 59–64](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/runtime_restart_integration_test.go#L59-L64) establish the verified test operator, but the [failure defer at line 181](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/runtime_restart_integration_test.go#L175-L188) drops it by using a raw background context. The existing [cleanup helper](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/native_fixture_cleanup_test.go#L19-L51) computes and acknowledges the exact current fixture destruction plan but passes the supplied context into the protected operation.
- Keep the original verified fixture principal when deriving a fresh, finite cleanup context that is independent of the canceled/expired test context (for example, retain its values with `context.WithoutCancel` and add a finite timeout consistent with existing fixture teardown practice). Leave ordinary successful teardown and the shared cleanup helper intact. The cleanup must still obtain and acknowledge the current scoped plan, use the normal ownership/authorization path, preserve foreign/external resources, and report a genuine refusal.
- No changes to product authentication, credentials, operator grants, consent, ownership checks, timeout budgets for OpenBao/Loki/product readiness, runtime realization, candidate image handoff, Demo, workflow files, or unrelated fixtures. Do not silently force-delete a network or grant a replacement identity. No duplicate product or helper PR.

## Acceptance and required checks

- Focused negative/positive regression exercises the *actual* deferred cleanup context path on a canceled or expired original test context: the new context has a finite fresh deadline, is not already canceled, retains the exact originating verified test principal, and cannot manufacture identity or admit missing/wrong identity. Verify the current scoped teardown still uses normal authorization and current plan consent.
- Exercise the failure-path cleanup on a fresh isolated fixture (no destructive production operation). Preserve and report the original error, remove only legitimately owned fixture runtime resources by regular teardown, preserve the foreign-resource and external recovery-file boundary, and prove that the following single-control-plane test sees no residue from the prior failed fixture. Do not rerun or aggregate separate unrelated full-stack suites in this PR.
- **Test binding:** normal auto-discovery — the new ordinary Go regression remains in the existing CLI package and runs in its normal selected unit checks. The already registered exact path selects `CODE_CHECKS`, `CLI_CHECKS`, `atomic/docker/control-plane-recovery` and `atomic/podman/control-plane-recovery` through [the trusted planner](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/scripts/pr-gate-plan.py#L1526-L1529). Keep the existing native tests `TestExistingControlPlaneRestartRequiresAndUsesRecoveryFile` and `TestSingleControlPlaneRestartRotationAndCleanup` (their existing opt-in activation flags) executed on both real supported engines via those existing routes. Prove exact source SHA → test → selected check/gate → trigger → actual outcome; skipped or absent tests are never pass. No alternate CI route or blanket timeout increase.
- The primary OpenBao rolling-credential recovery deadline and Loki provisioning deadline remain separate unresolved observations. A correct teardown cannot make either primary failure pass; if they block mandatory exact-head checks, retain this card's concrete result and the actual blocker for the owning decision. Do not weaken tests or merge on an unrelated green check.

## Evidence and dependencies

See [failure-path evidence](../evidence/v0.4.29-native-restart-failure-cleanup-2026-12-24.md). The earlier accepted [v0.4.28 native qualification fixtures card](t-20261215-bootstrap-fixture-authority.md) fixed related bootstrap/follow-up fixture identity problems but did not remove this exact restart defer. This is a new bounded regression, not reopening the closed task. No dependency on 0429-045 or 0429-050 through 0429-054 for this disjoint test source correction; the release intake must wait for its accepted result. Native tests must use an existing exclusive disposable-host lease or a separately authorized disposable fixture, never overlap the broader ongoing QA or reset another test's state. One owning product PR and ordinary review/merge.
