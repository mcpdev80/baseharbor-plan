---
id: t-20261125-hunt37-cross-perm-dup
card_number: "0428-308"
card_short_title: "reject cross-permission"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w425-0428-308-zshscope
kanban_status: active
kanban_lane: active
kanban_summary: "Reject a workload manifest that assigns the same service to more than one runtime permission, so a service has one unambiguous…"
kanban_title: 0428-308 · reject cross-permission
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261125-hunt37-cross-perm-dup · 0428 hunt H-V37: reject cross-permission service duplication #task #release/v0-4-28 #status/active #view/active #kind/task
    <!-- generated:card -->
    **Owner:** w425-0428-308-zshscope  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w425-0428-308-zshscope  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Reject a workload manifest that assigns the same service to more than one runtime permission, so a service has one unambiguous authorized capability. Preserve valid manifests with unique services and the existing per-permission validation behavior.

## Scope

- In scope: `internal/application/manifest_validation.go` cross-permission uniqueness validation and focused regressions in `internal/application/runtime_identity_workload_test.go`.
- Out of scope: runtime-token issuance, broker behavior, consent or authorization semantics, CLI/API surfaces, `.github/**`, and unrelated permission validation refactors.
- Write set is limited to those two files unless an existing package test inventory or trusted gate mapping requires a narrowly documented same-PR update outside `.github/**`.

## Acceptance

- `validateRuntimePermissions` rejects a service name that appears in two different runtime permissions, even when each permission uses a different capability; the error identifies the duplicate service without exposing secrets.
- Duplicate names within one permission remain rejected, and distinct services in distinct permissions remain valid.
- Extend `TestRuntimeIdentityWorkloadOverrideUsesServiceScopedTokenForExplicitPermission` with a manifest containing the same service under two permissions and assert parse-time rejection; retain or add a positive case proving distinct service grants remain valid.
- No runtime identity, token, consent, or operator authorization behavior changes beyond rejecting the ambiguous duplicate manifest.

## Required checks

- Bind coverage to the existing `internal/application` Go unit-test package and identify the exact test IDs exercised by Hosted CI; no local test execution.
- Confirm the exact changed paths select the existing trusted package gate and `PR Selected Checks`, and record source SHA, run ID, gate result, and evidence link.
- If the trusted mapping does not classify either source file, add the minimal needed non-workflow mapping in the same product PR; do not alter `.github/**` or remove any applicable check.

## Dependencies and file ownership

- Dependencies: none. This Write set is disjoint from 0428-322/323 CLI work and 0428-307 runtime identity fallback.
- Owned files: `internal/application/manifest_validation.go`, `internal/application/runtime_identity_workload_test.go`.

## Handoff

- Source finding: `evidence/r28-welle6-2026-11-26/bughunt-hv37-compose-identity/w168-0428-224-hunt-v37.md`, H-V37-A. It identifies `validateRuntimePermissions` at `internal/application/manifest_validation.go:189-240`, the missing cross-permission uniqueness guard, and the regression anchor `TestRuntimeIdentityWorkloadOverrideUsesServiceScopedTokenForExplicitPermission`.
- Dispatch only after this card is published and the worker claim is verified; use a fresh isolated worktree and normal push transport.

## Task

Cast from hunt H-V37: H-V37-A (LOW) - duplicate service entries across permissions are not rejected; add validation + test.

## Claim transfer — 2026-11-30

Flash verified CLAIM_READY for w425-0428-308-zshscope (session 61a2363c), live and working; mission matches 0428-308 and base is current origin/develop `5d7386ffed`. GO follows this published claim. Scope is the focused zsh-wrapper diagnosis for the existing hosted-check blocker; no `.github/**` changes.
