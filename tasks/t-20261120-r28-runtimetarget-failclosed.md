---
id: t-20261120-r28-runtimetarget-failclosed
card_number: 0428-190
card_short_title: empty target accepted
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: ""
kanban_title: 0428-190 · empty target accepted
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
kanban_acceptance: ["One product PR contains the target fail-closed fix and its focused regression; it changes only internal/observability/registry.go and internal/observability/registry_test.go. At current develop 8141ea8f3096624db2027826f10b4f3c66863442, re-trace SignalSource.Validate, RegisterProviderSignals and ParseRuntimeTarget before editing; do not reuse historical f5284f4b facts.", "The regression proves that a valid own runtime target registers, an empty target fails with a distinct error, and a foreign runtime target fails with a distinct error. A nonblank bare endpoint is not treated as proof of ownership; preserve compatibility for existing platform callers according to the current source contract.", "The required focused tests run through existing PR · Affected Go packages for ./internal/observability via .github/workflows/ci.yml pr_affected_go and scripts/pr-unit-database.sh affected; record test → check/gate → trigger → exact-head execution result. No CI workflow change is authorized. Complete this card before any 0428-189/191/193/194 source work because those cards overlap internal/observability/registry.go; do not change their cards, holds or stops."]
---

- [ ] t-20261120-r28-runtimetarget-failclosed · An empty or foreign runtime target is accepted instead of failing closed. #task #release/v0-4-28 #status/planned #view/ready #kind/bug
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

`internal/observability/registry.go:257-272`: empty targets and targets owned by someone else go through the same branch as valid ones. A registration can therefore bind a signal to nothing, or to another tenant target, and still report success.

## Implementation outcome

This is the first serialized implementation slice after 0428-078. Its outcome
is to make runtime-target registration fail closed when the target is empty or
when the registering scope cannot prove ownership, without changing unrelated
registry persistence behavior.

The historical diagnosis was made against develop `f5ce95af`; do not carry its
line numbers or conclusions forward as current facts. Before source work,
re-trace `SignalSource.Validate`, `RegisterProviderSignals` and
`ParseRuntimeTarget` on current develop `8141ea8f3096624db2027826f10b4f3c66863442`
(the merge of 0428-078 / PR #1855). Rebuild the regression from that current
source and preserve compatibility for existing platform callers that use bare
endpoint targets.

## Acceptance

1. Start by reconciling current develop with merged 0428-078 at head
   `8141ea8f3096624db2027826f10b4f3c66863442` and re-confirm the registration,
   validation and target-parsing paths. Do not reuse historical `f5ce95af` or
   `f5284f4b` facts as current evidence.
2. One product PR contains both the fix and its focused regression. A valid own
   runtime target registers; an empty target fails with a distinct error; a
   foreign runtime target fails with a distinct error.
3. A nonblank bare endpoint is not treated as proof of ownership. Any compatibility
   behavior for existing platform callers must follow the current source contract
   and be covered by the focused regression rather than being inferred from the
   stale diagnosis.
4. Record each required test as test → check/gate → trigger → execution result
   at the exact candidate SHA. Missing, skipped or failing mandatory coverage is
   not acceptance.

## Test binding and existing CI route

- **Test binding (select exactly one):** ☒ normal (Go package auto-discovery in
  `./internal/observability`) · ☐ contract → `REQUIRED_CLIENT_TESTS` or package
  equivalent · ☐ new check/catalog.
- The focused tests use only the shared temporary state root and in-process
  registration fixtures; no Docker, Podman, real database, remote Connector or
  cross-repository journey is added.
- Existing route: **PR · Affected Go packages** selects
  `./internal/observability` through `.github/workflows/ci.yml` `pr_affected_go`
  and `scripts/pr-unit-database.sh affected`. State this route in the product PR;
  do not add or change a CI workflow.

## Owner decision — 2026-11-25

Registration must fail closed when the target is empty or when the registering
scope cannot prove ownership of that target. The registry may mutate only targets
proven to belong to the registering scope; no implicit foreign-target access or
ownership bypass is allowed.

## Boundaries

The product PR may change only `internal/observability/registry.go` and focused
tests in `internal/observability/registry_test.go`. Do not restructure
`registryPath`, add target-uid/root fields, or change unrelated persistence
behavior. If current source shows that the ownership proof cannot be implemented
within this boundary, stop and report the conflict instead of broadening the PR.

## Serialization gate

0428-078 is merged at head `8141ea8f3096624db2027826f10b4f3c66863442`; this card
is the first implementation slice after that merge. Complete 0428-190 before any
0428-189/191/193/194 source work because those cards overlap
`internal/observability/registry.go`. Do not change their cards, holds or stops.
0428-192 is already closed/accepted and remains unchanged.

After this card is accepted, serialize the remaining overlapping source slices in
this order: 0428-189 (restart persistence qualification), then 0428-191 (partial
provider registration), then 0428-193 (divergent Update and UpdateSignal write
paths), then 0428-194 (prune key too coarse). Each depends on the merged post-078
schema and must wait for the previous slice to be accepted; rebase onto current
`develop` before starting each one. This note does not change those cards or
authorize their source work in this PR.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
