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
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: 0428-191 · provider signal not closed
priority: ""
depends_on: [t-20261114-r28-perses-dashboard-identity, t-20261120-r28-prune-key-too-coarse]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2018"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2018@e4c8cc8b96f3c99f78dbac8dd9ba8e41b029281a"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49201991607"]
kanban_scope: ["internal/observability/provider_registration.go", "internal/observability/registry.go", "internal/observability/registry_test.go", "internal/identityprovider/keycloak_legacy_migration_integration_test.go"]
kanban_acceptance: ["Reject a same-(ID, provider) registration whose existing non-empty OwnerApplication differs from the incoming owner, returning an error; do not silently skip it.", "Make the registration mutation atomic on that owner conflict: if legacy or pre-target rebooking ran before the conflict, leave the persisted registry byte-for-byte unchanged. Add TestRegisterProviderSignalsOwnerConflictRollsBackRebooking in registry_test.go; seed a rebookable legacy entry and a conflicting owner entry, invoke registration, and assert both the error and unchanged registry contents.", "Test binding (normal auto-discovery): package github.com/mcpdev80/baseharbor/internal/observability; isolate BASEHARBOR_STATE_DIR with t.TempDir(). Go changes on pull_request events opened, synchronize, reopened, ready_for_review, or converted_to_draft against develop select PR · Affected Go packages (pr_affected_go), which runs scripts/pr-unit-database.sh affected. Record the selected check and actual result at the exact Core candidate SHA. No per-test catalog or new check is needed.", "The registry.go edits are serialized after 0428-190, 0428-193, and 0428-194, in that order. Keep the 0428-078 target/state-root schema unchanged."]
---

- [x] t-20261120-r28-registerprovider-signal-failclosed · RegisterProviderSignals keeps a registration that should have been refused for an unwanted signal. #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#2018](https://github.com/mcpdev80/baseharbor/pull/2018)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49201991607)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md), [t-20261120-r28-prune-key-too-coarse](t-20261120-r28-prune-key-too-coarse.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#2018](https://github.com/mcpdev80/baseharbor/pull/2018)  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-V17 (2026-11-20, develop f5ce95afce1c)

Hunt akte: `evidence/r28-welle4-2026-11-20/bughunt-hv17-restart-desk/round-1.md`, slice "restart / persistence desk",
base witnessed against develop `f5ce95afce1cfec053dd7717ed05e89bfe153535`.

`internal/observability/registry.go:180-255`: an undesired or unresolvable signal is stored anyway instead of aborting the registration. A provider that fails part of its registration therefore leaves a half-valid registry that later phases read as complete.

## Acceptance

1. Reject a same-(ID, provider) registration whose existing non-empty `OwnerApplication` differs from the incoming owner, returning an error. Do not silently skip an ownership conflict.
2. Make the registration mutation atomic on that conflict. `TestRegisterProviderSignalsOwnerConflictRollsBackRebooking` prepares a rebookable legacy entry and a conflicting owner entry, invokes registration, and asserts both the error and unchanged persisted registry contents.

- **Test binding (normal auto-discovery).** Add `TestRegisterProviderSignalsOwnerConflictRollsBackRebooking` in `registry_test.go`, package `github.com/mcpdev80/baseharbor/internal/observability`. Use `t.TempDir()` for `BASEHARBOR_STATE_DIR`; the regression requires no external service. On `pull_request` events `opened`, `synchronize`, `reopened`, `ready_for_review`, or `converted_to_draft` against `develop`, any changed Go file sets `go_changed` and selects **PR · Affected Go packages** (`pr_affected_go`). The [Core CI workflow at the verified develop commit](https://github.com/mcpdev80/baseharbor/blob/99fb1b15007d886d98b54c46b47b577106fa50df/.github/workflows/ci.yml) runs `scripts/pr-unit-database.sh affected` to select and execute the affected package. Ordinary package discovery is the route; no per-test catalog or new check is needed. Record the selected check and actual result at the exact Core candidate SHA.

## Boundaries

internal/observability/provider_registration.go, internal/observability/registry.go, and internal/observability/registry_test.go. Keep the 0428-078 target/state-root schema unchanged. Serialize registry writes after 0428-190, 0428-193, and 0428-194, in that order.

The existing caller regression in
`internal/identityprovider/keycloak_legacy_migration_integration_test.go`
expected a rejected registration to persist the legacy rebooking. Update
that one test for the rollback decision. Verify the unchanged persisted
registry on collision and retain the successful rebooking, listing and
removal assertions under a successful registration. The same affected Go
check covers both the observability and identity provider packages.

## Current post-078 reconciliation (2026-12-13)

At develop `99fb1b15007d886d98b54c46b47b577106fa50df`,
`internal/observability/provider_registration.go` rebooks legacy and pre-target
sources inside `mutate` before checking for an owner collision. The collision
sets an error and returns the already-rebooked sources with a nil callback
error; `mutateChanged` therefore persists those changes before
`RegisterProviderSignals` returns the collision error. The rejection behavior
is already error-based, but its side effects are not atomic.

The [owner-conflict rollback decision](../decisions/2026-12-13-provider-registration-owner-conflict.md)
records fail-closed rejection with an error and rollback of all mutations from
a conflicting registration. The focused regression prepares a rebookable
entry plus a conflicting owner, then asserts the error and unchanged registry
contents. The PR route is package auto-discovery via **PR · Affected Go
packages** (`pr_affected_go`), which runs
`scripts/pr-unit-database.sh affected` for changed Go files.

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


## Acceptance evidence — 2026-12-14

Core [PR #2018](https://github.com/mcpdev80/baseharbor/pull/2018) merged into
`develop` as `49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49`. Its integrated
tree matches tested head `e4c8cc8b96f3c99f78dbac8dd9ba8e41b029281a` at
base `34f6fd98304d2152b28f2f08aa3d1f92c88f7bdc`.

`TestRegisterProviderSignalsOwnerConflictRollsBackRebooking` and
`TestRegisterKeycloakSignalsRollsBackLegacyRebookOnCollision` both detected
the persisted-byte change on the base tree and passed with the fix. The
Keycloak test also verifies successful rebooking, listing and removal
after a subsequent accepted registration. The exact
[Selected CI run](https://github.com/mcpdev80/baseharbor/actions/runs/49201991607)
passed the affected Go packages, identity provider package validation,
Docker identity and the required PR Selected Checks.
