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
kanban_status: active
kanban_lane: active
kanban_summary: Update Keycloak image pin to 26.8.4. The scoped change is compatible with the current release and passes the relevant trusted…
kanban_title: 0429-046 · Update Keycloak image
priority: ""
depends_on: [t-20261017-release-0-4-29-cleanup]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2227"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261224-keycloak-image-pin · Update Keycloak image pin to 26.8.4 #task #release/v0-4-29 #status/active #view/active #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80  
    **PR:** [baseharbor#2227](https://github.com/mcpdev80/baseharbor/pull/2227)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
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
- Allowed implementation paths: `internal/identityprovider/keycloak_files.go`.
- Out of scope: No unrelated identity migrations, storage changes or additional image updates.

## Acceptance

- Trusted Plan resolves; source-contracts, identity-provider-package-tests, CLI checks, atomic/docker/identity + atomic/podman/identity pass.
- One card, one existing or new product PR against develop; relevant CI corrections belong in that same product PR if needed and permitted. No separate unapproved CI helper.
- Verify exact current head, checks and review before merge. Do not claim skipped mandatory checks as passed.

## Required checks

- Verify Keycloak 26.8.4 image digest and compatibility; run identity-provider package tests, source-contracts and CLI checks; atomic Docker identity and rootless Podman identity tests both pass.
- Record exact source SHA, selected test IDs/gates, relevant and irrelevant routing proof, trigger and actual CI run outcome. Add/adapt affected tests and mappings in the same product PR; do not weaken protected checks.

## Dependencies and scope

- Product prerequisites: `t-20261017-release-0-4-29-cleanup`.
- Scope boundaries: no dependency on the parent coordination card 0429-014; its acceptance depends on these product results. Preserve release freeze and review/merge rules.

## Public status history and evidence

- Scoped release intake decision recorded; pending implementation and verified CI evidence. Product PR and acceptance evidence must be linked here.
