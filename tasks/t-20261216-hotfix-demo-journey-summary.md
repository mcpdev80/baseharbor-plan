---
id: t-20261216-hotfix-demo-journey-summary
type: bug
areas: [ci, demo]
release: v0.4.28.1
version: ""
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2110", "mcpdev80/baseharbor#2111"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49736856907#summary-153215997820", "https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/attempts/1#summary-153216213655"]
---

- [x] t-20261216-hotfix-demo-journey-summary · Display actual Demo group results in the targeted workflow summary #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2110](https://github.com/mcpdev80/baseharbor/pull/2110), [baseharbor#2111](https://github.com/mcpdev80/baseharbor/pull/2111)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49736856907#summary-153215997820), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/attempts/1#summary-153216213655)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2110](https://github.com/mcpdev80/baseharbor/pull/2110), [baseharbor#2111](https://github.com/mcpdev80/baseharbor/pull/2111)  
**Source:** 
<!-- /generated:links -->

## Goal

Show the per-group native Demo evidence on the existing targeted reference journey run.

## Reproduction and scope

The Demo acceptance script writes bare group IDs such as `guided` and `full-destroy` to `groups.tsv`. The targeted workflow summary only rendered IDs already prefixed by `demo-`, leaving an empty table even when the file contained group results. Decode the actual format, add the display prefix, and validate both the group ID and result before writing the Markdown summary. Retain the existing test execution, outcomes and cleanup.

## Required checks

- **Test binding:** existing focused CI executor suite via `scripts/test_targeted_gate_ref.py`.
- The same workflow summary program must render the real bare ID with passing and blocked statuses and reject malformed rows. Verify hosted summaries on the final Docker and Podman reference runs when the frozen pair is available.

## Public status history and evidence

- 2026-12-16: The new regression executed the previous workflow summary code against the Demo format and reproduced an empty table. The corrected summary passed the targeted workflow and release selector suites, 50 tests locally.

- On 2026-12-16, the scoped correction entered the hotfix branch review in [Core #2110](https://github.com/mcpdev80/baseharbor/pull/2110). Selected workflow and executor verification is running.

- On 2026-12-16, [hotfix CI](https://github.com/mcpdev80/baseharbor/actions/runs/49718636632) and [develop CI](https://github.com/mcpdev80/baseharbor/actions/runs/49718653958) passed the workflow correction, which merged to both protected targets. The final reference runs will verify the generated group tables.

The protected targeted workflow rendered all 17 actual group rows on Docker and Podman. Docker shows Config Matrix ERROR with later groups BLOCKED. Podman shows Config Matrix PASS, Guided ERROR and later groups BLOCKED. The group summary follows the actual acceptance outputs on both runs. The red runtime outcomes remain tracked in HF-21 and HF-24. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49736856907#summary-153215997820) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326/attempts/1#summary-153216213655)
