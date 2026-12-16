---
id: t-20261216-bughunt-04281-openbao-restore-namespace
type: bug
areas: [runtime, cli]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2164", "mcpdev80/baseharbor#2165", "mcpdev80/baseharbor#2166", "mcpdev80/baseharbor#2167", "mcpdev80/baseharbor#2168", "mcpdev80/baseharbor#2169"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-40 · Verify the restored OpenBao application namespace
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49864981223", "https://github.com/mcpdev80/baseharbor/actions/runs/49864986437", "https://github.com/mcpdev80/baseharbor/actions/runs/49867438509", "https://github.com/mcpdev80/baseharbor/actions/runs/49867445829", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-openbao-restore-namespace · HF-40 · Verify the restored OpenBao application namespace #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2164](https://github.com/mcpdev80/baseharbor/pull/2164), [baseharbor#2165](https://github.com/mcpdev80/baseharbor/pull/2165), [baseharbor#2166](https://github.com/mcpdev80/baseharbor/pull/2166), [baseharbor#2167](https://github.com/mcpdev80/baseharbor/pull/2167), [baseharbor#2168](https://github.com/mcpdev80/baseharbor/pull/2168), [baseharbor#2169](https://github.com/mcpdev80/baseharbor/pull/2169)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49864981223), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49864986437), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49867438509), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49867445829), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2164](https://github.com/mcpdev80/baseharbor/pull/2164), [baseharbor#2165](https://github.com/mcpdev80/baseharbor/pull/2165), [baseharbor#2166](https://github.com/mcpdev80/baseharbor/pull/2166), [baseharbor#2167](https://github.com/mcpdev80/baseharbor/pull/2167), [baseharbor#2168](https://github.com/mcpdev80/baseharbor/pull/2168), [baseharbor#2169](https://github.com/mcpdev80/baseharbor/pull/2169)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The retained rootless Podman Demo created its encrypted application backup. The ordinary restore, with separate current consent, failed while reading back the OpenBao application namespace marker after recreation. A direct retry of the interrupted restore also reported that the partially generated application runtime environment lacked the S3 bucket binding.

## Acceptance

- Verify the exact AppRole and ACL with the scoped manager. Reuse the verified application session for its namespace marker, with bounded execution and a required readback.
- Preserve the application identity, source configuration, ownership and recovery archive across the successful native restore. Verify the recovered SQL, secrets, S3, workload storage and log history.
- Continue into scoped Full Destroy and verify that separately owned resources survive. Use protected targeted checks for the affected OpenBao and recovery paths.

## Regression

`TestEnsureApplicationScopeReusesVerifiedApplicationSession` verifies one application login, the exact role and ACL checks, the isolated write/read/delete proof and marker readback. A changed policy must prevent namespace setup.

## Native follow-up

Ordinary app up and Doctor converged the retained fixture after the failed restore. With the OpenBao scope correction, the same native restore and encrypted archive passed Doctor, immediate and post-restore provider topology, canonical route HTTP 200, SQL, S3, workload storage, secret delivery, log history, contributor evidence and recovery continuity. The local archive-based source fixture did not contain Git metadata, so its final Git-derived release receipt was unavailable. The exact hosted qualification remains required.

## Exact native acceptance

The verified OpenBao session correction restored the retained native Podman archive and passed Doctor, all data and topology checks. The final protected Docker and Podman reference journeys passed Backup/Restore and produced their normal receipts.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
