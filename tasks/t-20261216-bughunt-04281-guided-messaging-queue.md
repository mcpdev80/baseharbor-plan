---
id: t-20261216-bughunt-04281-guided-messaging-queue
type: bug
areas: [ci, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#205"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49728478006/job/153188717986", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49730439125", "https://github.com/mcpdev80/baseharbor-demo/commit/4650d2b285a4372b7780634b6a5c08d9261bb75d", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-guided-messaging-queue · HF-20 · Drive the Guided queue prompt when no instance is detected #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #area/demo #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor-demo#205](https://github.com/mcpdev80/baseharbor-demo/pull/205)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49728478006/job/153188717986), [proof 2](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49730439125), [proof 3](https://github.com/mcpdev80/baseharbor-demo/commit/4650d2b285a4372b7780634b6a5c08d9261bb75d), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor-demo#205](https://github.com/mcpdev80/baseharbor-demo/pull/205)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The corrected exact Podman stock run passed managed enrollment and Config Matrix. Guided rebuilt Core, enrolled its first managed owner again, and selected all thirteen capabilities. With no existing queue detected the CLI displayed `Messaging queue instances (comma-separated):`. The PTY driver required a bracketed suggestion, never replied, and exceeded its 120-second output deadline.

## Acceptance

- Respond with the conventional `default` fixture instance when no suggestion is present. Accept the actual detected instance when Core displays a suggestion.
- Exercise both prompt forms through the production Guided PTY matcher. Keep the existing required consent and runtime assertions.
- Verify the affected full Guided path with real managed authentication. Record the exact Demo pin and native witnesses.

## Evidence

The existing production PTY matcher reproduces the no-suggestion timeout. Both forms pass after the change. Protected Demo CI passed and the tested tree merged. A separate clean Docker VM fixture enrolled a real managed operator, drove the actual stock full-capability Guided initialization with the corrected driver and verified the resulting manifest before destroying its owned Target. The next stock Podman run will exercise the correction on the pinned release pair.

## Exact native acceptance

The exact production Guided reference group passed on Docker and Podman with the pinned fixture. The existing focused PTY regression verifies both the detected instance and the no-suggestion prompt before exact consent.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
