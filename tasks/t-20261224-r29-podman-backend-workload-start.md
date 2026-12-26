---
id: t-20261224-r29-podman-backend-workload-start
card_number: "0429-052"
card_short_title: "Podman workload startup"
type: bug
areas: [runtime, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Investigate and correct the reproducible native Podman repository workload startup failure after successfully verified managed…
kanban_title: "0429-052 · Podman workload startup"
priority: high
depends_on: [core-819, t-20261213-r29-podman-local-executor]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2234"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2234"]
merge_heads: ["mcpdev80/baseharbor#2234@1950d7b1687e8261b5c7a14068eb79450e03c789"]
---

- [x] t-20261224-r29-podman-backend-workload-start · Podman backend-ready workload startup #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2234](https://github.com/mcpdev80/baseharbor/pull/2234)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2234)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [core-819](core-819-architecture-host-interface-guard.md), [t-20261213-r29-podman-local-executor](t-20261213-r29-podman-local-executor.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md), [t-20261224-r29-demo-current-core-compatibility](t-20261224-r29-demo-current-core-compatibility.md), [t-20261226-r29-repository-probe-image-refs](t-20261226-r29-repository-probe-image-refs.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2234](https://github.com/mcpdev80/baseharbor/pull/2234)  
**Source:** 
<!-- /generated:links -->

## Goal

Investigate and correct the reproducible native Podman repository workload startup failure after successfully verified managed SQL and Valkey readiness. The real failing expected test is known; root cause is not yet established. Do not guess a fix from a generic error.

## Scope and ownership

- Initial write set: `cmd/baha/app_workload_integration_test.go`, `cmd/baha/app_up_lifecycle.go`, `cmd/baha/app_apply_lifecycle.go`, `cmd/baha/operational_errors.go` and their existing narrow tests, `internal/providers/runtime/podman/` workload-specific files and tests only if the reproduced failing path establishes that provider owns the cause. Record exact narrowed files and coordinate before any expansion. No edits to `internal/testsupport/containersecurity/`, `internal/application/runtime_multi_integration_test.go`, shared candidate-image/Doctor code, provider capability contracts, auth/security policy or global workflow files solely for a workaround.
- Reproduce `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI` on fresh exact develop/current candidate with canonical umask 022, actual rootless Podman/Quadlet (no Docker fallback or Podman Compose shim), PostgreSQL authenticated SELECT 1 and Valkey semantic readiness. Retain the actual failing workload apply result, exact relevant generated unit, runtime state and bounded sanitized journal before automatic teardown. Distinguish application fixture, environment/setup, runtime realization and product error mapping; do not conclude root cause until the underlying specific failure is observed.
- Fix proven product/fixture defect in this one product PR, not unrelated provider behavior. If evidence establishes infrastructure-only cause, record exact reason and safe remediation and requalify the actual test; do not make a gratuitous behavioral change simply to open a PR. If diagnosis requires another owner's path, request scope coordination; don't waive or silence failure.

## Acceptance and required checks

- The affected existing native fixture runs fully on rootless Podman, validates application backend connection and real repository workload readiness; no backend merely mocked, no fallback, no weakened security, no silent ignore of error. Prove exact runtime and test preconditions and clean owned-resource teardown.
- **Test binding:** contract — extend the existing native workload assertion/targeted underlying error-path regression in its current required runtime lane; existing `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI`, relevant focused provider/CLI regression and actual native Podman workload test. Positive/negative mapping proof and exact candidate SHA/gate/trigger/run outcome. Exercise the corresponding Docker test only when the shared code is changed, after image handoff prerequisite is available; no duplicate full release matrix.
- Preserve no-new-privileges, TLS/auth, application-owner and isolated backend policy; don't leak credentials, raw runtime stderr or untrusted payloads in diagnostics. Leave dependent cleanup intact.

## Evidence and dependencies

See [native bug hunt](../evidence/v0.4.29-native-runtime-bughunt-2026-12-24.md). Accepted local Quadlet executor and shared host contract are prerequisites; no dependency on 0429-045 or other bug cards for diagnosis, no dependency back to 0429-014. This card's native test must share the same exclusive disposable host lease as any competing Podman work; code investigation is independent. A single owning fix and review/merge, not a helper PR.

- **Native execution coordination:** code/fixture investigation and hosted PR checks may run independently. Do not enter or reset a disposable test host leased by the ongoing broader QA or another test; use a separately authorized disposable fixture or wait for the real exclusive host lease to be released, then acquire it. No parallel test process on the same host, no arbitrary inter-card serialization.

### Current exact native workload witnesses (2026-12-25, 22:46 CET)

- Exact product PR [#2234](https://github.com/mcpdev80/baseharbor/pull/2234), candidate `0c71eaeecd6b3cc7c29e05da9219ab04790051c7`, then-current tested base `e8083c4b278d76347de164168dc211d9bafc2693`: exclusive real Docker `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI` RUN / PASS (311.94s), owned retirement and unrelated shared installation preservation verified, exit 0 and isolated cleanup verified.
- On the same exact candidate and base, an exclusive real rootless Podman 5.7.0 QA lease with canonical application PostgreSQL and Valkey scopes, exact candidate image, and explicit local selected runtime (no Docker/Compose fallback) executed `TestRepositoryComposeWorkloadUsesBaseHarborBackendsInCI` **RUN / FAIL** (196.31s, exit 1), isolated cleanup verified. The actual workload apply failed at line 107 after PostgreSQL authenticated SELECT 1 and Valkey semantic readiness succeeded; the generated pg-probe and valkey-probe Quadlet service units were inactive (dead), without a running container from which to retrieve logs. This reproduces the startup failure, but does not yet establish its underlying cause.
- These are actual named native witnesses, not an acceptance decision. Docker success and aggregate hosted green cannot substitute for the failed required Podman test. Resolve the reproduced failure and its specific diagnostic cause through ordinary technical rework in this same product PR; preserve all existing scope, security/ownership, native acceptance and protected CI requirements. No blind identical-head rerun or helper PR.

### Post-merge native witness (2026-12-26 CET)

The separately required clean native Podman test on exact merged develop `c48450b7a48a704eb7713844cb6b592c28b1ed73` still failed. The merged diagnostics now identify the specific unqualified Valkey workload probe reference before Quadlet service start. Preserve the historical merge and earlier negative evidence; this is not native acceptance of the merged candidate. The narrow follow-up [0429-072](t-20261226-r29-repository-probe-image-refs.md) carries the actual corrective scope and required native proof into 014; see [post-merge negative witness](../evidence/v0.4.29-repository-probe-image-resolution-2026-12-26.md).
