---
id: t-20261202-0428-360-podman-root-cause-review
card_number: "0428-419"
card_short_title: "Podman readiness RCA"
type: review
areas: [cli, runtime, testing]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Determine why the rootless Podman TestRemoteApplyCandidateConsentConnectorRuntime run on PR #1918 creates Quadlet unit…"
kanban_title: 0428-419 · Podman readiness RCA
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1918]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/pull/1918
  - https://github.com/mcpdev80/baseharbor/actions/runs/46492820308
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-419-podman-root-cause.md
  - https://github.com/mcpdev80/baseharbor/actions/runs/46492820308
---

- [x] t-20261202-0428-360-podman-root-cause-review · Podman remote consent readiness root-cause review #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/runtime #area/testing #kind/review
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1918](https://github.com/mcpdev80/baseharbor/pull/1918)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1918), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46492820308), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-419-podman-root-cause.md), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46492820308)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261211-podman-unit-attribution-review](t-20261211-podman-unit-attribution-review.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1918](https://github.com/mcpdev80/baseharbor/pull/1918)  
**Source:** 
<!-- /generated:links -->

## Goal

Determine why the rootless Podman `TestRemoteApplyCandidateConsentConnectorRuntime` run on PR #1918 creates Quadlet unit files/network but has no observable container at the 90-second readiness timeout, while Docker passes. Separate a failed/dropped request or activation from a container that starts and is immediately removed.

## Scope

- Execution: read-only.
- Inspect the exact hosted run artifacts and test timeline already collected for PR #1918, the current `scripts/ci-pr-remote-consent-runtime.sh` setup and invocation chain, and the directly relevant Quadlet/targetsession activation code. Record the exact candidate SHA and run IDs used.
- Test the competing explanations only against existing logs/artifacts and source call paths. Provide file/line evidence for any conclusion and name the narrowest implementation path supported by the evidence.
- If existing evidence cannot distinguish the hypotheses, state exactly what additional observation is needed and the minimal file/job path that would provide it. Do not select or implement a speculative fix.
- No source edits, test/build execution, CI trigger/rerun, branch/PR operation, runner mutation, or runtime cleanup. Preserve the existing #1918 PR and worktrees.

## Acceptance

- Evidence distinguishes which of these are proven, disproven, or still uncertain: request/admit timeout; Quadlet/systemd activation failure; successful start followed by premature removal.
- Record exact source file/line and hosted artifact/log evidence for each conclusion; explicitly preserve unresolved alternatives where the evidence is insufficient.
- Recommend one bounded next action with exact file paths. Any production write-set expansion returns to Coordinator for disposition before implementation.
- Publish the report; do not change PR #1918.

## Required checks

- No tests or builds: this card is read-only. No hosted CI is triggered.

## Dependencies and file ownership

- Owned files or areas: none; read-only review only.
- Read-only inputs: `scripts/ci-pr-remote-consent-runtime.sh`, existing PR #1918 hosted artifacts, and the directly relevant Quadlet/targetsession source paths.
- 0428-360 remains the implementation card and exclusively owns its existing two product paths. This review introduces no overlapping write-set. Serialize any later push on shared PR #1918 with its parent owner.

## Handoff

Return the exact hypothesis-by-hypothesis evidence matrix, terminal run IDs, source line references, unresolved evidence gaps, and one narrowly scoped recommendation.


## Coordinator disposition — V2 3262 (2026-12-02)

Accepted the read-only review. It excludes H1 (the invoke chain returned success), finds H2 (Quadlet `enable=true` with a silent restart failure) plausible, and correctly leaves H2 versus H3 unresolved without unit journal/process history. No speculative product fix is authorized by this report. Durable worker evidence: `evidence/2026-12-02/0428-419-podman-root-cause.md`.
