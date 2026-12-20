---
id: t-20261125-hunt-v51-ambient-test-env-leak
card_number: "0428-331"
card_short_title: "Ambient os.Setenv leaks"
type: task
areas: [test-isolation, lifecycle]
release: v0.4.27
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Every raw os.Setenv call in a test.go file carries a paired restore (t.Setenv, defer os.Setenv, or os.Unsetenv), so no ambient…"
kanban_title: 0428-331 · Ambient os.Setenv leaks
priority: normal
depends_on: [t-20261017-release-0-4-27-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1968"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1892", "https://github.com/mcpdev80/baseharbor/actions/runs/46276187452", "https://github.com/mcpdev80/baseharbor/actions/runs/46278980349", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-331/akte.md", "https://github.com/mcpdev80/baseharbor/actions/runs/47284034704", "https://github.com/mcpdev80/baseharbor/actions/runs/47288120835", "https://github.com/mcpdev80/baseharbor/actions/runs/47292137473", "https://github.com/mcpdev80/baseharbor/pull/1968", "https://github.com/mcpdev80/baseharbor/actions/runs/50513121299"]
merge_heads: ["mcpdev80/baseharbor#1968@8247eee460b39e630944a9bbf4df8fbfe4689c6d"]
---

- [x] t-20261125-hunt-v51-ambient-test-env-leak · 0428-331 · Ambient os.Setenv leaks BASEHARBOR_* across tests (#1650 class) #task #release/v0-4-27 #status/closed #view/closed #board/planned #area/lifecycle #area/test-isolation #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1968](https://github.com/mcpdev80/baseharbor/pull/1968)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1892), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46276187452), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46278980349), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-331/akte.md), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47284034704), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47288120835), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47292137473), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1968), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/50513121299)  
    <!-- /generated:card -->

<!-- generated:card -->
**Owner:** lane-0428-192-hunt-v51-testenv · **Priority:** normal  
**Source:** [H-V51 akte](../evidence/r28-welle6-2026-11-27/bughunt-hv51-config-env/w196-0428-224-hunt-v51.md)  
<!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.27](../releases/v0.4.27.md)  
**Depends on:** [t-20261017-release-0-4-27-updates](t-20261017-release-0-4-27-updates.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1968](https://github.com/mcpdev80/baseharbor/pull/1968)  
**Source:** 
<!-- /generated:links -->

## Goal

Every raw `os.Setenv` call in a `_test.go` file carries a paired restore (`t.Setenv`, `defer os.Setenv`, or `os.Unsetenv`), so no ambient `BASEHARBOR_*` / XDG / PATH value leaks across parallel or sequential tests. The build fails on any unpaired raw `os.Setenv` until the six known sites are remediated.

## Scope

- In scope:
  - A CI-native lint/audit test in the `cmd/baha` test group that FAILS on any raw `os.Setenv` in a `_test.go` without a paired restore.
  - Remediation of the six known raw `os.Setenv` sites:
    - `cmd/baha/runtime_integration_test_support_test.go:110` (`BASEHARBOR_CI_RUNTIME_INTEGRATION`)
    - `cmd/baha/runtime_integration_test_support_test.go:123` (`XDG_DATA_HOME`)
    - `cmd/baha/runtime_integration_test_support_test.go:692,696` (`XDG_CONFIG_HOME` / `XDG_DATA_HOME`)
    - `cmd/baha/runtime_integration_test_support_test.go:747` (`BASEHARBOR_TARGET`)
    - `cmd/baha/shared_core_dedup_runtime_test.go:124` (`application.ProviderScopeEnv(capability.ProviderPostgreSQL)`)
    - `internal/telemetry/otlp_test.go:96` (`application.OTLPEndpointEnv` bad value)
  - The helper idiom at `runtime_integration_test_support_test.go` (return-value-as-error for `os.Setenv`) switched to `t.Setenv` + `defer` or a cleanup func.
- Out of scope:
  - Any `.github/**` change. The audit test runs in the existing `cmd/baha` CI group that already covers `_test.go` files; register it there (no new engine). If the exact trigger must be confirmed, state it in the card and do not edit the workflow.
  - F1 (generic config validation error), F2 (doc drift), F4 (precedence fact): separate dispositions, see below.

## Same-PR CI correction — Owner directive 2026-11-29

- Keep this correction in the existing product PR. The product change, its tests/fixtures, and the required test/gate mapping stay together; do not create a separate pre-PR catalog change.
- This card owns only the following source rows in `scripts/pr-gate-coverage.json`:
- `source.cmd_baha_shared_core_dedup_runtime_test_go` (`cmd/baha/shared_core_dedup_runtime_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- `source.cmd_baha_test_environment_audit_test_go` (`cmd/baha/test_environment_audit_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- `source.internal_telemetry_otlp_test_go` (`internal/telemetry/otlp_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- Preserve every existing catalog row. Do not edit `scripts/pr-gate-plan.py`, its validator, `.github/**`, or planner files handled by the Owner. The Owner is implementing the trusted-base planner fix; do not overlap that write-set.
- Shared-file integration: these row IDs are disjoint across their existing PRs. Each worker changes only its assigned IDs in its isolated branch. Before final qualification, integrate current `origin/develop` with ordinary `git merge origin/develop`, retain already landed rows, and push normally. No force push or cherry-pick. Coordinator coordinates any merge conflict and the order of develop integrations; each card's existing PR owner remains integration owner for its own candidate.
- Wait to launch fresh Hosted CI until the Owner's planner fix is available to the candidate. Then the PR owner runs and monitors the exact-head Trusted Plan, PR Selected Checks, and all task-required tests/gates through terminal status. Preserve prior evidence and avoid repeated unchanged runs.

## Acceptance

- The same-PR correction includes exactly the listed catalog row IDs, with both Docker and Podman capability surfaces and `runtime_specific: true`; no separate catalog PR or Owner-owned planner/workflow edits.

- The `cmd/baha` CI test group runs the audit test that asserts every `os.Setenv` in the package's `_test.go` files has a paired restore; the build currently fails on the six known sites and passes after remediation.
- All six raw `os.Setenv` sites carry `t.Setenv`, `defer os.Setenv`, or `os.Unsetenv`, verified by the audit test and by `grep`.
- No production code path is touched; the change is test-only.
- The audit test is a durable GitHub CI check, not a local-only/VM-only test.

## Cross-check #1650 (decision record)

#1650 (OPEN, head `lane-0428-078-perses-identity-on-resolver`, diff touches `internal/metrics/identity_dashboard_witness.go`, `cmd/baha/app_status_result.go`, `cmd/baha/app_perses_cli_test.go`) is a **Perses identity-keycloak dashboard availability** fix (real-metric witness). It is a DIFFERENT defect class than F3's test-suite ambient `os.Setenv` leakage. F3 does NOT generalize into #1650's in-lane fix; this card does not duplicate #1650's files or fix. The #1650 leakage-class category is the umbrella this card closes across ALL `_test.go` files.

## Dispositions for the other H-V51 findings

- F1 (config validation error quality): generic "runtime PostgreSQL configuration is incomplete" hides the missing credential key (`internal/runtime/config.go:59-95`). Separate minor DX card; add per-key `BASEHARBOR_<KEY> is required` errors mirroring the port path. Not in this write-set.
- F2 (doc drift): documented-but-absent provider keys (`docs/spec/service-access.md:30`, release notes). Doc-hygiene note / generated env-key registry. Not in this write-set.
- F4 (env-var precedence fact): documented precedence for Target (explicit), implicit/flag-absent for `serve.go` (`cmd/baha/context_terminal.go:204-236`, `serve.go:147-174`). No bug; recorded precedence-surface fact. No card.

## Required checks

- **Modified features:** Audit every raw `os.Setenv` in the `cmd/baha` `_test.go` files; add a regression test that fails the build on any unpaired call.
- **New features (test-isolation guard):** Register the audit test in the `cmd/baha` package test inventory and the existing CI group that covers `_test.go` files — the route already exists, no new engine, no `.github` edit. If the trigger must be confirmed, state it in the card and do not edit the workflow.
- **Hard acceptance gate:** For the audit test provide exact SHA -> test ID -> mapped CI check -> trigger -> actual run outcome. Missing registration, selection, trigger or real passing execution BLOCKS acceptance.

## Dependencies and file ownership

- Owned files: the six `_test.go` sites above plus the new audit test in `cmd/baha`.
- Shared files: none outside the test-only write-set.

## Handoff

- State: planned (intake pour). No candidate commit, no PR, no `.github` change. Reproduced vs develop tip `99d9ddebcfb6cbd107ec45a6ad5ca6656c04ac82`. Full source: akte [the lane](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-27/bughunt-hv51-config-env/w197-0428-224-intake.md).

V2 pool refill: prior owner lane-0428-192-hunt-v51-testenv has no live session, worktree, remote branch or PR. Clear stale owner before fresh isolated dispatch; existing test-only scope remains unchanged.

V2-Claim: Dauerhaftes CLAIM_READY von Lane (Handoff 37) bestätigt; Live-Session verifiziert. Produktänderungen erst nach Coordinator-GO und unabhängiger Prüfung von Owner und Status. .github/** bleibt außerhalb des Scopes.

Review candidate at exact head 3943abdc60. Coordinator verified the two runs 46276187452 and 46278980349: 11 gates pass; Trusted Plan and PR Selected Checks remain blocked by the trusted-base catalog finding OQ-6, not by product test failures. Evidence is published in the linked akte. No acceptance or merge implied.

## Exact qualification — 2026-12-04

Core #1892 head `a3ba82992455f270cc5c867f932f90f802f5abc6` failed [run 47284034704](https://github.com/mcpdev80/baseharbor/actions/runs/47284034704) because the CLI-2 regression still accepted a direct goroutine write in an inherited environment-restoration callback. The corrected sentinel passes to the callback only for a proven package key and is removed for the asynchronous write.

The revised public head is `85a8e7906acc56e7965a4c8459363a621f547c33`, based on `05e6842d87dbf419bfaa9f518877c6b415c01dba` with independent review approval of the same effective patch. [Run 47288120835](https://github.com/mcpdev80/baseharbor/actions/runs/47288120835) passed CLI-1, CLI-2 and both guided gates. At the 07:36 UTC readback the two data-capabilities jobs were still running. Develop advanced through #1929 during that run, so final qualification requires the current base.

## Development reset disposition

[#1892](https://github.com/mcpdev80/baseharbor/pull/1892) was closed unmerged at `e67f86d6270962be6f035a19cf587bf380f20f95`. Six test files included an almost 2,000-line AST audit. [Exact run 47292137473](https://github.com/mcpdev80/baseharbor/actions/runs/47292137473) failed the aggregate, both Core-less lifecycle jobs and the Native OTLP handoff. The repeat-destroy fixture expected retired wording and the OTLP failure has no proven connection to the environment-isolation change. The card returns to Planned without an owner or candidate. Keep the environment restoration and asynchronous-write regressions as the basis of a focused replacement.

## In Progress — 2026-12-11

Public status moves from Planned to In Progress: implementation has begun against this card's public scope in product PR [mcpdev80/baseharbor#1968](https://github.com/mcpdev80/baseharbor/pull/1968) (open; all PR checks green at head `13721b5f06d2f2795c5eec888eabc5125a7080f6`). The PR branch currently carries a merge conflict against the base branch; resolving it is part of the ongoing implementation work. No review completion, acceptance or integration is claimed.

### Integration reconciliation

- GitHub PR [#1968](https://github.com/mcpdev80/baseharbor/pull/1968) merged into `develop` on 2026-12-19 as `a9c86b99e8def92109eeaa84b496e3e7e5cfcff5`. The [required GitHub check](https://github.com/mcpdev80/baseharbor/actions/runs/50513121299/job/155882340028) succeeded for the merged PR head. This records the existing integration, not a new product change or a new review.
