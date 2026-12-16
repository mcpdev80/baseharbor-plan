---
id: t-20261216-bughunt-04281-noninteractive-operator-boundary
type: bug
areas: [access, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2121", "mcpdev80/baseharbor#2122"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49728432516/job/153188569911", "https://github.com/mcpdev80/baseharbor/actions/runs/49732745642", "https://github.com/mcpdev80/baseharbor/actions/runs/49732935633"]
---

- [x] t-20261216-bughunt-04281-noninteractive-operator-boundary · HF-22 · Fail promptly when noninteractive managed operations need a login #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2121](https://github.com/mcpdev80/baseharbor/pull/2121), [baseharbor#2122](https://github.com/mcpdev80/baseharbor/pull/2122)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49728432516/job/153188569911), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49732745642), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49732935633)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2121](https://github.com/mcpdev80/baseharbor/pull/2121), [baseharbor#2122](https://github.com/mcpdev80/baseharbor/pull/2122)  
**Source:** 
<!-- /generated:links -->

## Reproduction

After browser reauthentication failed in the exact Docker stock journey, the fixture invoked JSON installation destroy and reached its 900-second timeout. The command set noninteractive output mode, but the shared authentication boundary kept the interactive login context for an already configured provider. A reachable test issuer and missing session reproduce the waiting behavior through the actual JSON destroy command.

## Acceptance

- Return the structured authentication error promptly without opening browser login for noninteractive invocations. Preserve actual authenticated sessions and the explicit interactive login path.
- Verify that denied cleanup preserves Target ownership and configuration. Run the existing CLI and selected hosted checks and forward the product change to develop.

## Evidence

The local JSON destroy regression hit its context deadline before the fix. After the fix it passed in 0.07 seconds. The configured Target was retained. Existing missing-configuration parity and verified-session command tests also passed.

Protected hotfix and develop checks passed on the reviewed source trees, including CLI regressions and affected native gates. The protected release merge is `b41eaf3b2e13699f41cb84c90154b08cb5452a31` and the develop forward-port is `7dcaff51530745e969461976be575cfe0858ba60`. Technical self-review confirmed the valid-session and explicit login paths are preserved. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49732745642) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49732935633)
