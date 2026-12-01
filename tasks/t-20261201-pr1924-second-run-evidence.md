---
id: t-20261201-pr1924-second-run-evidence
card_number: "0428-377"
card_short_title: "capture the second qualifying"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: Luna (PO disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Capture a second distinct, qualifying successful Hosted CI run for PR #1924 at exact head…"
kanban_title: 0428-377 · capture the second qualifying
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1924]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: [https://github.com/mcpdev80/baseharbor/pull/1924, https://github.com/mcpdev80/baseharbor/actions/runs/46620765200, https://github.com/mcpdev80/baseharbor/actions/runs/46630020137, https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-367-pr1924-second-run-attempt.md]
---

- [x] t-20261201-pr1924-second-run-evidence · CI: capture the second qualifying run for PR 1924 #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Luna (PO disposition)  
    **PR:** [baseharbor#1924](https://github.com/mcpdev80/baseharbor/pull/1924)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1924), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46620765200), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46630020137), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-367-pr1924-second-run-attempt.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO disposition)  
**Priority:** not set  
**PRs:** [baseharbor#1924](https://github.com/mcpdev80/baseharbor/pull/1924)  
**Source:** 
<!-- /generated:links -->

## Goal

Capture a second distinct, qualifying successful Hosted CI run for PR #1924 at exact head `d34ea3fff7f4ce462c4b279d159c94a9d9024a11`, so the independent merge qualification can verify the required two-Run-ID evidence.

## Scope

- In scope: Refresh PR #1924 head and `develop`; verify the existing successful run `46620765200` at the exact head; obtain or identify a second distinct completed successful qualifying run on that same head and record exact run/job IDs, integration identity, and URLs.
- Out of scope: code edits, PR changes, merge/acceptance, changes to card 0428-367, tests/builds, broad reruns, or any head mutation. No second run may be triggered if it would replace/cancel required evidence; use a safe independent run path or report the precise blocker.

## Acceptance

- Confirm current PR head remains the specified SHA and `develop` has not changed the candidate context.
- Record two distinct qualifying successful Run IDs on that exact head, including the required `PR Selected Checks` integration identity and terminal job outcomes.
- If a second qualifying run cannot safely be obtained, record UNKNOWN/blocker and stop; do not claim qualification.

## Required checks

No new test execution. Read-only hosted run inspection or the specific safe qualification run already authorized by the existing w510 mission only.



## Dependencies and file ownership

- Owned files or areas: none; GitHub run metadata is read-only.
- Shared files: none; do not change 0428-367 or the PR.

## Handoff

- Current state, exact head, two distinct run IDs/job outcomes and evidence links. No merge or acceptance.


## PO-Disposition — 2026-12-01

Der Auftrag ist als Diagnose geschlossen/angenommen, nicht als qualifizierte Zweitlauf-Evidence. Am exakten Head `d34ea3fff7f4ce462c4b279d159c94a9d9024a11` bleibt nur Run `46620765200` (`pull_request`, success, PR Selected Checks Integration 15368). Run `46630020137` (`workflow_dispatch`) endete cancelled; `validate` wurde abgebrochen und `PR Selected Checks` strukturell übersprungen (`if: github.event_name == 'pull_request'`). Damit erfüllt er die geforderte zweite Run-ID nicht. Ein GitHub-Rerun würde denselben Run erneut versuchen und erzeugt keine unabhängige Run-ID; keine PR-Manipulation oder unbelegte Rerun-Annahme. 0428-367/#1924 bleibt unter Merge-/Accept-Halt, bis ein zulässiger Weg zwei unterschiedliche erfolgreiche qualifizierende IDs am selben Head belegt. Vollständige Worker-Evidence: [Zweitlauf-Versuch](../evidence/2026-12-01/0428-367-pr1924-second-run-attempt.md).
