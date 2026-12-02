---
id: t-20261202-pr1868-postfix-gate-declaration
card_number: "0428-421"
card_short_title: "1868 gate fix diagnosis"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: w632-0428-421-421diag
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine why PR #1868 still fails PR · Candidate-added checks after the trusted-base candidate dispatcher correction in PR…"
kanban_title: 0428-421 · 1868 gate fix diagnosis
priority: high
depends_on: [t-20261201-trusted-base-candidate-gate-routing]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1868]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/pull/1868
  - https://github.com/mcpdev80/baseharbor/actions/runs/46832014022
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-326-sync.md
  - https://github.com/mcpdev80/baseharbor/pull/1924
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md
---

- [x] t-20261202-pr1868-postfix-gate-declaration · Diagnose PR #1868's post-fix candidate-gate declaration failure #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** w632-0428-421-421diag · **Priority:** high  
    **PR:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1868), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46832014022), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-326-sync.md), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1924), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261201-trusted-base-candidate-gate-routing](t-20261201-trusted-base-candidate-gate-routing.md)  
**Owner:** w632-0428-421-421diag  
**Priority:** high  
**PRs:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine why PR #1868 still fails `PR · Candidate-added checks` after the trusted-base candidate dispatcher correction in PR #1924 was merged. The exact current failure reports `atomic/docker/data-capabilities` and `atomic/podman/data-capabilities` as selected candidate gates without executable declarations, while the earlier 0428-326 diagnosis identified these IDs as trusted-base selected gates.

## Scope

- Execution: read-only.
- Refresh PR #1868, its exact head, current `develop`, run 46832014022, failed job 143291277572, and its `BASE_SHA` input. The recorded live head is `17f75e697bfbde56b91563b222eecb3f2e2b84cb`; the job log records base `df7b974c0a3c4dc67d7595465f27bc710509acb8`.
- Inspect the run's trusted and candidate plan artifacts, selected gate sets, exact PR diff, the base versions of `scripts/pr-candidate-advisory.py` and `scripts/pr-candidate-gate-dispatch.py`, and the corresponding base/candidate gate manifests. Explain whether these gates are truly candidate-only for this exact diff, whether the merged dispatcher receives the verified base selection, or whether the observed failure is caused by a different input or routing boundary.
- Reconcile the result against the existing 0428-326 report and accepted 0428-367 task. Name the smallest next action and exact owning card/file boundary; if a CI-owner change is required, identify it without editing it.
- Explicitly distinguish the separate missing-shell failure on PRs #1890/#1891 already covered by blocked card 0428-420; do not duplicate that issue or broaden this card to those PRs.
- Out of scope: product, test, catalog, workflow, branch, PR, or Plan-card edits; local tests/builds; CI triggers/reruns; PR comments/reviews; merge or acceptance.

## Acceptance

- Record exact PR head, `develop`/`BASE_SHA`, run/job IDs, terminal outcomes, and the precise failing message.
- Cite the artifact fields and source lines that explain how the two gate IDs enter `selected`, `base_selected`, `trusted`, and `missing` for this run.
- State whether the prior diagnosis remains correct, is incomplete, or is superseded, with evidence for the distinction.
- Recommend exactly one next action with its owner and file boundary, or document why no further action is warranted.
- Save a redacted report at `coordinator/evidence/handoff-2026-12-02/0428-421-pr1868-postfix-declaration.md` and send Luna a short V2 handoff.

## Required checks

None. This is read-only diagnosis; no tests, builds, Hosted CI runs, runtime work, or PR actions are authorized.

## Dependencies and file ownership

- Owned files or areas: none; GitHub run artifacts, PR metadata, and source inspection only.
- Dependencies: `t-20261201-trusted-base-candidate-gate-routing` (0428-367) is accepted and merged; no other task is a prerequisite.
- Evidence output: `coordinator/evidence/handoff-2026-12-02/0428-421-pr1868-postfix-declaration.md` in the coordinator handoff area; Luna publishes Plan evidence after handoff.

## Handoff

This diagnosis is disjoint from implementation/requalification card 0428-326 and the Owner-only workflow blocker 0428-351. Current witness: PR #1868 head `17f75e697bfbde56b91563b222eecb3f2e2b84cb`; run 46832014022 failed at candidate declaration validation on post-merge base `df7b974c0a3c4dc67d7595465f27bc710509acb8`. Refresh all refs and claims before starting.


## Luna-Abnahme nach Flash 3334 — 2026-12-02

Die read-only Diagnose ist angenommen und geschlossen. Sie belegt, dass Run 46832014022 durch den Rebase-Integrationshead die trusted-native Witness-Referenzen verlor; aktuelles `develop` ist weiterhin `df7b974c0a3c4dc67d7595465f27bc710509acb8`, PR #1868 steht OPEN/BEHIND auf `17f75e697bfbde56b91563b222eecb3f2e2b84cb`. Siehe [Diagnosebericht](../evidence/2026-12-02/0428-421-pr1868-gate-diagnosis.md). PO-Disposition: 0428-326 reaktiviert für den normalen Develop-Merge und exakte Hosted-Requalifikation gemäß bestehendem Task-Vertrag.
