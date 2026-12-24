---
id: t-20261224-keycloak-image-pin
card_number: "0429-046"
card_short_title: "Update Keycloak image"
type: task
areas: []
release: v0.4.29
version: ""
parent: ""
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: Update Keycloak image pin to 26.8.4. The scoped change is compatible with the current release and passes the relevant trusted…
kanban_title: 0429-046 · Update Keycloak image
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2227"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2227"]
merge_heads: ["mcpdev80/baseharbor#2227@10b0cf5f069c1f18a3439757e91f79e436f9e7e7"]
---

- [x] t-20261224-keycloak-image-pin · Update Keycloak image pin to 26.8.4 #task #release/v0-4-29 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2227](https://github.com/mcpdev80/baseharbor/pull/2227)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2227)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Depends on:** [t-20261017-release-0-4-29-cleanup](t-20261017-release-0-4-29-cleanup.md)  
**Required by:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Owner:** mcpdev80  
**Priority:** not set  
**PRs:** [baseharbor#2227](https://github.com/mcpdev80/baseharbor/pull/2227)  
**Source:** 
<!-- /generated:links -->

## Goal

Update Keycloak image pin to 26.8.4. The scoped change is compatible with the current release and passes the relevant trusted checks.

## Scope

- In scope: Bump KeycloakImage in internal/identityprovider/keycloak_files.go (26.8.0->26.8.4, verified digest).
- Allowed implementation paths: `internal/identityprovider/keycloak_files.go`, `internal/identityprovider/keycloak_image_test.go`, and `.github/workflows/pre-release.yml` (only the six Keycloak version assertions). Preserve other concurrent action and Go toolchain pin changes when synchronizing with develop.
- Out of scope: No unrelated identity migrations, storage changes, additional image updates, old release inventory rewrites, new catalog-only/helper PR, or weakened test. The existing immutable v0.4.24 inventory stays unchanged.

## Acceptance

- Verify 26.8.4 multi-architecture OCI index digest against the registry and use the exact full independently verified image reference as the test oracle, not the implementation constant under test or only substring matching. All single and HA members must use that exact immutable reference. Preserve historical v0.4.24 inventory bytes and name the current bootstrap test for its actual invariant. Update only the existing six pre-release Keycloak version assertions.
- Trusted Plan resolves; source-contracts, identity-provider-package-tests, CLI checks, atomic/docker/identity + atomic/podman/identity pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Verify Keycloak 26.8.4 image digest and compatibility; run identity-provider package tests, source-contracts, CLI build/vet/guided checks, CI policy, actionlint, planner tests, and exact Trusted Plan routing. Atomic Docker identity and rootless Podman identity tests both pass.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
