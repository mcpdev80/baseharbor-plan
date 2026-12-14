---
id: t-20261214-first-workstation-target-enrollment
card_number: "0428-454"
card_short_title: Register first enrolled Target
type: bug
areas: [cli, security]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: [t-20261214-remote-checkout-attachment]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2043]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2043@b6dd1ec2118b327fb8698131fa5029fcf5f6b88d"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49398225335/job/152045098216", "https://github.com/mcpdev80/baseharbor/commit/e607b94b98f4b894646a9b950ceb70e18c32b0b0"]
kanban_title: 0428-454 · Register first enrolled Target
---

- [x] t-20261214-first-workstation-target-enrollment · Register first enrolled Target #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2043](https://github.com/mcpdev80/baseharbor/pull/2043)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49398225335/job/152045098216), [proof 2](https://github.com/mcpdev80/baseharbor/commit/e607b94b98f4b894646a9b950ceb70e18c32b0b0)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-remote-checkout-attachment](t-20261214-remote-checkout-attachment.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2043](https://github.com/mcpdev80/baseharbor/pull/2043)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

A real invitation import on a fresh workstation verifies its owning Core, then fails to register the local Target because it requires the operator session for that missing Target. Persist the first local connection only after verified device enrollment. Keep ordinary Target creation and existing configurations behind their existing operator authorization. Concurrent first-Target registration must preserve the configuration owner and fail on a changed configuration.

## Required checks and acceptance

- Run the existing native workstation onboarding test with an unprivileged import context on Docker and rootless Podman. Check both separate enrolled devices, deployment, peer attachment and remote destroy.
- Preserve the existing unauthorized and non-member Target-creation regressions and foreign-installation enrollment rejection.
- Require the selected Core checks and verify the exact merge tree. Shared team mutation, replay, revocation and isolation remain tracked separately.

## Exact integration evidence

Core [#2043](https://github.com/mcpdev80/baseharbor/pull/2043) at head `b6dd1ec2118b327fb8698131fa5029fcf5f6b88d` passed the [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49398225335/job/152045098216), including unauthenticated first-Target import in both native workstation onboarding jobs. The protected [merge](https://github.com/mcpdev80/baseharbor/commit/e607b94b98f4b894646a9b950ceb70e18c32b0b0) has the tested tree `92009e337a0ee23a6e297043118831b5a02e27a9`. The separate team fixture remains open.
