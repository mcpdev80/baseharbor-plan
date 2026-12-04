---
id: t-20261202-r28-ci-pr-integration-binding
card_number: "0428-422"
card_short_title: "bind native PR checks to the"
type: task
areas: [ci, testing]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: "Resolve the existing native PR routing and runner prerequisites for the owner-authorized #1877/#1879 candidates, preserving…"
kanban_title: 0428-422 · bind native PR checks to the
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1940]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
active_pr: 1940
head_sha: 19fb46ab76b8b9d1af1807fa0954f4b511c1cb28
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1901", "https://github.com/mcpdev80/baseharbor/actions/runs/47264268349", "https://github.com/mcpdev80/baseharbor/pull/1940", "https://github.com/mcpdev80/baseharbor/actions/runs/47278321334", "https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144859987738", "https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144863826524"]
kanban_scope: [.github/workflows/ci.yml, scripts/pr-candidate-gate-checks.json, scripts/test_pr_candidate_advisory.py]

---

- [ ] t-20261202-r28-ci-pr-integration-binding · CI: bind native PR checks to the candidate #task #release/v0-4-28 #status/active #view/active #area/ci #area/testing #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#1940](https://github.com/mcpdev80/baseharbor/pull/1940)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1901), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1940), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144859987738), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144863826524)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** [baseharbor#1940](https://github.com/mcpdev80/baseharbor/pull/1940)  
**Source:** 
<!-- /generated:links -->

## Goal

Resolve the existing native PR routing and runner prerequisites for the owner-authorized #1877/#1879 candidates, preserving trusted candidate binding and required runtime protection fail closed. PR #1901 was a historical qualification target and is already integrated; it is no longer an active target of this card.

## Evidence

- Historical PR #1901 merged at `e2d6abec6ee343a7acb40c553b129eba4c58620b`, from verified head `645f220d1cb13192409869c7aa0d7d58e34832a0`; its exact run [47264268349](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349) passed Required PR Selected Checks, affected Go, and all six Docker/Podman selected runtime executions. Its integration and current product outcome are separately recorded in 0428-351; it is not evidence that #1877/#1879 are qualified.
- Current shared routing candidate Core #1940 is OPEN at exact head `19fb46ab76b8b9d1af1807fa0954f4b511c1cb28` on base `5907f562962d59cdf82d5245a343f9629ab8e3a0`. Its exact run [47278321334](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334) is terminal failure: Demo Pin job `144859987738` passed, Podman Reconciliation job [144863826524](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144863826524) failed, and required PR Selected Checks job [144874358143](https://github.com/mcpdev80/baseharbor/actions/runs/47278321334/job/144874358143) failed.
- Stage 2 candidate `7539e7ba` is local only; it has no Hosted qualification. #1877/#1879 still await actual selected routing and exact-source evidence.
- At measured develop `df7b974c0a3c4dc67d7595465f27bc710509acb8`, the native plan step in `.github/workflows/ci.yml` takes `HEAD_SHA` from `github.sha` and passes it as `--integration-sha`. The current parent handoff records a successful controlled comparison with the candidate integration SHA. Verify the trusted artifact, base, PR head and integration commit together before choosing the correct binding.
- The same run separately reported missing executable declaration for `atomic/podman/lifecycle`.
- Review boundary: current #1940 changes `.github/workflows/pre-release-runtime-suite.yml` and `scripts/pr-candidate-gate-dispatch.py` in addition to the declared `kanban_scope` paths. Reconcile those paths against the existing Owner assignment before treating the candidate as fully in-scope; this note does not authorize expanding the card scope.

## Scope

Reproduce the exact existing validation inputs from the two failed checks. Check base, PR head, generated candidate and integration artifact identities before changing the workflow. Owner-held implementation scope is limited to the exact native-plan invocation and the existing candidate job/manifest path needed to execute the required rootless Podman lifecycle gate. Assign any independently required test file with the current CI owner before editing it. PR #1936 retains its independent planner test ownership. The zsh and fish setup belongs to card 0428-420.

## Acceptance

- Record the actual trusted input tuple and preserve its verified binding. A positive control accepts the verified integration identity and a wrong-identity control fails closed. Keep missing source classification separate from the identity check.
- The candidate router selects the named executables for the required Docker data-capabilities and Podman lifecycle checks. An exact-candidate build, a runner check and a verified Demo pin must be available on those paths. Record selection and terminal execution, and reject missing or skipped checks.
- Normal affected checks cover these changes. Before any hosted execution, document the selected jobs and the exact candidate SHA. Avoid unrelated matrices and manual broad qualification.
- Independent review confirms exact binding, preserved required checks, and scoped changes. Close this successor only with published implementation evidence and actual selected execution. Card 0428-351 then needs fresh exact-head qualification of its own candidate.

## Handoff

The Owner-approved routing scope remains #1877 and #1879. Keep this card Active against the existing #1940 candidate while its stage-1 route is red and stage 2 remains local. Correct only the existing candidate job route and its prerequisites, then demonstrate that the actual named product candidates select and pass the existing required jobs on exact heads. No acceptance or expansion to other candidates is implied.
