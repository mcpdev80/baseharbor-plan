---
id: t-20261215-release-runtime-source-history
card_number: "0428-455"
card_short_title: "release runtime source history"
type: task
areas: [ci]
release: v0.4.28
version: v0.4.28
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Run protected native follow-ups for pull requests against versioned release branches using the same exact source validation as…
kanban_title: "0428-455 · release runtime source history"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2066"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2066@d04a6362f6fa51272bc7620b5e03a8deee442001"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49466742756/job/152278179930", "https://github.com/mcpdev80/baseharbor/actions/runs/49467314059", "https://github.com/mcpdev80/baseharbor/actions/runs/49464767167/job/152273178133", "https://github.com/mcpdev80/baseharbor/actions/runs/49464767167/job/152273178060"]
---

- [x] t-20261215-release-runtime-source-history · Bind runtime follow-ups to the release target history #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2066](https://github.com/mcpdev80/baseharbor/pull/2066)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49466742756/job/152278179930), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49467314059), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49464767167/job/152273178133), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49464767167/job/152273178060)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2066](https://github.com/mcpdev80/baseharbor/pull/2066)  
**Source:** 
<!-- /generated:links -->

## Goal

Run protected native follow-ups for pull requests against versioned release branches using the same exact source validation as development pull requests.

## Acceptance

- Fetch the actual versioned release target and prove ancestry from the event base through the selected trusted base.
- Preserve exact candidate checkout and parent checks, plus the development and stacked PR behavior.
- Reject a trusted base outside the designated target history and invalid release target names.

## Required checks

- **Test binding:** Existing CI executor suite. `RuntimeSourceTests.test_release_history_is_bound_to_the_actual_pr_target` runs through `ci-executor-tests` when script changes select the normal PR CI checks. The regression creates distinct development and release histories and exercises the runtime-source CLI.
- The release port reruns the affected Docker and Podman gates on the accepted policy base, using the same exact source verification entry point.

## Public status history and evidence

- The release port's Docker and Podman lifecycle jobs rejected the trusted release commit before any lifecycle fixture ran because the guard checked development ancestry. The release port remains blocked pending repair and genuine runtime evidence.

- [Core #2066](https://github.com/mcpdev80/baseharbor/pull/2066) passed the hosted [CI executor tests](https://github.com/mcpdev80/baseharbor/actions/runs/49466742756/job/152277433475) and [required PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49466742756/job/152278179930) at head `d04a6362f6fa51272bc7620b5e03a8deee442001`. The [release branch integration](https://github.com/mcpdev80/baseharbor/commit/0645b211c161751cd185e8f653ded672043f5a6f) has the tested tree. The [updated port run](https://github.com/mcpdev80/baseharbor/actions/runs/49467314059) checks the correction with the selected Docker and Podman workloads.

- The corrected port executed the affected gates on GitHub integration `7bd6c94cbfd1bdeba16161efe8aa0e268593ce3e` with trusted release base `0645b211c161751cd185e8f653ded672043f5a6f`. [Docker lifecycle](https://github.com/mcpdev80/baseharbor/actions/runs/49467314059/job/152281404096), [Podman lifecycle](https://github.com/mcpdev80/baseharbor/actions/runs/49467314059/job/152281404202), [Docker backup/restore](https://github.com/mcpdev80/baseharbor/actions/runs/49467314059/job/152281403736), [Docker observability](https://github.com/mcpdev80/baseharbor/actions/runs/49467314059/job/152281403720) and [Podman observability](https://github.com/mcpdev80/baseharbor/actions/runs/49467314059/job/152281404220) all passed. Both lifecycle jobs executed the real repository lifecycle, provider workloads, source rebuild and identity reattachment tests.
