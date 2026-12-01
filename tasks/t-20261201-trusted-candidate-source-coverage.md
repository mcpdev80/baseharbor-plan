---
id: t-20261201-trusted-candidate-source-coverage
card_number: "0428-388"
card_short_title: "same-PR source coverage"
type: maintenance
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: "Fix the trusted PR planner so a PR can register a precise gate mapping for a new or changed source in the same PR, without…"
kanban_title: 0428-388 · same-PR source coverage
priority: high
depends_on: [t-20261125-hunt37-cross-perm-dup, t-20261125-hunt47-version-gate-error-surface, t-20261201-pr1904-trusted-plan-overlap-diagnosis]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261201-trusted-candidate-source-coverage · CI: admit same-PR source coverage without dropping trusted gates #task #release/v0-4-28 #status/planned #view/waiting #board/planned #area/ci #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Waiting for prerequisites**  
    **Needs:** [t-20261125-hunt37-cross-perm-dup](t-20261125-hunt37-cross-perm-dup.md), [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md), [t-20261201-pr1904-trusted-plan-overlap-diagnosis](t-20261201-pr1904-trusted-plan-overlap-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt37-cross-perm-dup](t-20261125-hunt37-cross-perm-dup.md), [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md), [t-20261201-pr1904-trusted-plan-overlap-diagnosis](t-20261201-pr1904-trusted-plan-overlap-diagnosis.md)  
**Required by:** [t-20261125-hunt39-volume-recovery-manifest](t-20261125-hunt39-volume-recovery-manifest.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Fix the trusted PR planner so a PR can register a precise gate mapping for a new or changed source in the same PR, without requiring a separate baseline-catalog PR. Preserve every gate selected by the trusted base and fail closed for missing, invalid, or unrelated candidate mappings.

## Scope

- In scope: implement and test the additive candidate source coverage path used by `PR · Trusted Plan`, including its invocation/configuration if needed; prove behavior against the #1860 recovery-manifest source mapping.
- Out of scope: edits to `scripts/pr-candidate-advisory.py`, `scripts/pr-candidate-gate-dispatch.py`, `scripts/test_pr_candidate_advisory.py` (0428-367 ownership); reducing, replacing, or bypassing existing trusted gates; a separate develop-catalog PR; unrelated source mappings or product behavior.
- Execution: implementation plus focused regression coverage.

## Acceptance

- A same-PR catalog addition for a changed source is validated and contributes its mapped checks to the candidate's required plan, so #1860's `internal/applicationbackup/recovery_manifest_workload_test.go` can be qualified without a separate catalog-only PR.
- The full gate set selected from the verified trusted base remains required and unchanged; candidate input can only add checks for files changed in that same candidate and cannot remove, relabel, or replace trusted routes.
- Missing, malformed, duplicate, unmatched, or unchanged-path candidate mappings fail closed; candidate catalog edits cannot change which trusted-base mappings or native gates apply.
- Add focused regression cases for positive same-PR source registration, trusted-gate preservation, and invalid or unrelated additions. Preserve existing fail-closed and security tests.
- Keep product code, tests, and any necessary CI invocation/configuration in this same PR. Use existing Hosted Python/planner and `PR Selected Checks` paths; do not add a new gate or broaden unrelated runtime jobs.
- Provide exact test IDs, changed-path selection, exact candidate SHA, and terminal Hosted run evidence. No acceptance or merge is part of this card.

## Required checks

- Hosted CI only for tests. The relevant focused planner/coverage tests and `PR Selected Checks` must pass on the same exact PR head; no local test runs and no blanket Docker/Podman matrix.

## Dependencies and file ownership

- Owned files or areas: `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, `scripts/test_pr_gate_coverage.py`, and only if needed for candidate input wiring, `.github/workflows/ci.yml`.
- Shared files: none. Do not edit the 0428-367 write-set or the product catalog as a separate baseline PR.

## Handoff

- Current state, branch, PR, exact head, selected checks, Hosted run IDs, and review status. Newest first.
