---
id: t-20261120-r28-prune-key-too-coarse
card_number: 0428-194
card_short_title: prune key too coarse
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-194 · prune key too coarse
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity, t-20261120-r28-signal-one-active-write-path]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2016]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2016@eaa48c3b7483add5c420d63b29ad75495a10d5fd"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49185905471", "https://github.com/mcpdev80/baseharbor/actions/runs/49189318311"]
kanban_scope: ["internal/observability/registry.go", "internal/application/shared_backends_resources_runtime.go", "internal/application/shared_backends_resources_runtime_test.go"]
kanban_acceptance: ["Start 0428-194 after 0428-193 is accepted and merged into develop. Keep one active writer to internal/observability/registry.go across 0428-189–194.", "Use environment:<env> solely as the sharing boundary. PruneOwnedPlatformSources must match canonical registered OwnerApplication/product identity from 0428-078 as well as provider, class, scope and sharing boundary. Fail closed on missing or ambiguous identity. keepIDs protects explicit IDs within that owner scope.", "Destroy product A on environment:core and prove its matching non-kept PostgreSQL and Valkey sources are removed, kept IDs survive, and equivalent product B sources on the same boundary are unchanged. Remove the owner match temporarily and archive the regression failure verbatim.", "Run the regression through normal Go package discovery in ci.yml via PR · Affected Go packages (go-unit-tests also discovers it when selected). Record the test, job, trigger and executed result at the exact Core candidate SHA."]
---

- [x] t-20261120-r28-prune-key-too-coarse · Pruning is keyed by provider/class/scope only, so it can drop another product signal of the same class. #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#2016](https://github.com/mcpdev80/baseharbor/pull/2016)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49185905471), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49189318311)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md), [t-20261120-r28-signal-one-active-write-path](t-20261120-r28-signal-one-active-write-path.md)  
**Required by:** [t-20261120-r28-registerprovider-signal-failclosed](t-20261120-r28-registerprovider-signal-failclosed.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#2016](https://github.com/mcpdev80/baseharbor/pull/2016)  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:274-291`: the prune key does not carry the owning boundary tightly enough, so a prune meant for one product can remove a different product signal of the same provider and class. Same failure family the owner stopped twice today (0428-166, 0428-184).

## Ownership contract

Use `environment:<env>` solely as the sharing boundary. Require
`PruneOwnedPlatformSources` to match the concrete registered product's
canonical `OwnerApplication` identity from
[0428-078](t-20261114-r28-perses-dashboard-identity.md) in addition to
provider, class, scope and sharing boundary. Pass that identity from the
destroy path. If ownership is missing or ambiguous, fail closed. Preserve
entries whose ownership cannot be verified and never delete a foreign entry.
Within the verified owner scope, `keepIDs` protects explicitly listed IDs.

## Acceptance

1. Destroy product A on `environment:core` through the shared-backend
   destroy path. Verify that A's matching non-kept PostgreSQL and Valkey
   platform sources are removed, explicitly kept IDs survive, and product
   B's equivalent sources with the same provider, class, scope and exact
   sharing boundary remain unchanged. Preserve existing other-boundary
   survival and prune retry assertions.
2. Verify that missing or ambiguous product identity fails closed with
   registry entries intact. Temporarily remove the owner comparison from
   the prune predicate, show that the same-boundary foreign-source survival
   assertion fails, and archive the failure output verbatim. Restore the
   predicate before submitting the candidate.
3. **Test binding (normal auto-discovery)** for the new
   `TestSharedDestroyPrunesOnlyRegisteredProductSources` and the existing
   `TestSharedDestroyRemovesOwnedPlatformSources`,
   `TestSharedDestroyPreservesForeignPlatformSources`, and
   `TestSharedDestroyKeepsEnvironmentForRegistryPruneRetry` in
   `github.com/mcpdev80/baseharbor/internal/application`.
   Use isolated `BASEHARBOR_STATE_DIR` and shared-backend state in
   `t.TempDir()`, the existing no-op runtime fixture, and the real registry.
   The regression itself requires no running database or container runtime.
   On `opened`, `synchronize`, `reopened` or `ready_for_review` for a
   non-draft Core PR against `develop`, changes to the scoped destroy caller
   or its regression select `./internal/application` through
   `scripts/pr-unit-database.sh affected` in **PR · Affected Go packages**
   (`pr_affected_go`) in `.github/workflows/ci.yml`. When the planner
   selects `go-unit-tests` with full unit scope, the affected job defers to
   the existing **PR · Go unit · packages** shard in the same workflow.
   Record the exact test, executed check, selecting paths and PR event, and
   result at the exact Core candidate SHA. A missing or skipped test does
   not pass.
   [Core CI workflow](https://github.com/mcpdev80/baseharbor/blob/8141ea8f3096624db2027826f10b4f3c66863442/.github/workflows/ci.yml#L1633)

## Boundaries

Limit Core changes to the `PruneOwnedPlatformSources` site added by
[Core #1715](https://github.com/mcpdev80/baseharbor/pull/1715) in
`internal/observability/registry.go`, the identity handoff at its
shared-backend destroy caller in
`internal/application/shared_backends_resources_runtime.go`, and the focused
regressions in `internal/application/shared_backends_resources_runtime_test.go`.
Preserve the existing registry schema, registration guards and CI routing.

## Implementation order

Keep the accepted [0428-078](t-20261114-r28-perses-dashboard-identity.md)
schema prerequisite. Start 0428-194 implementation only after
[0428-193](t-20261120-r28-signal-one-active-write-path.md) is accepted and
merged into `develop`. This is the next serialized implementation card
behind 0428-193. Keep one active writer to
`internal/observability/registry.go` across 0428-189–194.


## Acceptance evidence — 2026-12-14

[Core #2016](https://github.com/mcpdev80/baseharbor/pull/2016) limits per-product pruning to the protected owner and keeps explicit whole-boundary teardown separate. Its first head `cf27cfe52c9bf92df9ce4302ed429b0725eb4305` passed the selected checks. The integration branch advanced, so the byte-identical product diff was reconciled as `eaa48c3b7483add5c420d63b29ad75495a10d5fd` on `438dabc9233cb88d73e9439318853203aa6ea173`. Synchronizing the PR selected the affected Go-package job, which ran `scripts/pr-unit-database.sh affected` and passed `internal/application`. The Podman data-capabilities job and required aggregate passed on the same head. Core merged it as `a4ad06ee4b479df3ed9739a288a290b6e5edcb6c`. [Exact-head run](https://github.com/mcpdev80/baseharbor/actions/runs/49189318311) · [Affected Go packages](https://github.com/mcpdev80/baseharbor/actions/runs/49189318311/job/151320538351) · [Podman execution](https://github.com/mcpdev80/baseharbor/actions/runs/49189318311/job/151321055534) · [Merge commit](https://github.com/mcpdev80/baseharbor/commit/a4ad06ee4b479df3ed9739a288a290b6e5edcb6c)

The local regression uses the real signal registry and shared-backend release path. `TestSharedDestroyPrunesOnlyRegisteredProductSources`, the existing whole-boundary removal, foreign-source survival and retry tests, and the missing or ambiguous identity regressions passed on the revised head. Removing the owner comparison produced this failure. The comparison was restored before the PR was pushed.

```text
=== RUN   TestSharedDestroyPrunesOnlyRegisteredProductSources
    shared_backends_resources_runtime_test.go:231: product-b same-boundary sources were wiped: map[string]bool{"postgresql:shared:core:product-a:kept":true}
--- FAIL: TestSharedDestroyPrunesOnlyRegisteredProductSources (1.70s)
FAIL
FAIL	github.com/mcpdev80/baseharbor/internal/application	1.705s
FAIL
```

## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
