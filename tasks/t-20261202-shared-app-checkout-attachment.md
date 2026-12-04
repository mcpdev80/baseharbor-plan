---
id: t-20261202-shared-app-checkout-attachment
card_number: 0428-423
card_short_title: explicitly attach a checkout
type: task
areas: [identity]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: "An authorized second checkout can explicitly attach to the same installation's application as the first checkout. Both resolve…"
kanban_title: 0428-423 · explicitly attach a checkout
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: ["mcpdev80/baseharbor#777"]
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1388", "https://github.com/mcpdev80/baseharbor/blob/develop/cmd/baha/app_repository_identity.go", "https://github.com/mcpdev80/baseharbor/pull/1937"]
kanban_scope: [cmd/baha/app_repository_identity.go, cmd/baha/app_repository_identity_test.go, cmd/baha/application_adoption.go, cmd/baha/application_adoption_test.go, internal/application/identity_resolution.go, internal/application/app_binding_contract_test.go]
kanban_acceptance: ["A second authorized checkout can explicitly attach to an existing application identity at the same installation, Target, and environment; it observes the canonical Core-assigned app ID and current revision without creating a per-checkout duplicate.", "Resolve the attachment by explicit installation + application ID + Target + environment. Names, paths, and Git URLs may aid discovery but never grant authorization; ambiguous or unauthorized cross-installation attachment fails closed.", "Add focused positive, negative, authorization, ambiguity, and concurrent attachment regressions; register contract tests through the existing Core REQUIRED_CLIENT_TESTS or package equivalent and prove the selected existing CI route executes them without skips.", "Keep implementation within BaseHarbor Core. Do not add a Demo fixture, new CI framework, credentials/secrets transfer, or broad multi-user/revocation semantics; card 0427-059 owns the Demo two-client fixture and its Docker/Podman qualification."]
kanban_followup_needed: "Replace the retired candidate with an attachment contract that binds the requested Target and covers foreign-Target and concurrent attachment in the existing checks."
---

- [ ] t-20261202-shared-app-checkout-attachment · Identity: explicitly attach a checkout to an existing application #task #release/v0-4-28 #status/planned #view/planned #area/identity #kind/task
    <!-- generated:card -->
    **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1388), [proof 2](https://github.com/mcpdev80/baseharbor/blob/develop/cmd/baha/app_repository_identity.go), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1937)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** normal  
**PRs:** none  
**Source:** [baseharbor#777](https://github.com/mcpdev80/baseharbor/issues/777)
<!-- /generated:links -->

## Goal

An authorized second checkout can explicitly attach to the same installation's application as the first checkout. Both resolve the same Core-assigned application ID and current revision through the canonical identity authority, without relying on checkout-local identity stores or guessing from an alias.

## Scope

- In scope: `cmd/baha/app_repository_identity.go`, `cmd/baha/app_repository_identity_test.go`, `cmd/baha/application_adoption.go`, `cmd/baha/application_adoption_test.go` (new if required), `internal/application/identity_resolution.go`, and `internal/application/app_binding_contract_test.go` for the callable Core application identity/attachment path and focused regressions.
- Out of scope: Demo test fixture and gate wiring (0427-059), broad collaborative editing or revocation policy, transferring private Target secrets to clients, and release qualification.

## Acceptance

- A second authorized checkout explicitly resolves the same canonical application ID and current revision after the first checkout changes the application.
- The binding is constrained to installation + application ID + Target + environment; names, paths, or repository URLs alone cannot select or authorize an attachment.
- Cross-installation, unauthorized, stale, and ambiguous requests fail closed without creating a duplicate identity or mutating deployment state.
- Concurrent explicit attachment converges on the same canonical identity without duplicate registration or mutation.
- Name each exact test, its existing CI selector and trigger, and passing exact-head results in the handoff; tests execute real assertions without skips.

## Required checks

- Implement and regress the Core attachment path in the owning source and test packages. Keep tests focused on identity resolution and authorization; no live runtime is required unless implementation changes runtime behavior.
- Bind contract tests through the existing `REQUIRED_CLIENT_TESTS`/package equivalent in the same PR. Do not add a new gate or broaden global PR matrices.
- Prove exact source SHA -> test ID -> existing check -> trigger -> run URL/outcome; required tests must execute without skips and succeed on the candidate.

## Dependencies and file ownership

- Owned files or areas: only the six named application identity/adoption files and tests; add no directory-wide reservation.
- Shared files: coordinate any shared CI catalog/selector changes with its owner; keep Demo files owned by 0427-059.

## Handoff

- Planning follow-up created 2026-12-02 after technical handoff for 0427-059. No product implementation or PR exists yet.
- Source contract is grounded in accepted Core task 0427-014 / PR #1388; current `develop` `df7b974c0a3c4dc67d7595465f27bc710509acb8` has no callable explicit cross-checkout attachment path satisfying the two-client acceptance. Demo fixture and runtime qualification remain with 0427-059.

## Development reset disposition

[#1937](https://github.com/mcpdev80/baseharbor/pull/1937) was closed unmerged at `846ceb8895d9836efe71e7c2c59622db511c538c`. Exact review found that target matching reused the stored record's Target where it should check the requested Target. The current checks did not qualify the candidate, and the focused foreign-Target and concurrent attachment cases required by this card were missing. The product card returns to Planned with no active candidate. The existing installation, application, Target and environment acceptance criteria remain the basis for the replacement.
