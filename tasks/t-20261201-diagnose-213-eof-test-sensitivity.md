---
id: t-20261201-diagnose-213-eof-test-sensitivity
card_number: "0428-366"
card_short_title: "prove trust EOF test"
type: task
areas: [cli]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Verify that the interactive CLI EOF regression tests associated with 0428-213 cover the intended behavior. Continue CI follow-up…
kanban_title: 0428-366 · prove trust EOF test
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1920]
sources: []
blocker: ""
wait_reason: ""
resolution: superseded
superseded_by: t-20261121-trust-uninstall-false-green
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-366-mutation-run.md"]
kanban_followup_needed: ""
---

- [x] t-20261201-diagnose-213-eof-test-sensitivity · CLI: prove trust EOF test sensitivity #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1920](https://github.com/mcpdev80/baseharbor/pull/1920)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-366-mutation-run.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** superseded  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1920](https://github.com/mcpdev80/baseharbor/pull/1920)  
**Source:** 
<!-- /generated:links -->

## Goal

Verify that the interactive CLI EOF regression tests associated with [0428-213](t-20261121-trust-uninstall-false-green.md) cover the intended behavior. Continue CI follow-up only in the existing [product PR #1920](https://github.com/mcpdev80/baseharbor/pull/1920).

## Scope

- Keep the same card, product PR, and PR branch. Use the existing trusted CLI checks and make only the minimum CI routing correction needed in that PR.
- Do not create a separate evidence branch or PR, weaken authorization or checks, or claim a missing result as passing.

## Evidence and acceptance

- Confirm the three prompt-path tests select the narrow existing CLI shard. Record the JSON-mode test separately; it is not evidence for the interactive prompt path.
- Record the exact candidate SHA, executed tests, check name, and run link. A green check that did not execute those tests is not evidence.
- Maintainer decision (2026-12-08): accept the in-PR synthetic negative controls, together with the executed Hosted CLI tests on the exact candidate, in lieu of a historical Hosted fail-before run. The historical witness remains unverified. No separate evidence PR or mutation of production code is required. See the linked evidence for exact head, CI, and review.

## Historical outcome

Run 46546104957 did not execute the targeted CLI shard and produced no fail-before evidence. The separate evidence-branch procedure and the earlier disposition are historical, not instructions to retry and not an active owner hold. See the existing evidence link above.


The accepted replacement evidence is carried by 0428-213 in the same #1920. This evidence task ends as superseded, not as a second product merge or independent acceptance.
