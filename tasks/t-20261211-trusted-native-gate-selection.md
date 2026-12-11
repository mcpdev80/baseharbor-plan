---
id: t-20261211-trusted-native-gate-selection
card_number: "0428-429"
card_short_title: "trusted native gate selection"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Replace the PR-head branch-name exception used to select the Compose service-ID qualification gates with an explicit selection…
kanban_title: 0428-429 · trusted native gate selection
priority: high
depends_on: [t-20261201-trusted-base-candidate-gate-routing]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1997"]
merge_heads: ["mcpdev80/baseharbor#1997@1bcafa7d121c79324da8ee960ae951ebd58c8157"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1997", "https://github.com/mcpdev80/baseharbor/commit/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd", "https://github.com/mcpdev80/baseharbor/actions/runs/48840027760"]
---

- [x] t-20261211-trusted-native-gate-selection · 0428-429 · CI: trusted branch-independent native-gate selection #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1997](https://github.com/mcpdev80/baseharbor/pull/1997)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1997), [proof 2](https://github.com/mcpdev80/baseharbor/commit/b5c6d05663071ff0b00d053d6fa5e98e801ca1dd), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/48840027760)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261201-trusted-base-candidate-gate-routing](t-20261201-trusted-base-candidate-gate-routing.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1997](https://github.com/mcpdev80/baseharbor/pull/1997)  
**Source:** 
<!-- /generated:links -->

## Goal

Replace the PR-head branch-name exception used to select the Compose service-ID qualification gates with an explicit selection signal read only from the verified trusted base policy. When that policy requests the qualification group, require and execute both existing native gates.

## Scope

- In scope: trusted-base policy/catalog representation and validation of the qualification signal; branch-independent selection in the existing PR gate planner/workflow; focused regression coverage in the existing CI validation route.
- Out of scope: changes to gate semantics, permissions, or security behavior; new native gates or CI frameworks; forcing this qualification group on unrelated PRs; changes to card 0428-288 or implementation work in qualification PR #1963.

## Acceptance

- The selector reads the qualification signal and gate definitions from the verified trusted base for every PR. PR-head branch names and candidate-only policy/catalog content have no effect on whether the group is selected.
- When the trusted-base signal requests this group, the required/execution matrix contains exactly `native/docker/data-capabilities` with runtime `docker` and `native/podman/data-capabilities` with runtime `podman`. Both are required together; a missing, duplicate, malformed, or runtime-mismatched member fails closed before dispatch, with no partial group.
- With the same trusted base and changed paths, renaming the PR head branch leaves the selected matrix unchanged. A candidate-only attempt to add, remove, or alter the signal also leaves the trusted-base result unchanged.
- When the trusted base does not request this group, existing changed-path and trusted-plan selection remains unchanged; unrelated PRs do not acquire either qualification gate solely because of their branch name.
- Existing CI validation includes regressions for the selected pair, malformed/incomplete group, candidate-policy tampering, branch-name independence, and unrelated-PR non-selection. The tests execute through the existing selector/workflow validation route without adding a CI framework.
- The plan/PR evidence identifies the trusted base and policy revision used, exact selected gate IDs and runtimes, the selector check that executed, and the result. No qualification is claimed from a skipped or merely declared gate.

## Required checks

- Bind the selector and workflow regressions to the existing focused CI validation route. Prove positive selection for the qualification signal and non-selection for an unrelated PR context; record exact test IDs, selected check, trigger, and result on the candidate SHA.
- Preserve existing native execution definitions and require the Docker and rootless Podman gates independently whenever the trusted signal selects the group.

## Dependencies and scope

- Depends on accepted 0428-367 (`CI: separate trusted base and candidate gate routing`), which establishes the trusted-base selection boundary. The trusted base used for qualification must contain the explicit group signal and both registered native gate definitions before those gates can be required by downstream PRs.
- Card 0428-288 remains documentation/qualification only. PR #1963 is evidence for the current gate pair and is not the product implementation or a dependency to merge for this fix.
- First step: inspect the existing trusted-base policy/catalog and selector tests, then define the smallest explicit group signal and its fail-closed validation within the existing mechanism.
