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
kanban_status: active
kanban_lane: active
priority: high
depends_on: [t-20261214-remote-checkout-attachment]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2043]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-454 · Register first enrolled Target
---

- [ ] t-20261214-first-workstation-target-enrollment · Register first enrolled Target #task #release/v0-4-28 #status/active #view/active #area/cli #area/security #kind/bug
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2043](https://github.com/mcpdev80/baseharbor/pull/2043)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-remote-checkout-attachment](t-20261214-remote-checkout-attachment.md)  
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
