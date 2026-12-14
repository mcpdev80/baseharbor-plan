---
id: t-20261214-perses-bundled-plugin-versions
card_number: "0428-445"
card_short_title: Match shipped Perses plugins
type: bug
areas: [runtime]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
priority: high
depends_on: [t-20261114-r28-perses-loki-source]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2033]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#2033@eb31816bc8ad5d8f981ae5ece0214f79ce8857d1"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151971814685", "https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151972780627", "https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151980016594", "https://github.com/mcpdev80/baseharbor/commit/28857ea19ebc1010dfb8da26358351b9b5dffab9"]
kanban_title: 0428-445 · Match shipped Perses plugins
---

- [x] t-20261214-perses-bundled-plugin-versions · Match shipped Perses plugins #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2033](https://github.com/mcpdev80/baseharbor/pull/2033)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151971814685), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151972780627), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151980016594), [proof 4](https://github.com/mcpdev80/baseharbor/commit/28857ea19ebc1010dfb8da26358351b9b5dffab9)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-loki-source](t-20261114-r28-perses-loki-source.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2033](https://github.com/mcpdev80/baseharbor/pull/2033)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Report the Prometheus and Loki datasource module versions shipped and loaded by the pinned Perses v0.55.1 image. The running image reports Prometheus `0.59.1` and Loki `0.7.1` at its authenticated plugin endpoint. The Core realization metadata and the Loki datasource descriptor should report those same versions. Keep the existing provider scope and access policy.

## Required checks and acceptance

- **Test binding** — Existing package discovery and native check. `TestPersesLokiDatasourceEmitsNativeResource` and `TestPersesLokiDatasourceGoldenFiles` run in the affected Go package checks. `TestPersesRuntimeSmokeDockerIsolated` runs through `native/docker/perses-runtime-smoke` and verifies both actual module versions over HTTPS.
- Require the selected Docker observability check and `PR Selected Checks`. Record the exact head, native job, and matching merge tree. Release runtime checks continue to cover their respective providers and engines.

## Exact integration evidence

Core PR [#2033](https://github.com/mcpdev80/baseharbor/pull/2033) at head `eb31816bc8ad5d8f981ae5ece0214f79ce8857d1` passed [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151980016594). The [native Docker job](https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151971814685) executed `TestPersesRuntimeSmokeDockerIsolated` against the pinned image and verified both loaded module versions. The selected [Docker Observability fixture](https://github.com/mcpdev80/baseharbor/actions/runs/49378819337/job/151972780627) passed.

The protected [merge](https://github.com/mcpdev80/baseharbor/commit/28857ea19ebc1010dfb8da26358351b9b5dffab9) has the tested tree `e2f37429e36cd43c4bd0a2c8f3c6f15aa381ab42`.
