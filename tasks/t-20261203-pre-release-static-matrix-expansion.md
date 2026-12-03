---
id: t-20261203-pre-release-static-matrix-expansion
card_number: "0428-425"
card_short_title: "static matrix expansion"
type: bug
areas: [ci, testing]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: review
kanban_lane: review
kanban_summary: ""
kanban_title: 0428-425 · static matrix expansion
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1938"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/47066319793", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md"]
kanban_owner_hold: true
kanban_scope: [.github/workflows/pre-release.yml]
kanban_acceptance:
  - "Reproduce and correct the workflow matrix expansion defect observed on develop 567b072639f163c286646979d092f4fa5bd27777: the source plan reports static_count=1 and selects atomic/static/ci-fast-check, but the Static matrix job is skipped with zero execution steps."
  - "Preserve fail-closed behavior for empty, malformed, or invalid gate selections; do not broaden the selection or change unrelated release/runtime jobs."
  - "After the Owner releases the workflow write hold, run the existing exact-head hosted qualification route and show the selected static gate expands, executes scripts/ci-fast-check.sh, and reports its actual terminal result. Do not start CI before documenting the exact candidate and selected jobs."
  - "Record the exact PR head, run URL, job identity and result. Keep the implementation unmerged and unaccepted pending normal independent review and required CI evidence."
merge_heads: ["mcpdev80/baseharbor#1938@0f389154163665f8f97bd19d009c5fbbbd0a592c"]
---

- [ ] t-20261203-pre-release-static-matrix-expansion · 0428-425 · Repair selected static gate matrix expansion in Pre-Release #task #release/v0-4-28 #status/review #view/review #area/ci #area/testing #kind/bug
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#1938](https://github.com/mcpdev80/baseharbor/pull/1938)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/47066319793), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** [baseharbor#1938](https://github.com/mcpdev80/baseharbor/pull/1938)  
**Source:** 
<!-- /generated:links -->

## Finding

At exact develop head `567b072639f163c286646979d092f4fa5bd27777`, Hosted Pre-Release run [47066319793](https://github.com/mcpdev80/baseharbor/actions/runs/47066319793) reported `static_count=1` and selected `atomic/static/ci-fast-check`, but the `Static · ${{ matrix.gate }}` job was skipped with zero execution steps. The direct exact-head `scripts/ci-fast-check.sh` execution passed, including the uncatalogued-gate regression, so the remaining failure is in workflow matrix expansion rather than gate selection or test discovery.

## Scope and hold

The measured failing job is in `.github/workflows/pre-release.yml`. This workflow file is Owner-controlled. This task records the concrete repair slice, but its write hold remains active until the Owner explicitly releases this exact file scope. Do not edit `.github/workflows/ci.yml`, add a new gate, broaden the gate selection, or launch CI before the hold is released and the exact candidate/check set is recorded.

## Relationship

This task is the technical successor for [0428-205](t-20261120-gate-catalog-ci-fast-check.md). 0428-205 remains blocked until this repair is accepted and its normal exact-head qualification is complete.

## Current exact integration

Core [#1938](https://github.com/mcpdev80/baseharbor/pull/1938) merged into develop from `0f389154163665f8f97bd19d009c5fbbbd0a592c` as `b9ee0f80ad22dc16e9055a6798fb84cf3df795a0`. The targeted Pre-Release run selected and executed the Static ci-fast-check gate after the optional snapshot was skipped. The exact pull-request run separately passed PR Selected Checks. [Hosted run 47187082527](https://github.com/mcpdev80/baseharbor/actions/runs/47187082527) [Hosted run 47186906840](https://github.com/mcpdev80/baseharbor/actions/runs/47186906840).
