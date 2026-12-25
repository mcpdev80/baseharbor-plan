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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Prevent an early native control-plane recovery acceptance failure from losing the fixture's existing authenticated operator and…"
kanban_title: "0429-055 · Native restart cleanup"
priority: high
depends_on: [t-20261224-r29-podman-openbao-ha-recovery]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2235"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2235"]
merge_heads: ["mcpdev80/baseharbor#2235@5839c2dd7b45f4abfa2dec53eccb9cc9d801f948"]
---

- [x] t-20261224-r29-native-restart-failure-cleanup · Preserve recovery fixture cleanup authority after failure #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2235](https://github.com/mcpdev80/baseharbor/pull/2235)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2235)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261224-r29-podman-openbao-ha-recovery](t-20261224-r29-podman-openbao-ha-recovery.md)  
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

See [failure-path evidence](../evidence/v0.4.29-native-restart-failure-cleanup-2026-12-24.md). The earlier accepted [v0.4.28 native qualification fixtures card](t-20261215-bootstrap-fixture-authority.md) fixed related bootstrap/follow-up fixture identity problems but did not remove this exact restart defer. This is a new bounded regression, not reopening the closed task. No dependency on 0429-045 or 0429-050 through 0429-054 for this disjoint test source correction. The actual primary Podman HA recovery failure is owned by 0429-056; final native acceptance of 0429-055 requires 0429-056 accepted and integrated first. 056 remains independent and must never wait for 055. The release intake requires both accepted results. Native tests must use an existing exclusive disposable-host lease or a separately authorized disposable fixture, never overlap the broader ongoing QA or reset another test's state. One owning product PR and ordinary review/merge.

### Exact native acceptance prerequisite

PR [#2235](https://github.com/mcpdev80/baseharbor/pull/2235) at 325265192ca30fd816c2f9beee4932c975ab0b40 passed the four focused Go regression tests and both Docker recovery tests in [run 51665902891](https://github.com/mcpdev80/baseharbor/actions/runs/51665902891); that run did not execute the mandatory Podman recovery gate. The candidate remains Draft/unaccepted for this reason. The previously observed primary HA restart/unseal failure on native Podman is a separate open 0429-056 acceptance prerequisite; do not merge on Docker-only evidence or bypass the trusted selector. Once 056 is accepted and integrated, normally update the same #2235 branch to current develop without force or duplicate PR and verify the resulting exact candidate. Arrange existing exclusive disposable native Podman test-host lease after current QA and scoped cleanup; execute both TestExistingControlPlaneRestartRequiresAndUsesRecoveryFile and TestSingleControlPlaneRestartRotationAndCleanup with the existing activation flags BASEHARBOR_RUNTIME_RESTART_ACCEPTANCE=true and BASEHARBOR_RUNTIME_SINGLE_ACCEPTANCE=true, and preserve actual RUN/PASS plus mandatory Docker and ordinary protected CI. Keep Draft until actual Podman proof and fresh independent review; no CI-only helper, historical release rerouting, new workflow, or assumption from changed develop alone. This dependency records an actual primary acceptance condition, not a request to begin work on 056 again.

### Current exact native recovery witnesses (2026-12-25, 22:31 CET)

- Exact product PR [#2235](https://github.com/mcpdev80/baseharbor/pull/2235), candidate `5839c2dd7b45f4abfa2dec53eccb9cc9d801f948`, current base `e8083c4b278d76347de164168dc211d9bafc2693`: after accepted 0429-056, actual named Docker tests in [run 51845384748, job 160286493819](https://github.com/mcpdev80/baseharbor/actions/runs/51845384748/job/160286493819) were `TestExistingControlPlaneRestartRequiresAndUsesRecoveryFile` RUN / PASS (297.76s) and `TestSingleControlPlaneRestartRotationAndCleanup` RUN / PASS (74.25s).
- On the same exact candidate and base, an exclusive real rootless Podman 5.7.0 QA lease with existing `BASEHARBOR_RUNTIME_RESTART_ACCEPTANCE=true` and `BASEHARBOR_RUNTIME_SINGLE_ACCEPTANCE=true` executed `TestExistingControlPlaneRestartRequiresAndUsesRecoveryFile` RUN / PASS (579.11s) and `TestSingleControlPlaneRestartRotationAndCleanup` RUN / PASS (213.11s). Native process exit 0 and isolated cleanup verified at 22:31 CET.
- These are actual named native witnesses for the stated candidate, not an acceptance decision. Existing scope, focused failure-path regression, normal protected CI and fresh independent review remain mandatory; no bypass, scope changes or assertion removal.
