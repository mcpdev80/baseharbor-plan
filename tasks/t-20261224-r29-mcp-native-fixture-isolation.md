---
id: t-20261224-r29-mcp-native-fixture-isolation
card_number: "0429-061"
card_short_title: "MCP update/repair consent"
type: bug
areas: [runtime, security, testing]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Bind the real MCP generic-client lifecycle test to its bootstrapped owned test Core and selected isolated target, and repair the…"
kanban_title: "0429-061 · MCP update/repair consent"
priority: high
depends_on: [t-20261225-r29-trusted-consent-lifecycle]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2240"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2240"]
merge_heads: ["mcpdev80/baseharbor#2240@87e3afa0cd887e047c1758f6131c82b017f4ea02"]
---

- [x] t-20261224-r29-mcp-native-fixture-isolation · MCP native fixture isolation #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/runtime #area/security #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2240](https://github.com/mcpdev80/baseharbor/pull/2240)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2240)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261225-r29-trusted-consent-lifecycle](t-20261225-r29-trusted-consent-lifecycle.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2240](https://github.com/mcpdev80/baseharbor/pull/2240)  
**Source:** 
<!-- /generated:links -->

## Goal

Bind the real MCP generic-client lifecycle test to its bootstrapped owned test Core and selected isolated target, and repair the actual candidate-consent contract exposed by its subsequent repository update journey: absent or stale confirmation must not advance Git or mutate deployment state, and explicitly confirmed exact candidates must reach the normal verified lifecycle.

## Scope and ownership

- Exact initial write path [cmd/baha/app_mcp_lifecycle_acceptance_test.go](https://github.com/mcpdev80/baseharbor/blob/ac352038a16ea44dbdca061f147801ffcc60d9f3/cmd/baha/app_mcp_lifecycle_acceptance_test.go). At exact Core ac352038, Docker 29.8.1 TestMCPGenericClientRealApplicationLifecycle failed after 184.38s: initial trust-plane bootstraps the Core then intentionally installs an unconfigured isolation sentinel; first baseharbor.app.setup.inspect failed with typed target not configured. Existing runtime_integration_test_support_test.go:946–956 and :1384–1415 establish the explicit per-test isolateRuntimeForTest(t, name) ownership/target selection rather than a fallback.
- Use existing isolateRuntimeForTest after bootstrap, exact captured package Core/resolver/owner and unique app/project identity; use existing authenticated test operator seam only as applicable. Preserve intentional sentinel failure for unisolated tests, no fallback to another Target, additional Core or auth skip.
- Same-card bounded product expansion after actual Docker lifecycle evidence: current protected develop `91f87c3aaa8aa4ca4a7473a4f117e1a0f082572c` declares `machineUpdateInput` without `confirm_candidate` in `cmd/baha/mcp.go`, and `registerMCP…update` in `cmd/baha/mcp_tools.go` calls `executeApplicationUpdateLifecycle` without candidate consent. `cmd/baha/app_update.go` fast-forwards the real Git checkout before repository apply reaches the fail-closed `recordDeploymentBeforeMutation` confirmation boundary. Actual native runs [51711137423](https://github.com/mcpdev80/baseharbor/actions/runs/51711137423) (checkout `1014a9a`, 112.02s) failed at update with source already advanced and candidate consent missing; [51711888388](https://github.com/mcpdev80/baseharbor/actions/runs/51711888388) (checkout `1b4224c`, 116.39s) refused a retry with unexpected `confirm_candidate`. The same source-level omission is present in the existing safe repair route; verify its real guarded behavior rather than claiming an observed runtime repair failure.
- Exact additional production write paths only: `cmd/baha/mcp.go`, `cmd/baha/mcp_tools.go`, `cmd/baha/app_update.go`, `cmd/baha/app_doctor_repair.go`, and only if needed the existing `cmd/baha/app_candidate_consent.go` helper. Add minimal typed update/repair candidate input and pass the explicitly supplied exact digest through the existing authorization/context and canonical candidate verification seam. For update, use a read-only immutable representation of the exact fetched target revision (existing pinned Git staging/verification where applicable); derive the same candidate identity/fingerprint that the actual apply binds, against the original owned application/Target/repository identity, with no mutable branch/tag or temporary-path identity substitution. Return the exact typed challenge before any fast-forward, backup/deployment/runtime mutation on absent/stale/mismatched consent; revalidate actual fetched target and unchanged source state at effect boundary, then normal exact fast-forward, existing recovery policy and verified apply. Do not auto-acknowledge or relax confirmation. For repair, preserve all safe-repair finding classification, explicit operator authorization, read-only JSON and remote protected applied-intent behavior; verify exact owned repository candidate before any repair mutation, without weakening existing same-candidate immutability or repairing foreign/unowned state.
- Focused existing test files only as needed: `cmd/baha/app_mcp_lifecycle_acceptance_test.go`, `app_update_ff_test.go`, `app_update_test.go`, `app_candidate_consent_test.go`, `app_doctor_repair_consent_test.go`, and `app_doctor_repair_test.go`. The production fix and original fixture remain one card/one PR #2240. Existing trusted mixed registration/execution guard remains fail-closed: Architect must derive an exact independently reviewed protected candidate route with real existing check coverage; no candidate self-authorization, broad file exemption, helper PR, weakened gate, global migration variable, unrelated API change, new fixture-wide helper or broad timeout. If a truly necessary adjacent path or protected route is not covered, document the exact blocker and seek a bounded technical scope decision rather than silently waiting or suppressing checks.

## Acceptance and required checks

- Preserve the exact original unconfigured-target failure and subsequent Docker update failures. Focused existing Go tests prove current candidate digest challenge, missing/stale/wrong/replaced target/identity and changed fetched source refused before any Git HEAD/content, backup, deployment or runtime mutation; correct explicit fresh confirmation applies the exact target with normal recovery/fast-forward/readiness, no implicit reset/rebase/force and existing dirty/ahead/diverged refusal. Repair remains guarded by exact candidate and existing operator/finding classification, with independent absent/stale/foreign denial and correct allowed repair, read-only JSON and remote behavior. Preserve intentional sentinel failure without proper isolation. Full actual generic-client MCP lifecycle including setup.inspect, apply, update/repair and subsequent actions/cleanup, original permissions/security/ownership and context assertions; do not omit failed operations. Docker evidence above is not a Podman PASS.
- **Test binding:** run actual `TestMCPGenericClientRealApplicationLifecycle` on both supported actual Docker and rootless Podman with `BASEHARBOR_MCP_LIFECYCLE_ACCEPTANCE=true` and exact existing engine-selection contract, using existing mcp-lifecycle-acceptance.yml:42/65,85/146 or existing authorized exclusive disposable-host QA route. Verify actual named RUN/PASS on exact corrected candidate, no skip, aggregate-only claim or synthetic substitute. Normal protected selected CI plus actual two-engine acceptance required; derive exact trusted candidate route and preserve coverage, no helper PR or CI bypass.
- Record exact source SHA, engine, activation, real named outcome and scoped native cleanup with clean isolated state. Native host leases must be exclusive and only after existing queues finish and ownership state is clean; no competing test or foreign resource cleanup.

## Evidence and dependencies

See [native fixture routing observations](../evidence/v0.4.29-native-fixture-routing-2026-12-24.md). The original fixture scope remains, plus the same-card minimal lifecycle consent correction established by the actual Docker failures above. No overlap with 055/056/060/063 or unrelated MCP registration, backup/restore or Core operations. No artificial dependency; mandatory accepted result for 014 before 011 candidate preparation; no reverse edge.

## Protected CI prerequisite

Accepted 071 restores the independently reviewed protected semantic adapter/lifecycle routing without weakening native gates. Preserve the existing #2240 and actual named both-engine full lifecycle; this is an acceptance prerequisite, not a reason to create a second product PR or waive consent.
