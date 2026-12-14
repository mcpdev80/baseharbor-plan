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
kanban_status: active
kanban_lane: active
priority: high
depends_on: [t-20261114-r28-perses-loki-source]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2033]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
kanban_title: 0428-445 · Match shipped Perses plugins
---

- [ ] t-20261214-perses-bundled-plugin-versions · Match shipped Perses plugins #task #release/v0-4-28 #status/active #view/active #area/runtime #kind/bug
    <!-- generated:card -->
    **Priority:** high  
    **PR:** [baseharbor#2033](https://github.com/mcpdev80/baseharbor/pull/2033)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-loki-source](t-20261114-r28-perses-loki-source.md)  
**Priority:** high  
**PRs:** [baseharbor#2033](https://github.com/mcpdev80/baseharbor/pull/2033)  
**Source:** 
<!-- /generated:links -->

## Goal and scope

Report the Prometheus and Loki datasource module versions shipped and loaded by the pinned Perses v0.55.1 image. The running image reports Prometheus `0.59.1` and Loki `0.7.1` at its authenticated plugin endpoint. The Core realization metadata and the Loki datasource descriptor should report those same versions. Keep the existing provider scope and access policy.

## Required checks and acceptance

- **Test binding** — Existing package discovery and native check. `TestPersesLokiDatasourceEmitsNativeResource` and `TestPersesLokiDatasourceGoldenFiles` run in the affected Go package checks. `TestPersesRuntimeSmokeDockerIsolated` runs through `native/docker/perses-runtime-smoke` and verifies both actual module versions over HTTPS.
- Require the selected Docker observability check and `PR Selected Checks`. Record the exact head, native job, and matching merge tree. Release runtime checks continue to cover their respective providers and engines.
