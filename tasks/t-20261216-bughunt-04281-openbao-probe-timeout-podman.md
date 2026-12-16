---
id: t-20261216-bughunt-04281-openbao-probe-timeout-podman
type: bug
areas: [secrets, runtime, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2094", "mcpdev80/baseharbor#2108"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49708806224", "https://github.com/mcpdev80/baseharbor/commit/8ac70ef4357b0452617d15e53b5bb3427cd5f893"]
---

- [x] t-20261216-bughunt-04281-openbao-probe-timeout-podman · HF-12 · Bounded OpenBao probes on slow rootless runtimes #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/runtime #area/secrets #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2094](https://github.com/mcpdev80/baseharbor/pull/2094), [baseharbor#2108](https://github.com/mcpdev80/baseharbor/pull/2108)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49708806224), [proof 2](https://github.com/mcpdev80/baseharbor/commit/8ac70ef4357b0452617d15e53b5bb3427cd5f893)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2094](https://github.com/mcpdev80/baseharbor/pull/2094), [baseharbor#2108](https://github.com/mcpdev80/baseharbor/pull/2108)  
**Source:** 
<!-- /generated:links -->

## Goal

Bug Hunt #12: rootless Podman 5.7.0 on a slow host failed Core bootstrap 3/3 with a raw process-kill error. The same member status script took 10.03s, exceeding the hard 5s deadline; no observed OOM or restart. A local timeout-only patch (5s to 30s at two sites) plus explicit runtime-image override reached Core READY once. This is diagnostic evidence, not release acceptance or proof of a universal 30s budget.

## Scope and implementation entry points

- [`internal/openbao/bootstrap.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/internal/openbao/bootstrap.go#L175-L221): probeMemberState applies a 5s child context, cancels it before classification, and returns error immediately when retry=false. Inspect and post-unseal verification use this path; the existing transient classifier (lines 74–104) recognizes transport strings but not a proven child deadline.
- [`internal/openbao/bootstrap.go`](https://github.com/mcpdev80/baseharbor/blob/4b0a2f4a7da3ba69880b83e2ccb31311548dde7a/internal/openbao/bootstrap.go#L403-L428): the second 5s site is CheckManager (login), not a member probe. Evaluate separately; it has a 20s outer loop. Do not blindly extend it or treat every killed process as transient.
- Preserve verified TLS/CA, permanent error classification, root-token revocation and least-privilege manager policy; never retry state-changing initialization blindly. Distinguish own child deadline, caller cancellation/deadline, external kill/OOM, TLS/permission and invalid response. Cap total attempts and elapsed time, honoring caller cancellation. Retain progress/retry/resume behavior.
- Historical 0428-284 post-retry CI failure and prior restart-race fixes are not this measured child-timeout path. HF-01 opens the journey but is not a prerequisite for implementing the isolated probe fix; coordinate native verification with its integration, without introducing a circular dependency.

## Acceptance

- Slow but healthy status command completes within a justified bounded budget or retries only a positively identified transient probe failure; exhaustion reports member/phase and elapsed budget, not a bare kill.
- Parent cancellation returns promptly; external kill, permanent TLS/CA/permission errors and malformed JSON remain errors, no security bypass. Inspect/Gate may not mark an unverified member READY. Manager login remains bounded and failures cannot leak credentials.
- Fresh and interrupted/resumed Core on real rootless Podman and Docker execute the unmodified candidate binary with matching runtime identity. Reproduce the slow-host condition (or controlled latency) and show complete Core READY without a local patch, with no synthetic operator. Verify normal fast hosts and clean ownership/state.

## Required checks

- **Test binding:** normal (auto-discovered package tests).
- Extend internal/openbao/bootstrap_test.go: TestProbeMemberStateCancellationDuringRetryBackoff, TestProbeMemberStateInvalidJSONNoRetry, TestUnsealFailsImmediatelyOnPermanentNonTransientError, TestUnsealFailsFastWhenMemberNeverAnswers; add proposed TestProbeMemberStateChildDeadlineRetry, TestInspectSlowMemberDeadline, TestProbeMemberStateExternalKillNoRetry and manager-budget coverage if changed. Deterministic short injected timing; no real 30s unit sleeps.
- Existing openbao-package-tests (scripts/pr-check-runner.py) plus atomic/docker/guided and atomic/podman/guided for the actual bootstrap and recovery journey. Current scripts/pr-gate-plan.py openbao_retry_checks is frozen to an old reviewed develop SHA and otherwise marks internal/openbao production unresolved. In the actual fix PR bind the exact changed OpenBao source/status to existing package/native surfaces via the established catalog (scripts/pr-gate-coverage.json and planner as applicable); do not reuse the historical override or weaken fail-closed routing. Verify hotfix PR base and develop/release acceptance select the required checks.
- One card, one product PR, one selected CI flow; use existing checks, no blanket matrix or new framework. Record red baseline and green candidate SHA, exact test ID, check/gate, trigger and run URL/outcome. Prove relevant selection and unrelated non-selection; unresolved or skipped mandatory coverage blocks acceptance. Forward-port the applicable fix to develop through the established hotfix policy.

## Dependencies and scope

- Hotfix base: published v0.4.28; reproduce independently on the released line where reachable. If HF-01 masks the path, isolate the regression on the release source and demonstrate the real failure on the unpatched HF-01 candidate, rather than misclassifying a newly reachable path as absent.
- Do not duplicate or amend the currently running HF-01 implementation PRs [#2080](https://github.com/mcpdev80/baseharbor/pull/2080) (hotfix) and [#2076](https://github.com/mcpdev80/baseharbor/pull/2076) (develop). Reconcile their exact current state before starting. Coordinate any catalog changes with the active CI work, including [#2083](https://github.com/mcpdev80/baseharbor/pull/2083) and [#2085](https://github.com/mcpdev80/baseharbor/pull/2085).
- No release authorization or implementation claim.

## Public status history and evidence

- 2026-12-16: Baha-Bug-12-openbao-probe-timeout-podman.md; tested PR #2076 commit cbd5b9d97ff896bad76eb4797d1b20519b3982f6, with a separate local patch. Source corroborated on hotfix base 4b0a2f4a7da3ba69880b83e2ccb31311548dde7a and #2080 head 02d2284af7fab09d9b924d79351174d716e4a3fd. No native test repeated in planning.

- 2026-12-16: The full OpenBao package passed. Native rootless Docker and Podman ran the real TLS member command after an injected 11-second delay and returned initialized and unsealed state at 11.154s and 12.779s. The exact product PR head is `80dda87e136dfa6083a39c3f32b133687c46fb1f`. Protected runtime checks remain pending.

- 2026-12-16: OpenBao status succeeded after an injected 11s delay on native Docker and Podman in 11.154s and 12.779s. The protected OpenBao package check passed with the retry, cancellation and deadline regressions. Both atomic data-capabilities jobs and native Docker data-capabilities passed on the shared candidate. [Protected shared CI](https://github.com/mcpdev80/baseharbor/actions/runs/49708806224)
- Technical self-review verified original source `80dda87e136dfa6083a39c3f32b133687c46fb1f` remains an ancestor of the protected [shared merge](https://github.com/mcpdev80/baseharbor/commit/8ac70ef4357b0452617d15e53b5bb3427cd5f893). The merge tree equals the tested candidate `caa5210073d10dc27fee4016787434aff2bc4ac9`. [Develop forward-port](https://github.com/mcpdev80/baseharbor/pull/2108) is pending its own required checks.

- On 2026-12-16, the [source-only develop forward-port #2108](https://github.com/mcpdev80/baseharbor/pull/2108) passed 30 executed jobs, including the selected checks on both runtimes. The protected [develop merge](https://github.com/mcpdev80/baseharbor/commit/c2ae63409e0ede33eabeb9a2805dfc5d1fb2d5f6) has the tested tree. [Exact run](https://github.com/mcpdev80/baseharbor/actions/runs/49712722156)
