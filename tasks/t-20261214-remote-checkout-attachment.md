---
id: t-20261214-remote-checkout-attachment
card_number: "0428-441"
card_short_title: Attach from a workstation
type: task
areas: [architecture, cli]
release: v0.4.28
version: ""
parent: v0.4.28
priority: high
owner: ""
kanban_status: closed
kanban_lane: closed
depends_on: [t-20261202-shared-app-checkout-attachment, t-20261214-remote-attachment-check-routing]
blocked_by: [t-20261214-remote-attachment-discovery-routing]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2040]
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2040@cb2865c80fb443f0f3db9dc3a8cfd14d2e8e5b68"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49391985790/job/152024705206", "https://github.com/mcpdev80/baseharbor/commit/858ebf9f0a7432892c2fbeaeca08c22856775b72"]
kanban_title: 0428-441 · Attach from a workstation
---

- [x] t-20261214-remote-checkout-attachment · Resolve an explicit attachment over authenticated Core transport #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/architecture #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2040](https://github.com/mcpdev80/baseharbor/pull/2040)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49391985790/job/152024705206), [proof 2](https://github.com/mcpdev80/baseharbor/commit/858ebf9f0a7432892c2fbeaeca08c22856775b72)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261202-shared-app-checkout-attachment](t-20261202-shared-app-checkout-attachment.md), [t-20261214-remote-attachment-check-routing](t-20261214-remote-attachment-check-routing.md)  
**Blocker follow-ups:** [t-20261214-remote-attachment-discovery-routing](t-20261214-remote-attachment-discovery-routing.md)  
**Required by:** [t-20261214-first-workstation-target-enrollment](t-20261214-first-workstation-target-enrollment.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2040](https://github.com/mcpdev80/baseharbor/pull/2040)  
**Source:** 
<!-- /generated:links -->

## Goal

An enrolled workstation can explicitly attach a checkout to an existing application on its owning Core. It receives the canonical application ID and current applied revision through the authenticated transport. A second enrolled workstation selecting the same installation, Target, environment and application ID receives the same result.

## Verified gap

Core Develop `d6791cebb85cc4319e60b5f51afb12c29a0f3ce5` registers explicit attachment through the [local MCP adoption tool](https://github.com/mcpdev80/baseharbor/blob/d6791cebb85cc4319e60b5f51afb12c29a0f3ce5/cmd/baha/mcp_adoption_tools.go). The [HTTP execution inventory](https://github.com/mcpdev80/baseharbor/blob/d6791cebb85cc4319e60b5f51afb12c29a0f3ce5/cmd/baha/machine_http_operations.go) has no explicit attachment route. This is the Core prerequisite for the [two-workstation Demo acceptance](t-20261018-r27-team-proof.md).

## Scope and acceptance

- Reuse the canonical attachment resolver and the existing authenticated Core transport. Bind the request to the enrolled session's installation and the explicitly authorized Target, environment and application ID before resolving the deployment. Checkout paths and display aliases cannot authorize the request.
- Return the applied revision and canonical identity without creating a deployment, modifying the checkout or exposing private Target credentials. Preserve the existing local MCP and application authoring contracts.
- Exercise the remote transport through separate authorized sessions. Verify equal IDs and current revision and reject unauthorized, stale or foreign-installation selection without state changes.
- Keep the concurrent mutation, retry, revocation and runtime assertions in 0427-059.

## Required checks

- **Test binding** — Contract. Register focused transport, identity and authorization regressions in the existing required test set for their packages. Execute the current required Core checks on the exact candidate, including the public contract checks if discovery or the wire contract changes.

The first exact run passed both native onboarding and Observability jobs and public contracts. The CLI discovery check still requires the corrected operation description. [0428-453](t-20261214-remote-attachment-discovery-routing.md) records the exact trusted routing follow-up.

## Exact integration evidence

Core [#2040](https://github.com/mcpdev80/baseharbor/pull/2040) at corrected head `cb2865c80fb443f0f3db9dc3a8cfd14d2e8e5b68` passed the [required selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49391985790/job/152024705206), including CLI discovery, public contracts, Docker and rootless Podman Observability, and both native workstation onboarding jobs. The protected [merge](https://github.com/mcpdev80/baseharbor/commit/858ebf9f0a7432892c2fbeaeca08c22856775b72) has the tested tree `18dee172ad8233930dbd0ebb3bfa21f64a704890`. The separate team acceptance card still owns concurrent mutation, replay, revocation and isolation proof.
