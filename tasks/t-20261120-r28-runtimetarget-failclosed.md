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
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-190 · empty target accepted
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2008"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2008@c511963f4d9f842db33cf3f0f3b4ead35478d2c6"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49197931428"]
kanban_scope: ["internal/observability/registry.go", "internal/observability/provider_registration.go", "internal/application/runtime_observability.go", "internal/identityprovider/keycloak_realization.go", "cmd/baha/app_identity_dashboard_status_test.go"]
kanban_acceptance: ["Validate runtime:// ownership in registration context. Compare the parsed runtime project to the verified project bound to the exact OwnerApplication. Reject empty targets and runtime targets with a missing owner, malformed format or foreign owner.", "Cover a valid owned runtime target, missing owner, malformed runtime target, foreign owner and bare host:port compatibility for Telemetry, Logs and Tempo. Bare host:port is an external endpoint only.", "Use the existing PR · Affected Go packages and any existing gates selected by the two production callers. Keep registry edits serialized across 0428-189–194."]
---

- [x] t-20261120-r28-runtimetarget-failclosed · An empty or foreign runtime target is accepted instead of failing closed. #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#2008](https://github.com/mcpdev80/baseharbor/pull/2008)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49197931428)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#2008](https://github.com/mcpdev80/baseharbor/pull/2008)  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:257-272`: empty targets and targets owned by someone else go through the same branch as valid ones. A registration can therefore bind a signal to nothing, or to another tenant target, and still report success.

## Acceptance

1. Reject an empty target. In provider registration, apply
   `ParseRuntimeTarget` only to `runtime://` targets. Require its project to
   match the project's runtime evidence and require the owner in that evidence
   to equal the registration context's `OwnerApplication` exactly.
   Reject a missing owner, malformed runtime target or foreign owner.
   Return an error that identifies the rejection reason.
2. Accept bare `host:port` for existing Telemetry, Logs and Tempo
   registrations as an external endpoint only.
3. Focused registration regressions cover successful registration of an
   owned runtime target, rejection of a missing owner, malformed runtime
   target and foreign owner, and bare `host:port` compatibility for
   Telemetry, Logs and Tempo.

- **Test binding (normal auto-discovery).** On a non-draft Core PR against
  `develop`, a diff touching the scoped files or focused tests in
  `internal/observability/` selects `./internal/observability` through
  **PR · Affected Go packages** (`pr_affected_go`), which runs
  `scripts/pr-unit-database.sh affected`. Use the existing route without CI
  workflow changes. Record the focused test names, selecting diff and
  executed results at the exact Core candidate SHA.


## Owner decision — 2026-11-25

Registration must fail closed when the target is empty or when the
registering scope cannot prove ownership of a runtime target. The registry
may mutate only runtime targets proven to belong to the registering scope.
Keep that proof in registration context using the existing `SignalSource`
schema.

## Boundaries

`internal/observability/registry.go`,
`internal/observability/provider_registration.go` and their focused tests.
`internal/application/runtime_observability.go` and
`internal/identityprovider/keycloak_realization.go` supply the verified owner
and project at their existing registration calls.
`cmd/baha/app_identity_dashboard_status_test.go` supplies the same proof in
its two existing dashboard fixtures.
Do NOT restructure registryPath and do NOT add target-uid/root fields - that
schema work is the owner 0428-078 card (see [Read-only start and source-edit gate](#read-only-start-and-source-edit-gate)).

## Read-only start and source-edit gate

The read-only diagnosis could start independently of
[0428-078](t-20261114-r28-perses-dashboard-identity.md). It traces registration
callers, ownership proof and validators, and reports source references,
schema questions and the minimal regressions and CI route.

The prerequisite merge of 0428-078 is recorded on that card. Cards
0428-189–194 share the source-edit gate and proceed one writer at a time.
With [0428-194](t-20261120-r28-prune-key-too-coarse.md) accepted and integrated
through Core [#2016](https://github.com/mcpdev80/baseharbor/pull/2016), this
card owns the next registry edit. The two production callers and the existing
CLI fixture supply transient proof through the registration context. The
`SignalSource` schema and registry path remain governed by 0428-078.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).

## Acceptance evidence — 2026-12-14

Core [PR #2008](https://github.com/mcpdev80/baseharbor/pull/2008) merged into
`develop` as `34f6fd98304d2152b28f2f08aa3d1f92c88f7bdc`. The integrated
tree matches tested head `c511963f4d9f842db33cf3f0f3b4ead35478d2c6` at
base `7442787753fd82a58a8f89968e1cc47c68eec6bb`.

`TestRegisterProviderSignalsRequiresOwnershipOfTheSelectedRuntimeProject`
covers an owned runtime target and fail-closed rejection of an empty,
malformed or foreign target or missing ownership proof, with external
host-and-port compatibility for Telemetry, Logs and Tempo. Verified
application and Keycloak callers supply the proof at registration time.
The observability production diff selected the affected Go package check,
and the caller changes selected the runtime checks. The exact
[Selected CI run](https://github.com/mcpdev80/baseharbor/actions/runs/49197931428)
passed affected Go packages, Docker identity, Docker data capabilities,
Docker and Podman observability, and the required PR Selected Checks.
