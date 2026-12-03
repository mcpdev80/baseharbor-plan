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
kanban_status: planned
kanban_lane: planned
kanban_summary: "Resolve two failed required workflow routes that prevent version-gate PR #1901 and the follow-up work behind card 0428-351 from…"
kanban_title: 0428-422 · bind native PR checks to the
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1901", "https://github.com/mcpdev80/baseharbor/actions/runs/46829744505"]
kanban_scope: [.github/workflows/ci.yml, scripts/pr-candidate-gate-checks.json, scripts/test_pr_candidate_advisory.py]
kanban_followup_needed: "Qualify the approved candidate runtime routing with its existing exact-head and runner prerequisites."
---

- [ ] t-20261202-r28-ci-pr-integration-binding · CI: bind native PR checks to the candidate #task #release/v0-4-28 #status/planned #view/planned #area/ci #area/testing #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1901), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46829744505)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Resolve two failed required workflow routes that prevent version-gate PR #1901 and the follow-up work behind card 0428-351 from reaching exact-head review. Keep trusted candidate binding and required runtime protection fail closed.

## Evidence

- [Current parent PR #1901](https://github.com/mcpdev80/baseharbor/pull/1901) at head `2d11bf180a6a449e2b1f4b858748b6ace0a7fb83`.
- [Exact hosted run 46829744505](https://github.com/mcpdev80/baseharbor/actions/runs/46829744505) failed `PR · Native gate plan`, `PR · Candidate-added checks` and `PR Selected Checks`.
- At measured develop `df7b974c0a3c4dc67d7595465f27bc710509acb8`, the native plan step in `.github/workflows/ci.yml` takes `HEAD_SHA` from `github.sha` and passes it as `--integration-sha`. The current parent handoff records a successful controlled comparison with the candidate integration SHA. Verify the trusted artifact, base, PR head and integration commit together before choosing the correct binding.
- The same run separately reported missing executable declaration for `atomic/podman/lifecycle`.

## Scope

Reproduce the exact existing validation inputs from the two failed checks. Check base, PR head, generated candidate and integration artifact identities before changing the workflow. Owner-held implementation scope is limited to the exact native-plan invocation and the existing candidate job/manifest path needed to execute the required rootless Podman lifecycle gate. Assign any independently required test file with the current CI owner before editing it. PR #1936 retains its independent planner test ownership. The zsh and fish setup belongs to card 0428-420.

## Acceptance

- Record the actual trusted input tuple and preserve its verified binding. A positive control accepts the verified integration identity and a wrong-identity control fails closed. Keep missing source classification separate from the identity check.
- The candidate router selects the named executables for the required Docker data-capabilities and Podman lifecycle checks. An exact-candidate build, a runner check and a verified Demo pin must be available on those paths. Record selection and terminal execution, and reject missing or skipped checks.
- Normal affected checks cover these changes. Before any hosted execution, document the selected jobs and the exact candidate SHA. Avoid unrelated matrices and manual broad qualification.
- Independent review confirms exact binding, preserved required checks, and scoped changes. Close this successor only with published implementation evidence and actual selected execution. Card 0428-351 then needs fresh exact-head qualification of its own candidate.

## Handoff

The Owner approved this routing change for #1877, #1879 and #1901. The #1901 integration identity already matches the verified artifact. The old failure also reported unclassified source paths. Correct the existing candidate job route and its prerequisites, then qualify the three affected product candidates against their actual sources.
