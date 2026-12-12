---
id: t-20261120-r28-restart-persist-signal-dump
card_number: 0428-189
card_short_title: restart drops signal state
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: ""
kanban_title: 0428-189 · restart drops signal state
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1855", "https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442"]
kanban_scope: ["internal/observability/registry.go", "internal/observability/registry_test.go"]
kanban_acceptance: ["One product PR contains the persistence fix and its focused regression; it changes only internal/observability/registry.go and internal/observability/registry_test.go, with any subprocess helper narrowly in that test file. A MetricsSource round-trip retains Kind, Protocol, Mode and SemanticConvention.", "A parent test registers/persists signals, starts a fresh subprocess with the same BASEHARBOR_STATE_DIR, and compares the persisted/reloaded (id, kind, provider, class, scope, target) multiset for exact equality, with no missing or duplicate entries. The fixture uses the post-0428-078 schema at product head 71a770f270ae0359f8597f22d3d5d26801154205 (merge 8141ea8f3096624db2027826f10b4f3c66863442), does not rely on in-memory state or sleeps, and includes a negative/discriminating regression that fails on the current lossy round-trip.", "The required focused tests run through existing PR · Affected Go packages for ./internal/observability via .github/workflows/ci.yml pr_affected_go and scripts/pr-unit-database.sh affected; record test → check/gate → trigger → exact-head execution result. No CI workflow change is authorized. Complete this card before any 0428-190/191/193/194 source work because those cards overlap internal/observability/registry.go; do not change their cards, holds or stops."]
---

- [ ] t-20261120-r28-restart-persist-signal-dump · Persisted signal state is written as a dump that a restart does not fully re-establish. #task #release/v0-4-28 #status/planned #view/ready #kind/bug
    <!-- generated:card -->
    **Prerequisites accepted**  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1855), [proof 2](https://github.com/mcpdev80/baseharbor/commit/8141ea8f3096624db2027826f10b4f3c66863442)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:306-312`: persistence writes a dump of the in-memory list, and on a second start not every entry the first run registered is re-established through the same path. After a restart a signal that was live before can be missing or duplicated, with no error anywhere.

## Implementation outcome

This is the first implementation card for the restart-persistence slice. Its
single outcome is to preserve `MetricsSource` metadata through persistence and
prove that a fresh process reloads the same persisted signals.

The historical diagnosis was made against develop `f5284f4b`; do not carry its
line numbers, state assumptions or findings forward as current facts. Before
source work, reconcile the current `develop` checkout with merged PR #1855 and
re-trace registration, persistence, reload/filter and key behavior. Rebuild the
fixture from that current source while retaining the post-0428-078 schema
witness below.

## Acceptance

1. Start by reconciling current `develop` with merged PR #1855 at head
   `71a770f270ae0359f8597f22d3d5d26801154205` (merge
   `8141ea8f3096624db2027826f10b4f3c66863442`) and re-confirm the persistence
   path. Do not reuse historical `f5284f4b` facts as current evidence.
2. One product PR contains both the fix and its focused regression. A
   `MetricsSource` round-trip retains `Kind`, `Protocol`, `Mode` and
   `SemanticConvention`.
3. A parent test registers/persists signals, starts a fresh subprocess with the
   same `BASEHARBOR_STATE_DIR`, and compares the persisted/reloaded
   `(id, kind, provider, class, scope, target)` multiset for exact equality,
   with no missing or duplicate entries.
4. The fixture uses the post-0428-078 schema pinned to product head
   `71a770f270ae0359f8597f22d3d5d26801154205` (merge
   `8141ea8f3096624db2027826f10b4f3c66863442`). It does not rely on in-memory
   state or sleeps. Include a negative or otherwise discriminating regression
   that fails on the current lossy round-trip.
5. Record each required test as test → check/gate → trigger → execution result
   at the exact candidate SHA. Missing, skipped or failing mandatory coverage is
   not acceptance.

## Test binding and existing CI route

- **Test binding (select exactly one):** ☒ normal (Go package auto-discovery in
  `./internal/observability`) · ☐ contract → `REQUIRED_CLIENT_TESTS` or package
  equivalent · ☐ new check/catalog.
- The focused tests use only the shared temporary state root and a fresh
  subprocess; no Docker, Podman, real database, remote Connector or
  cross-repository journey is added.
- Existing route: **PR · Affected Go packages** selects
  `./internal/observability` through `.github/workflows/ci.yml` `pr_affected_go`
  and `scripts/pr-unit-database.sh affected`. State this route in the product PR;
  do not add or change a CI workflow.

## Boundaries

The product PR may change only `internal/observability/registry.go` and focused
tests in `internal/observability/registry_test.go`; any subprocess helper must
remain narrowly in that test file. No other product files are in scope.

## Serialization gate

0428-078 is merged at head `71a770f270ae0359f8597f22d3d5d26801154205`, merge
`8141ea8f3096624db2027826f10b4f3c66863442`; the fixture must use that post-078
schema. Complete 0428-189 before any 0428-190/191/193/194 source work because
those cards overlap `internal/observability/registry.go`. Do not change their
cards, holds or stops. 0428-192 is already closed/accepted and remains unchanged.

After this card is accepted, serialize the remaining overlapping source slices
in this order: 0428-190 (empty or foreign target acceptance), then 0428-191
(partial provider registration), then 0428-193 (divergent Update and
UpdateSignal write paths), then 0428-194 (prune key too coarse). Each depends
on the merged post-078 schema and must wait for the previous slice to be
accepted; rebase onto current `develop` before starting each one. This note
does not change those cards or authorize their source work in this PR.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
