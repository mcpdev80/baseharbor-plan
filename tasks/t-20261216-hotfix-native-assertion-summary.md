---
id: t-20261216-hotfix-native-assertion-summary
type: bug
areas: [ci]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2143", "mcpdev80/baseharbor#2144"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050", "https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719"]
---

- [x] t-20261216-hotfix-native-assertion-summary · HF-29 · Show the original native failure after successful test transcripts #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2143](https://github.com/mcpdev80/baseharbor/pull/2143), [baseharbor#2144](https://github.com/mcpdev80/baseharbor/pull/2144)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2143](https://github.com/mcpdev80/baseharbor/pull/2143), [baseharbor#2144](https://github.com/mcpdev80/baseharbor/pull/2144)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact Docker and Podman reference jobs passed all 25 Guided regressions and subsequently failed while renewing the managed owner. Their original failure summaries instead filled the eight available lines with expected errors and panics emitted as test inputs by passing consent cases. HF-23 addressed a separate artifact-publication claim. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719)

## Acceptance

- Omit a verbose unittest transcript only when it has a completed passing result. Retain the output from failing or interrupted suites and the actual native failure with its group result.
- Keep output bounds and redaction. Preserve gate results, runtime execution and the original workflow failure status.
- Reproduce the report using the existing summary tests, verify the existing source and CI-policy lane on the protected hotfix and develop candidates, and retain unchanged runtime evidence.

## Regression evidence

The summary test fails on the previous reader because the eight output lines contain simulated errors from the successful suite. The updated reader reports the managed operator phase and failed Demo group. Interrupted and failing suites are retained. The five existing collector and summary tests pass on each local candidate; the protected selector schedules CI validation without runtime jobs.

The required selected checks passed on release and develop, including the five source tests. Protected merges `6d9a4fa2f694e3afdf7af5b4431f471cad8d61f1` and `f99cac41cc67fd8d1c3768ec1f4f98479b913858` each preserve the tested tree. The report runs on failure and introduces no runtime selection. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49771085083) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49771089125)
