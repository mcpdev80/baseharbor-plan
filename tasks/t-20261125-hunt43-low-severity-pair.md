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
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine whether PR #1862 still implements the two low-severity H-V43 safeguards on its current head and what exact work…"
kanban_title: "0428-318 · diagnose PR 1862"
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1862]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: [mcpdev80/baseharbor#1862@1c7671d95fda80ffc5cbacafcc01eec8fefc75bd]
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1862", "https://github.com/mcpdev80/baseharbor/actions/runs/45933999005", "https://github.com/mcpdev80/baseharbor/actions/runs/47263859572", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997", "https://github.com/mcpdev80/baseharbor/actions/runs/47279339384", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144859672526", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253327", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253359", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509558", "https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509534", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584", "https://github.com/mcpdev80/baseharbor/commit/7c0774ab63d329f7080c1bfc51924e3ff3564b4d", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145190857711", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145177928700", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178173139", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178173052", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178945101", "https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178945111"]
---

- [x] t-20261125-hunt43-low-severity-pair · Diagnose current PR #1862 candidate and its required checks #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/security #kind/review
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1862](https://github.com/mcpdev80/baseharbor/pull/1862)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1862), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/45933999005), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47263859572), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47279339384), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144859672526), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253327), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144848253359), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509558), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997/job/144846509534), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584), [proof 12](https://github.com/mcpdev80/baseharbor/commit/7c0774ab63d329f7080c1bfc51924e3ff3564b4d), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145190857711), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145177928700), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178173139), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178173052), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178945101), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178945111)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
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


## Historical candidate and fixture evidence — 2026-12-04

The earlier read-only diagnoses were accepted as diagnoses only; neither accepts the product change. The previously documented Trusted Plan failure was on an older head; the necessary source route was later established through accepted 0428-388 and is present in Develop. Historical candidate evidence remains distinct from this qualification: head `57e0e30b9fa0b364fb09009643ef62d6ae05931f` passed [run 47274060997](https://github.com/mcpdev80/baseharbor/actions/runs/47274060997), including PR Selected Checks job `144859672526` and both Docker/Podman Atomic and Native data-capabilities routes; old head `bd98508f0393a41a6630f9445218d82b43d913f0` passed [run 47279339384](https://github.com/mcpdev80/baseharbor/actions/runs/47279339384). These are prior-head results only. The earlier red fixture result is also retained: [run 47263859572](https://github.com/mcpdev80/baseharbor/actions/runs/47263859572) on head `161069f48a6e353ac1249e3adbeb997d667e7a4a` failed `TestEnsureFilesProjectsExecutorPrivateKeyForNonRootRuntime` because its synthetic S3 admin credentials were invalid; the later 47279339384 success includes the affected Go package after the fixture correction. This fixture failure was not a product-behavior red-first proof.

## Stage-A review — 2026-12-04

This Stage-A entry records the actual result of separately authorized product work and its hosted evidence. It does not change this card's read-only diagnosis scope or retroactively grant implementation authority. The card remains unchecked and in Review; it is not accepted. The previous wait on 0428-388 is historical: that separate planner correction was accepted independently.

Core PR #1862 merged normally at `7c0774ab63d329f7080c1bfc51924e3ff3564b4d`; its ordered parents are Develop `b560e2b12d39dbc75a352495cbebc6e0e5911383` and the qualified PR head `1c7671d95fda80ffc5cbacafcc01eec8fefc75bd`. Live Develop is exactly the merge commit. The tested and merged tree is the same (`daaab64ee4b35d04c962edcb31dbfafb721e301c`). The PR diff is exactly `internal/runtimeexecutor/compose.go` and `internal/runtimeexecutor/compose_test.go`.

The two H-V43 safeguards match the product diff and focused tests:

- Runtime-image validation runs in `EnsureFilesAt` before creating runtime-executor files. `TestEnsureFilesRejectsInjectableRuntimeImage` exercises newline-based Compose/YAML injection, `TestEnsureFilesAcceptsCanonicalRuntimeImage` proves a canonical tagged image remains allowed, and `TestRuntimeImageFromEnvironment` covers the default, registry/port/tag/digest forms, CR/LF/NUL rejection, malformed components/ports, and IPv6 validation.
- S3 admin credentials are parsed and validated before the runtime-executor directory or projection is created. `TestEnsureFilesRejectsEmptyProject3AdminCredentials` covers empty input; `TestEnsureFilesRejectsMalformedS3AdminCredentialsBeforeProjection` verifies malformed input fails without creating the projected credentials file. The positive non-root key-projection test uses a valid synthetic credential pair.

The exact-head pull-request run [47372161584](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584) completed successfully on `1c7671d…`. Required [PR Selected Checks job 145190857711](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145190857711) passed. [Affected Go packages job 145177928700](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145177928700) passed for `cmd/baha`, `internal/controlplaneruntime`, and `internal/runtimeexecutor`. Native Docker job [145178173139](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178173139) and Native Podman job [145178173052](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178173052) each completed the selected native gate successfully. Atomic Docker job [145178945101](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178945101) and Atomic Podman job [145178945111](https://github.com/mcpdev80/baseharbor/actions/runs/47372161584/job/145178945111) each executed `Run runtime gate` successfully.

The earlier fixture failure remains historical and is not presented as a behavioral red-first proof. No separate red-first acceptance criterion is added. At Stage A, independent review and any further decision remained outstanding.

## Stage-B disposition — 2026-12-04

Accepted as completion of this card's read-only diagnosis and verification. The original task scope and acceptance criteria remain unchanged; this disposition records the separately authorized product result and its exact successful hosted evidence, without retroactively granting implementation authority or accepting product work under this diagnosis card. PR #1862 is merged at `7c0774ab63d329f7080c1bfc51924e3ff3564b4d`, and the verified product changes and checks are recorded above. The prior fixture failure remains historical and is not behavioral red-first evidence; no separate red-first criterion is added. The independently accepted 0428-388 planner correction remains a separate work item. No additional product, CI, or planner scope is authorized here.
