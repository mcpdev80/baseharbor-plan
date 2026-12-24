---
id: t-20261224-r29-trusted-prose-doc-routing
card_number: "0429-040"
card_short_title: "Trusted prose CI routing"
type: bug
areas: [ci]
release: v0.4.29
version: ""
parent: core-818
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_summary: "Remove the recurring false unresolved runtime-owner classification for modified, existing ordinary EN/DE product prose mixed…"
kanban_title: "0429-040 · Trusted prose CI routing"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2222]
merge_heads: ["mcpdev80/baseharbor#2222@d3c36ad1297ecfeb9cfe82bb38c4950c1dc838ee"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2222", "https://github.com/mcpdev80/baseharbor/actions/runs/51467149853/job/159047003429", "https://github.com/mcpdev80/baseharbor/actions/runs/51562355255"]
---

- [x] t-20261224-r29-trusted-prose-doc-routing · Trusted prose CI routing #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2222](https://github.com/mcpdev80/baseharbor/pull/2222)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2222), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/51467149853/job/159047003429), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/51562355255)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md)  
**Parent:** [core-818](../epics/core-818-host-platforms.md)  
**Depends on:** none  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2222](https://github.com/mcpdev80/baseharbor/pull/2222)  
**Source:** 
<!-- /generated:links -->

## Goal

Remove the recurring false unresolved runtime-owner classification for modified,
existing ordinary EN/DE product prose mixed with covered runtime changes.

## Scope

- Write set: scripts/pr-gate-plan.py and scripts/test_pr_gate_plan.py.
- For modified existing Markdown/RST under the reference, how-to and CLI prose
  roots, require the trusted targeted planner to independently classify the
  path as documentation, select all existing documentation validations, and
  verify regular non-executable files in both immutable source trees.
- Preserve all selected runtime gates, existing validations and unresolved
  causes. Do not absorb new, removed, renamed, type-changed, executable or
  symlink paths, contract specifications, unknown or uncataloged production
  sources, or paths with incomplete documentation checks.
- No workflow, repository settings, approval, runtime coverage, or production
  source changes. This independently accepted policy correction is not a
  duplicate product PR for 0429-006 / #2221.

## Acceptance and required checks

- Local planner, coverage, native gate plan and diff resolver regressions
  establish the narrow positive route and fail-closed negatives.
- Exact existing #2221 diff resolves under the repaired trusted policy with all
  original mandatory validations and atomic/podman/lifecycle still selected.
  The native planner accepts the repaired exact artifact.
- The policy-only candidate resolves under the original unchanged trusted
  controller and passes ordinary hosted required checks. Review and merge
  through normal protected GitHub flow.
- After the policy correction is merged, re-evaluate existing #2221 on the
  actual updated protected base. Product acceptance remains independent.

## Public status history and evidence

2026-12-24: Independent durable CI policy correction authorized. PR #2222
head d3c36ad1297ecfeb9cfe82bb38c4950c1dc838ee on base
0e8e1d7896017f2761071ae6151d2cfa7e88d2d1 has 450 passing local tests,
a clean diff check, and the same 13 mandatory validations plus
atomic/podman/lifecycle in the exact #2221 trusted planner replay. Ordinary
hosted CI and regular protected merge remain pending.


2026-12-24 10:11 UTC: PR #2222 passed the exact-head hosted [CI run
51562355255](https://github.com/mcpdev80/baseharbor/actions/runs/51562355255),
including workflow policy, Trusted Plan, Native gate plan, planner and executor
regressions, receipt execution and the required PR Selected Checks. Normal
protected merge was confirmed on develop at
9b1c289a03b7f6833fe91c470cb64df2c118b118. Independent policy correction accepted;
#2221 remains open for its own new-base hosted qualification and product
acceptance, without any inferred approval or closure.
