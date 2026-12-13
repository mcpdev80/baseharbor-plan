---
id: t-20261120-r28-registerprovider-signal-failclosed
card_number: 0428-191
card_short_title: provider signal not closed
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: ""
kanban_title: 0428-191 · provider signal not closed
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity, t-20261120-r28-prune-key-too-coarse]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_scope: ["internal/observability/provider_registration.go", "internal/observability/registry.go", "internal/observability/registry_test.go"]
kanban_acceptance: ["Reject a same-(ID, provider) registration whose existing non-empty OwnerApplication differs from the incoming owner, returning an error; do not silently skip it.", "Make the registration mutation atomic on that owner conflict: if legacy or pre-target rebooking ran before the conflict, leave the persisted registry byte-for-byte unchanged. Add a regression that seeds a rebookable legacy entry and a conflicting owner entry, invokes registration, and asserts both the error and unchanged registry contents.", "The registry.go edits are serialized after 0428-190, 0428-193, and 0428-194, in that order. Keep the 0428-078 target/state-root schema unchanged.", "The registry package test is selected by the Release Source Preflight job in .github/workflows/ci.yml through go test ./internal/...; the repository validation job also runs go test ./...."]
---

- [ ] t-20261120-r28-registerprovider-signal-failclosed · RegisterProviderSignals keeps a registration that should have been refused for an unwanted signal. #task #release/v0-4-28 #status/planned #view/ready #kind/bug
    <!-- generated:card -->
    **Waiting for prerequisites**  
    **Needs:** [t-20261120-r28-prune-key-too-coarse](t-20261120-r28-prune-key-too-coarse.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md), [t-20261120-r28-prune-key-too-coarse](t-20261120-r28-prune-key-too-coarse.md)  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:180-255`: an undesired or unresolvable signal is stored anyway instead of aborting the registration. A provider that fails part of its registration therefore leaves a half-valid registry that later phases read as complete.

## Acceptance

1. Reject a same-(ID, provider) registration whose existing non-empty `OwnerApplication` differs from the incoming owner, returning an error. Do not silently skip an ownership conflict.
2. Make the registration mutation atomic on that conflict. A regression prepares a rebookable legacy entry and a conflicting owner entry, invokes registration, and asserts both the error and unchanged persisted registry contents.
3. The registry package test is selected by the `Release Source Preflight` job in `.github/workflows/ci.yml` via `go test ./internal/...`; the repository validation job also runs `go test ./...`.

## Boundaries

internal/observability/provider_registration.go, internal/observability/registry.go, and internal/observability/registry_test.go. Keep the 0428-078 target/state-root schema unchanged. Serialize registry writes after 0428-190, 0428-193, and 0428-194, in that order.

## Current post-078 reconciliation (2026-12-13)

At develop `99fb1b15007d886d98b54c46b47b577106fa50df`,
`internal/observability/provider_registration.go` rebooks legacy and pre-target
sources inside `mutate` before checking for an owner collision. The collision
sets an error and returns the already-rebooked sources with a nil callback
error; `mutateChanged` therefore persists those changes before
`RegisterProviderSignals` returns the collision error. The rejection behavior
is already error-based, but its side effects are not atomic.

An architecture decision on 2026-12-13 confirms fail-closed rejection with an
error and requires all mutations from a conflicting registration to roll back.
The focused regression prepares a rebookable entry plus a conflicting owner,
then asserts the error and unchanged registry contents. The existing CI route
is Release Source Preflight (`go test ./internal/...`); the validation job also
runs `go test ./...`.

The registry.go writer sequence remains 0428-190 → 0428-193 → 0428-194 →
0428-191. This card depends on 0428-194, which in turn remains downstream of
0428-078. No change to the 0428-078 registry schema is in scope.


## Cross-reference (bughunt-hv26 F2, by-design, no new card)

Hunt H-V26 F2 records a different spot from this card's consent surface: `--confirm-candidate` is required only
where `record.Source.Kind == "repository" && state == "applying"` (`cmd/baha/deployment_record.go:520-521`,
fail-closed leaf at `:528-573` via `finalizeCandidateConsent`, `cmd/baha/app_candidate_consent.go:180-206`), with
CLI/`up`/remote/MCP all routed through the one context override (`app_candidate_consent.go:50-52`, `:63-67`,
`cmd/baha/mcp_tools.go:486`). Managed-app create uses a non-repository source and is excluded by design.
This card stays the owner of its own consent surface; see dossier
`evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).
