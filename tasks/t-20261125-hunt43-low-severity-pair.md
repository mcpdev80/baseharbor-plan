---
id: t-20261125-hunt43-low-severity-pair
card_number: "0428-318"
card_short_title: "diagnose PR 1862"
type: review
areas: [security, ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: "Determine whether PR #1862 still implements the two low-severity H-V43 safeguards on its current head and what exact work…"
kanban_title: "0428-318 · diagnose PR 1862"
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1862]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
active_pr: 1862
head_sha: 1c7671d95fda80ffc5cbacafcc01eec8fefc75bd
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1862", "https://github.com/mcpdev80/baseharbor/actions/runs/45933999005", "https://github.com/mcpdev80/baseharbor/actions/runs/47263859572", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997", "https://github.com/mcpdev80/baseharbor/actions/runs/47279339384", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144859672526", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253327", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253359", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509558", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509534", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584"]
---

- [ ] t-20261125-hunt43-low-severity-pair · Diagnose current PR #1862 candidate and its required checks #task #release/v0-4-28 #status/active #view/active #area/ci #area/security #kind/review
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor#1862](https://github.com/mcpdev80/baseharbor/pull/1862)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1862), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/45933999005), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47263859572), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47279339384), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144859672526), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253327), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253359), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509558), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509534), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** normal  
**PRs:** [baseharbor#1862](https://github.com/mcpdev80/baseharbor/pull/1862)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine whether PR #1862 still implements the two low-severity H-V43 safeguards on its current head and what exact work remains before it can be qualified.

## Scope

- Execution: read-only.
- Refresh PR #1862 head, base and develop SHAs, changed paths, current CI runs, required checks and review threads.
- Trace both safeguards from the current diff to their caller paths and tests; verify the historical newline-guard claim against current source.
- State whether the current candidate is complete, needs a narrow correction, or should be dropped, with the evidence and exact owner/write-set for any follow-up.
- Out of scope: edits to source, tests, CI, branches, PR metadata or Plan; tests/builds; CI dispatch/reruns; PR comments/reviews; cleanup.

## Acceptance

- Record timestamped PR state, exact head/base/develop SHAs, changed files, latest relevant Hosted run IDs and terminal outcomes.
- Map each of the two safeguards to source, test and actual CI evidence; mark missing/skipped evidence UNKNOWN.
- Verify whether the historical newline-guard claim is present in the current diff and code path.
- Return one bounded next action and save a redacted report under coordinator/evidence/handoff-2026-12-02/.

## Required checks

Read-only inspection only. No tests, builds, CI dispatch/reruns, comments, reviews or mutations.

## Dependencies and file ownership

- Dependencies: none.
- Owned files or areas: none; report artifact only.
- Shared files: none.

## Handoff

Send the report path, exact evidence and bounded recommendation to Luna through V2.

## Luna PO-Disposition — Handoff 2480

The read-only diagnosis is accepted as diagnosis only. At PR head `5c20c2e322c5a2bf465b101d843be2f358e7da5a`, both H-V43 low-severity safeguards and their tests are present, but Hosted run 45933999005 failed `PR · Trusted Plan` on the missing source mappings for `internal/runtimeexecutor/compose.go` and `compose_test.go`; downstream selected checks and runtime gates were skipped. Do not treat PR #1862 as qualified or accept its product change.

Do not create a separate develop catalog-only PR or publish candidate source rows as trusted-base coverage. Keep the two source IDs and the Docker/Podman data-capabilities surfaces for same-PR forward registration through 0428-388 once its explicit planner dependencies are accepted. PR #1862 is stale against current develop; refresh it and requalify only after 0428-388 establishes that path. No rerun or close/reopen was authorized by this diagnosis.


## Current active candidate — 2026-12-04

The earlier read-only diagnoses were accepted as diagnoses only; neither accepts the product change. The previously documented Trusted Plan failure was on an older head; the necessary source route was later established through accepted 0428-388 and is present in Develop. Historical candidate evidence remains distinct from this qualification: head `57e0e30b9fa0b364fb09009643ef62d6ae05931f` passed [run 47274060997](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997), including PR Selected Checks job `144859672526` and both Docker/Podman Atomic and Native data-capabilities routes; old head `bd98508f0393a41a6630f9445218d82b43d913f0` passed [run 47279339384](https://github.com/mcpdev80/baseharbor/actions/runs/47279339384). These are prior-head results only. The earlier red fixture result is also retained: [run 47263859572](https://github.com/mcpdev80/baseharbor/actions/runs/47263859572) on head `161069f48a6e353ac1249e3adbeb997d667e7a4a` failed `TestEnsureFilesProjectsExecutorPrivateKeyForNonRootRuntime` because its synthetic S3 admin credentials were invalid; the later 47279339384 success includes the affected Go package after the fixture correction. This fixture failure was not a product-behavior red-first proof.

## Current qualification — 2026-12-04

Core PR #1862 is OPEN at exact head `1c7671d95fda80ffc5cbacafcc01eec8fefc75bd`, based on current Develop `b560e2b12d39dbc75a352495cbebc6e0e5911383`. The effective PR diff remains exactly `internal/runtimeexecutor/compose.go` and `internal/runtimeexecutor/compose_test.go`. Official `pull_request` run [47372161584](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584) started at 2026-12-04 16:06:06 UTC for this exact head and is currently `in_progress`; no result is claimed yet. This is the active candidate qualification, not acceptance or merge.
