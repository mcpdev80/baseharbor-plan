---
id: t-20261201-pr1927-evidence-gap-diagnosis
card_number: "0428-386"
card_short_title: "diagnose PR 1927 red-first and"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: w544-0428-386-evidencegap
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine the smallest valid way to close the two evidence gaps on existing PR #1927 without treating skipped or cancelled jobs…"
kanban_title: 0428-386 · diagnose PR 1927 red-first and
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1927]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-386-pr1927-evidence-gap-diagnosis.md"]
---

- [x] t-20261201-pr1927-evidence-gap-diagnosis · CI: diagnose PR 1927 red-first and Podman evidence gaps #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** w544-0428-386-evidencegap · **Priority:** critical  
    **PR:** [baseharbor#1927](https://github.com/mcpdev80/baseharbor/pull/1927)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-386-pr1927-evidence-gap-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w544-0428-386-evidencegap  
**Priority:** critical  
**PRs:** [baseharbor#1927](https://github.com/mcpdev80/baseharbor/pull/1927)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine the smallest valid way to close the two evidence gaps on existing PR #1927 without treating skipped or cancelled jobs as proof. Give Luna a source-backed disposition so the existing 0428-287 card can move forward safely.

## Scope

- In scope: verify PR #1927 current head and base; run 46689498605 at `70324d8ea3d151a08d9f69fd6c1d08fb600202e4`; cancelled test-only run 46687180470 at `6893927fc4165f10ecc1914c274d91f705288f10`; relevant check logs, selectors, existing Hosted rootless-Podman evidence, and the 0428-287 acceptance contract.
- Out of scope: source edits, workflow/catalog edits, PR updates, CI dispatch/reruns, local tests/builds, runtime operations, acceptance or merge.
- Execution: read-only

## Acceptance

- Establish whether run 46687180470 produced any completed usable RED evidence before cancellation; report exact job, test ID, SHA, and terminal status. Do not describe cancellation as a RED result.
- Search existing Hosted runs for rootless-Podman qualification of the exact PR #1927 candidate and relevant behavior. Record exact SHA, test/gate, runtime, run ID, outcome, and links; skipped jobs count as no evidence.
- Explain why the exact-head run skipped `Targeted HA · podman` and both `candidate_remote_consent_*` gates from trusted selection evidence. The 0428-287 contract requires rootless-Podman evidence, so recommend the smallest same-PR mapping change to select an existing applicable gate if the trusted plan treated it as unaffected; do not propose a new gate or broaden unrelated checks.
- If a compliant path requires a candidate change or new CI run, specify the exact files/action and leave execution to a separately dispatched implementation/qualification round.
- Save a redacted report in the worker handoff area and deliver it to Luna through V2. Luna publishes the reviewed report at `evidence/2026-12-01/0428-386-pr1927-evidence-gap-diagnosis.md` in baseharbor-plan.

## Required checks

- No tests, builds, CI, or runtime operations are authorized; use GitHub metadata/logs and existing evidence only.
- Record exact SHAs, run IDs, gate names, terminal outcomes, and links in the report.

## Dependencies and file ownership

- Dependencies: none; this read-only report informs 0428-287.
- Owned files or areas: none; inspect GitHub metadata/logs and existing task/evidence records only.

## Handoff

- Send Luna a concise V2 handoff with the report path, exact evidence, and recommended next action. No PR or CI action.

Read-only diagnosis verified and published. Rootless Podman absent at exact candidate; cancelled RED is not usable. Narrow same-PR catalog correction authorized on 0428-287; coordinate scripts/pr-gate-coverage.json with #1928 before dispatch.
