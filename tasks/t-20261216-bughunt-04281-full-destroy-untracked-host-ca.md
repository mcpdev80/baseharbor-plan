---
id: t-20261216-bughunt-04281-full-destroy-untracked-host-ca
type: bug
areas: [runtime, testing]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-demo#217"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-41 · Verify untracked host trust after full destroy
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-full-destroy-untracked-host-ca · HF-41 · Verify untracked host trust after full destroy #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor-demo#217](https://github.com/mcpdev80/baseharbor-demo/pull/217)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor-demo#217](https://github.com/mcpdev80/baseharbor-demo/pull/217)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The retained Podman installation returned a successful whole-installation destroy, removed the target, application and isolated XDG state, and preserved an untracked host CA. Demo rejected that legitimate structured receipt before checking the final runtime inventory.

## Acceptance

- Allow only the preserved, target-independent untracked host CA result with one of Core's canonical host trust paths and the explicit lack-of-ownership reason.
- Verify that reported anchors still exist. Continue requiring complete owned cleanup and rejecting unknown preservation, failed cleanup and scoped residue.
- Exercise the exact receipt check against valid anchors and invalid preservation records. Replay the failed verification on the original native receipt and confirm the foreign fixture survives.

## Native follow-up

The corrected assertion accepted the original native receipt and verified the host CA still existed, both XDG roots were absent and no owned runtime residue remained. A distinct fixture receipt verified the foreign container and volume were still present before the fixture removed them separately. The temporary Podman journal mapping was restored and Podman inventory was empty.

## Exact native acceptance

The corrected verifier accepted the native Podman destroy receipt with the external host CA preserved. It also checked the exact Target cleanup and confirmed the independent foreign fixture survived before separate removal. The final protected reference journeys passed their full destroy and cleanup checks.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
