---
id: t-20261216-bughunt-04281-development-route-deadline
type: bug
areas: [core, runtime, demo]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: mcpdev80
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2147", "mcpdev80/baseharbor#2145"]
sources: []
kanban_status: active
kanban_lane: active
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49760180610/job/153293007566", "https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274", "https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479"]
---

- [ ] t-20261216-bughunt-04281-development-route-deadline · HF-28 · Bound individual development gateway route attempts #task #release/v0-4-28-1 #status/active #view/active #area/core #area/demo #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2147](https://github.com/mcpdev80/baseharbor/pull/2147), [baseharbor#2145](https://github.com/mcpdev80/baseharbor/pull/2145)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49760180610/job/153293007566), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2147](https://github.com/mcpdev80/baseharbor/pull/2147), [baseharbor#2145](https://github.com/mcpdev80/baseharbor/pull/2145)  
**Source:** 
<!-- /generated:links -->

## Reproduction

The exact native Docker stock journey verified the managed first owner, Config Matrix, Guided consent, and Keycloak metrics ingestion. During reconciliation of the canonical development routes, the first sorted Keycloak admin request reached the entire verification deadline. The shared context then rejected all other configured routes immediately, including the workload. Guided reported an error and blocked subsequent groups.

The development gateway verifier starts a 15-second sweep over every registered route. Each verified HTTPS request currently receives the full remaining sweep budget.

## Acceptance

- Reproduce a pending admin HTTPS request that consumes the sweep and prevents verification of a second reachable route.
- Bound individual probe attempts and keep the aggregate deadline, route coverage, CA verification, port binding and redirect authority checks.
- Verify that a transient stall can recover and that persistent failed routes still fail verification. Record the focused Go test and existing runtime owners.
- Confirm affected native gateway phases and forward-port the correction to develop.

## Implementation and test binding

- An in-process verified TLS fixture reproduced the original starvation. The pending admin request used the entire seven-second test context, and the reachable workload server received no request. The fix gives each canonical and direct-IP request four seconds within the existing sweep. The regression verifies progress on the second route during the stall, successful retry of the transient admin request, and failure when the admin endpoint stays unresponsive. The `internal/devgateway` package passed in 9.051 seconds.
- The durable routing policy selects the existing Docker and Podman atomic Identity gates for gateway verification changes. Both policy PRs passed and merged. The develop product candidate exercises those gates and the affected Go package. [Hotfix policy](https://github.com/mcpdev80/baseharbor/pull/2137) · [Develop policy](https://github.com/mcpdev80/baseharbor/pull/2138) · [Develop fix](https://github.com/mcpdev80/baseharbor/pull/2139)
- Protected hotfix [#2141](https://github.com/mcpdev80/baseharbor/pull/2141) and develop [#2139](https://github.com/mcpdev80/baseharbor/pull/2139) passed the affected Go and both atomic Identity checks. Release merge `336dc6499b0fd438fc4079d29ebaa92fbcae84b3` and develop merge `cf2d2ed8e310513da76dbd9191a949e1a06abc59` preserve the tested trees and share the same implementation. The full stock journeys on the protected hotfix and Demo pin cover the Guided canonical gateway path that first stalled. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49765595229) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49765221836) · [Docker stock](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017) · [Podman stock](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034)

Both exact stock jobs reached successful Keycloak metrics ingestion and then failed the gateway sweep. The extended TLS regression now reproduces two simultaneous stalls, which still exhausted the sequential sweep. The follow-up bounds parallel checks and retries only routes that have yet to pass, retaining the 15-second sweep and the four-second request limit. The local package is green and the shared candidate retains the existing native Identity checks. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49770355351/job/153327368093) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49770402761/job/153327503418) · [Develop fix](https://github.com/mcpdev80/baseharbor/pull/2145)

## Shared candidate

The shared candidate limits each route attempt, checks up to four routes concurrently within the existing overall deadline, and retries only outstanding routes. The retained regression stalls two routes and verifies that the ready workload and both independent TLS identity routes are still covered. Both complete native journeys use the exact candidate before integration. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830)

The first complete reruns narrowed the failure to `metrics.baha.localhost`: both Docker and Podman successfully ingested metrics, then failed to reach the Prometheus browser route. The continuation of the shared stock lifecycle was blocked on each engine. A focused reproduction keeps the actual native Guided workload and captures the development gateway's upstream network and HTTP evidence before owned teardown. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479)

The bounded concurrent verification improvement passed required checks and merged to both branches. The reproducible Prometheus browser-route timeout still blocks Guided and keeps HF-28 active. [Hotfix merge](https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e) · [Hotfix required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821) · [Develop merge](https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013) · [Develop required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303)
