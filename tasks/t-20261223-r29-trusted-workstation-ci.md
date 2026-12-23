---
id: t-20261223-r29-trusted-workstation-ci
card_number: "0429-039"
card_short_title: "Trusted workstation CI routing"
type: bug
areas: [ci]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: review
kanban_lane: review
kanban_summary: Remove the recurring trusted-planner deadlock for the scoped workstation lifecycle while preserving the trusted coverage…
kanban_title: "0429-039 · Trusted workstation CI routing"
priority: high
depends_on: [t-20261219-ci-gate-ablation]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2220]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2220", "https://github.com/mcpdev80/baseharbor/actions/runs/51375968692/job/158732919591"]
---

- [ ] t-20261223-r29-trusted-workstation-ci · Trusted workstation CI routing #task #release/v0-4-29 #status/review #view/review #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2220](https://github.com/mcpdev80/baseharbor/pull/2220)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2220), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/51375968692/job/158732919591)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** [t-20261219-ci-gate-ablation](t-20261219-ci-gate-ablation.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2220](https://github.com/mcpdev80/baseharbor/pull/2220)  
**Source:** 
<!-- /generated:links -->

## Goal

Remove the recurring trusted-planner deadlock for the scoped workstation
lifecycle while preserving the trusted coverage boundary and mandatory
qualification of affected behavior.

## Scope

- Keep the existing trusted-base source-family mechanism and add the reviewed,
  bounded workstation lifecycle family with both native onboarding checks.
- Recognize only strictly additive literal CLI exclusions with identical
  surrounding source, retaining all other mixed registration/execution
  review guards and normal CLI/documentation checks.
- Select genuine WSL2 for affected workstation source paths and require the
  scoped offboarding regression contracts inside the verified guest when the
  feature exists.
- No candidate-controlled minima, disabled check, generic unknown-source
  acceptance, helper product PR for 031, or product execution change.

## Acceptance and required checks

- Unknown paths, removed/changed exclusions, other source edits, missing
  native definitions and candidate attempts to shrink the inherited route
  remain rejected.
- The CI-only diff resolves against the previous unchanged trusted base and
  passes standard hosted workflow, planner, executor and required checks.
- The exact existing #2219 candidate diff selects the required native checks
  and genuine WSL2 job using the new trusted policy. Its actual hosted
  offboarding results remain the separate 031 acceptance.
- Record exact source/target and check result after review and normal merge;
  no Done before verified green CI and published merge.

## Public status history and evidence

2026-12-23: Corrective change explicitly approved as a distinct CI policy
increment. [PR #2220](https://github.com/mcpdev80/baseharbor/pull/2220)
head `1282902691e54431afab977c57c1c7c8cf6512fc`, base
`ee038a6c8d817b3817823a38571bbebc001d4048`. Local regression run:
470 tests, two skipped; standalone genuine runner unit tests passed.
Local old trusted planner resolved the CI-only candidate. The patched local
planner resolved the exact existing PR #2219 integration and native matrix.
Hosted check execution and regular merge remain pending.
