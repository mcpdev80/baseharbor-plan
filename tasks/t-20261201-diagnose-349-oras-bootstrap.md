---
id: t-20261201-diagnose-349-oras-bootstrap
card_number: "0428-371"
card_short_title: "diagnose Podman ORAS step"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: w490-0428-371-orasboot
kanban_status: review
kanban_lane: review
kanban_summary: "Determine why the exact-head Podman data-capabilities job fails in Install verified ORAS for Core bootstrap, whether the cause…"
kanban_title: 0428-371 · diagnose Podman ORAS step
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1893]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence:
  - https://github.com/mcpdev80/baseharbor/actions/runs/46557545604
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-349-run-46557545604.md
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md
---

- [ ] t-20261201-diagnose-349-oras-bootstrap · CI: diagnose Podman ORAS bootstrap install failure #task #release/v0-4-28 #status/review #view/review #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** w490-0428-371-orasboot · **Priority:** high  
    **PR:** [baseharbor#1893](https://github.com/mcpdev80/baseharbor/pull/1893)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46557545604), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-349-run-46557545604.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w490-0428-371-orasboot  
**Priority:** high  
**PRs:** [baseharbor#1893](https://github.com/mcpdev80/baseharbor/pull/1893)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine why the exact-head Podman `data-capabilities` job fails in `Install verified ORAS for Core bootstrap`, whether the cause is an invalid pin, HTTP response, runner/network condition, or another setup issue, and identify the correct owner for the fix.

## Scope

- Execution: read-only.
- Refresh PR #1893, its exact head, `develop`, run 46557545604, job 142337015347, and current workflow/script sources before analysis.
- Inspect the failed step, its annotations, logs, ORAS source/pin, and any directly comparable existing successful/failed run. Separate this failure from the same run's missing-zsh test and from product-code results.
- Owned files or areas: none; inspect GitHub metadata/logs and existing workflow/install declarations only.
- Do not edit `.github/**`, scripts, product code, tests, runner configuration, or the PR; do not trigger/rerun CI or make PR actions. Do not read or expose secrets.

## Acceptance

- Record exact PR head/base, run event/attempt, job ID, failed step, terminal state and available error/HTTP details.
- Establish the root cause from inspectable evidence; if logs do not establish it, mark UNKNOWN and give one narrow next probe and its owner.
- Classify whether the remediation belongs to repository source or Owner/runner/environment scope. Do not prescribe an implementation beyond the read-only evidence.
- Save the report at `evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md` in baseharbor-plan.

## Required checks

None. This is a read-only diagnosis; run no tests and trigger no CI.

## Dependencies and file ownership

- Dependencies: none; diagnosis is independent of 0428-367 and 0428-349 implementation.
- Owned files or areas: none.
- Evidence target: `evidence/2026-12-01/0428-371-oras-bootstrap-diagnosis.md`.

## Handoff

Refresh all sources, provide the narrowest source-backed cause, and release the lane after evidence is saved and delivered. No code change or CI rerun.


Diagnosis evidence persisted and ready for independent review. Exact PR head remains `6164f3e6ac0aed904d66113fdafeae50f15828f6`; the failure was `curl: (22)` / HTTP 618 on the GitHub release asset, while the v1.3.6 pin and asset are valid. No CI rerun or PR action was authorized. The old-head rerun is declined; 0428-349 remains waiting for its trusted-base and zsh/fish prerequisites before a refreshed exact-head qualification. A bounded retry is a separate optional mitigation and is not included in this read-only task; Luna does not open a new hardening card now because the current evidence identifies an external transient rather than a source defect. Revisit only if the failure recurs after prerequisite fixes and refreshed exact-head qualification.
