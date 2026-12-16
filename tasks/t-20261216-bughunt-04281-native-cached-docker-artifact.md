---
id: t-20261216-bughunt-04281-native-cached-docker-artifact
type: bug
areas: [runtime, testing]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2178", "mcpdev80/baseharbor#2177"]
sources: []
kanban_status: closed
kanban_lane: closed
kanban_summary: ""
kanban_title: HF-45 · Resolve cached Docker workload images with native inspect
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2177", "https://github.com/mcpdev80/baseharbor/pull/2178", "https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500", "https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016"]
---

- [x] t-20261216-bughunt-04281-native-cached-docker-artifact · HF-45 · Resolve cached Docker workload images with native inspect #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/runtime #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2178](https://github.com/mcpdev80/baseharbor/pull/2178), [baseharbor#2177](https://github.com/mcpdev80/baseharbor/pull/2177)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2177), [proof 2](https://github.com/mcpdev80/baseharbor/pull/2178), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2178](https://github.com/mcpdev80/baseharbor/pull/2178), [baseharbor#2177](https://github.com/mcpdev80/baseharbor/pull/2177)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The native Docker application start could not resolve the already cached Compose service image postgres:18-alpine. The daemon successfully inspected its immutable repository digest while the Docker CLI rejected the attempted image exists subcommand. The affected source blob is identical in develop and the hotfix.

## Acceptance

- Inspect the selected local image once with the engine's supported command and use only a verified repository digest.
- Distinguish an absent local image from a failed daemon, malformed response or conflicting digests without exposing native stderr.
- Preserve the existing registry and candidate consent boundaries. Verify the runtime path on Docker and Podman with the existing lifecycle gates.
- Record the protected integration and the native cached-image and absent-image evidence.

## Exact native acceptance

The native read-only Docker check resolved the cached PostgreSQL tag and recognized a genuinely absent test tag through the real daemon. Focused tests rejected ambiguity and preserved Docker and Podman lifecycle coverage. Both exact final stock journeys passed.

Exact Core `c8adfe7ba200e710b4e2fd0aa5a026ce5a8b5b08` and Demo `d70b0b6d2ab5164e7112a4cda15460fe18e0abc6`. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49916614609/job/153844007500) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49916659653/job/153844278016)
