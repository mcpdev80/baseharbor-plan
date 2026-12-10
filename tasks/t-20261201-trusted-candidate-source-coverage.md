---
id: t-20261201-trusted-candidate-source-coverage
card_number: 0428-388
card_short_title: same-PR source coverage
type: maintenance
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Fix the trusted PR planner so a PR can register a precise gate mapping for a new or changed source in the same PR, without…"
kanban_title: 0428-388 · same-PR source coverage
priority: high
depends_on: [t-20261125-hunt37-cross-perm-dup, t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1953, mcpdev80/baseharbor#1955]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1953@908422024ddcfb86e491986be0a5b45181679d61", "mcpdev80/baseharbor#1955@bd7d6b0a2883d40fa97121c4f25bbbe67044e828"]
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/pr1877-trusted-plan-diagnosis.md", "https://github.com/mcpdev80/baseharbor/pull/1953", "https://github.com/mcpdev80/baseharbor/actions/runs/47277798030", "https://github.com/mcpdev80/baseharbor/actions/runs/47284310792", "https://github.com/mcpdev80/baseharbor/actions/runs/47296553842", "https://github.com/mcpdev80/baseharbor/actions/runs/47299965950", "https://github.com/mcpdev80/baseharbor/pull/1955", "https://github.com/mcpdev80/baseharbor/actions/runs/47308634418", "https://github.com/mcpdev80/baseharbor/actions/runs/47313664609", "https://github.com/mcpdev80/baseharbor/actions/runs/47315154904"]
---

- [x] t-20261201-trusted-candidate-source-coverage · CI: admit same-PR source coverage without dropping trusted gates #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/maintenance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1953](https://github.com/mcpdev80/baseharbor/pull/1953), [baseharbor#1955](https://github.com/mcpdev80/baseharbor/pull/1955)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/pr1877-trusted-plan-diagnosis.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1953), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47277798030), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47284310792), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47296553842), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47299965950), [proof 7](https://github.com/mcpdev80/baseharbor/pull/1955), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47308634418), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47313664609), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47315154904)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt37-cross-perm-dup](t-20261125-hunt37-cross-perm-dup.md), [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Required by:** [t-20261125-hunt39-volume-recovery-manifest](t-20261125-hunt39-volume-recovery-manifest.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1953](https://github.com/mcpdev80/baseharbor/pull/1953), [baseharbor#1955](https://github.com/mcpdev80/baseharbor/pull/1955)  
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
- Keep the implementation and focused regression tests in the same PR. Use existing Hosted planner checks and `PR Selected Checks`; do not add a new gate or broaden unrelated runtime jobs.
- On the exact candidate head containing both the new source file and its catalog row, prove forward-registration resolves only additively, trusted-base selected routes remain unchanged, and a true ghost row fails closed.
- Provide exact test IDs, changed-path selection, candidate SHA, and terminal Hosted run evidence. Product acceptance and integration of #1860 remain governed by 0428-312.
- Because #1904 and #1901 both edit `scripts/pr-gate-plan.py`, do not implement on a divergent competing candidate. Begin only after the linked planner owners' dependencies are accepted or Coordinator confirms a common-head integration reservation; validate the combined #1860 file-plus-row path on that common head.

## Required checks

- Hosted CI only for tests. The relevant focused planner/coverage tests and `PR Selected Checks` must pass on the same exact PR head; no local test runs and no blanket Docker/Podman matrix.

## Dependencies and file ownership

- Owned files or areas: `scripts/pr-gate-plan.py`, `scripts/test_pr_gate_plan.py`, and `scripts/test_pr_gate_coverage.py` only.
- Shared files: these planner files overlap open #1904/#1901 work and require a common-head integration plan. Do not edit the 0428-367 candidate advisory write-set or create a separate baseline-catalog PR.

## Handoff

- Current state, branch, PR, exact head, selected checks, Hosted run IDs, and review status. Newest first.

Handoff 2400 identified the same missing-base source failure for #1877 (`cmd/baha/app_workload.go`). At that point 0428-308 and 0428-351 still awaited acceptance, so #1876/#1877 qualification was held pending the common planner/catalog candidate.

## Historical dependency record

The original order put the 0428-308 planner correction and 0428-351 version-gate disposition ahead of the common source-registration fix. 0428-391 recorded the uncataloged-source failure on #1877. Both prerequisites have since been accepted.

## Live status — 2026-12-04

Fixture-only [#1955](https://github.com/mcpdev80/baseharbor/pull/1955) merged at `5fbb67f2c518c2b708aacc32416c1c57dd8bf2f1`. Its [Hosted planner tests](https://github.com/mcpdev80/baseharbor/actions/runs/47308634418/job/144961068138), [actual Docker Data Capabilities gate](https://github.com/mcpdev80/baseharbor/actions/runs/47308634418/job/144961722839), and [required PR aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/47308634418/job/144971282911) passed on exact head `bd7d6b0a2883d40fa97121c4f25bbbe67044e828` against Develop `0fc22adcc57444bee8c24cdf67cfcac5f0400ab2`. The fixture uses the requested base when available and otherwise starts from the checked-out CI tree. It normalizes the verified source and catalog pair only in a disposable repository. [#1860](https://github.com/mcpdev80/baseharbor/pull/1860) still needs product qualification against the merged correction.


## Integrated planner and current product proof — 2026-12-04

Core PR [#1953](https://github.com/mcpdev80/baseharbor/pull/1953) merged into `develop` as `67b33edca4d39848231b30fe68dcf632d52f5367` after exact head `908422024ddcfb86e491986be0a5b45181679d61` passed the [Hosted planner checks](https://github.com/mcpdev80/baseharbor/actions/runs/47296553842/job/144917859631), [Docker Data Capabilities](https://github.com/mcpdev80/baseharbor/actions/runs/47296553842/job/144918579377) and [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47296553842/job/144927197464). The merged tree matches the tested integration tree and changes only the planner and its tests.

[Core #1860](https://github.com/mcpdev80/baseharbor/pull/1860) carries its same-PR recovery manifest test and source row at `ac7f468407f2bdd5666cd1e6587675e61c77b6af`. [Run 47299965950](https://github.com/mcpdev80/baseharbor/actions/runs/47299965950) passed Trusted Plan and Candidate-added checks and both actual [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/47299965950/job/144930322658) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/47299965950/job/144930322663) Data Capabilities gates. [Planner validation](https://github.com/mcpdev80/baseharbor/actions/runs/47299965950/job/144928871792) failed during fixture setup because the integration checkout already contained the recovery test and its catalog row. Requalify the product on the corrected planner fixture before closing this card. Existing substantive prerequisites 0428-308 and 0428-351 are accepted.

## Corrected fixture proof — 2026-12-04

[Run 47315154904](https://github.com/mcpdev80/baseharbor/actions/runs/47315154904) passed the [hosted planner tests](https://github.com/mcpdev80/baseharbor/actions/runs/47315154904/job/144987886285), both Data Capabilities runtime jobs and the required aggregate on #1860 head `c29f633c830e48a322228466e7bb0eb2576d7cfa`. The tested integration `4db547d17cb14662e337e1f14314cd125a760db3` joins that head with the #1955 fixture merge `5fbb67f2c518c2b708aacc32416c1c57dd8bf2f1`. The existing planner suite runs `test_1860_forward_registered_workload_recovery_test_keeps_trusted_routes`, which preserves the selected trusted routes and rejects both a catalog row without its new file and a row for an unchanged path.

The [published review validation](https://github.com/mcpdev80/baseharbor-plan/actions/runs/47327997114) passed. Independent review confirmed the integrated planner scope and the corrected fixture proof. The live merge witnesses record #1953 and #1955 at the reviewed heads. This accepts the planner work under 0428-388. #1860 remains open for its product qualification on current Develop under 0428-312.
