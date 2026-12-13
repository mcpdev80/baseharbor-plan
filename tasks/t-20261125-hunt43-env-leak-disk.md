---
id: t-20261125-hunt43-env-leak-disk
card_number: 0428-316
card_short_title: hunt43-env-leak-disk
type: task
areas: [runtime]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Bind Docker Compose child environments to the explicitly selected engine while preserving supported application overrides. The…
kanban_title: 0428-316 · hunt43-env-leak-disk
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/pull/1883
  - https://github.com/mcpdev80/baseharbor/actions/runs/46793991990
  - https://github.com/mcpdev80/baseharbor/actions/runs/47577085763
  - https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209
  - https://github.com/mcpdev80/baseharbor/commit/c1818faec99691c8e97a78def121d05657142aa5
  - https://github.com/mcpdev80/baseharbor/pull/2010
  - https://github.com/mcpdev80/baseharbor/commit/29099668c74b069c069d18cb1da02049ce076276
  - https://github.com/mcpdev80/baseharbor/actions/runs/49110811149
  - https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L288-L332
  - https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L385-L392
merge_heads:
  - mcpdev80/baseharbor#1883@76b289445d8d7184f6b308bcd7723827c8f51c75
  - mcpdev80/baseharbor#2010@8671f48569a6b30186ab925d70fe82f19c9302f3
---

- [x] t-20261125-hunt43-env-leak-disk · Bind Docker Compose environment to selected engine #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1883), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46793991990), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47577085763), [proof 4](https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209), [proof 5](https://github.com/mcpdev80/baseharbor/commit/c1818faec99691c8e97a78def121d05657142aa5), [proof 6](https://github.com/mcpdev80/baseharbor/pull/2010), [proof 7](https://github.com/mcpdev80/baseharbor/commit/29099668c74b069c069d18cb1da02049ce076276), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/49110811149), [proof 9](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L288-L332), [proof 10](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L385-L392)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261213-podman-quadlet-ambient-environment](t-20261213-podman-quadlet-ambient-environment.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Bind Docker Compose child environments to the explicitly selected engine while preserving supported application overrides. The completed Docker slice is accepted; the two unresolved Podman findings are tracked separately in [0428-434](t-20261213-podman-quadlet-ambient-environment.md).

## Completed scope

- In `internal/runtime/docker_engine.go`, apply selected-engine binding when the application environment map is empty.
- Preserve an explicit supported application value when the same key is already present in the filtered ambient environment.
- Add focused regressions in `internal/runtime/docker_engine_test.go` and `internal/runtime/command_env_test.go` for the empty-map selected-engine case and the ambient-key/explicit-override collision.
- Keep the merged historical PR #1883 unchanged; the completed Docker slice is the separate PR #2010.

## Acceptance evidence

- Product PR [#2010](https://github.com/mcpdev80/baseharbor/pull/2010) was reviewed and merged at exact head `8671f48569a6b30186ab925d70fe82f19c9302f3`.
- Merge commit [29099668c74b069c069d18cb1da02049ce076276](https://github.com/mcpdev80/baseharbor/commit/29099668c74b069c069d18cb1da02049ce076276) landed on `develop` at 2026-12-13T13:12:25Z, based on `c1818faec99691c8e97a78def121d05657142aa5`.
- [CI run 49110811149](https://github.com/mcpdev80/baseharbor/actions/runs/49110811149) passed all 16 executed checks, including PR Selected Checks, Affected Go packages, runtime-provider-package-tests, and the selected Docker data-capabilities runtime gate.
- An independent review approved exact head `8671f48569a6b30186ab925d70fe82f19c9302f3`.

## Remaining Podman follow-up

Two findings remain unresolved and are not accepted limitations: an ambient value collision can write the ambient value in clear text to `.env` output at `internal/providers/runtime/podman/quadlet_render.go#L288-L332`; and generated unit headers use the service key instead of the referenced ambient variable name at `internal/providers/runtime/podman/quadlet_render.go#L385-L392`. Both are linked to [0428-434](t-20261213-podman-quadlet-ambient-environment.md), which retains them as open implementation work. The Docker PR does not claim either finding is fixed.

## Preserved historical work

The original H-V43 investigation and prior runtime probes remain at [historical investigation](../evidence/2026-11-27/w331-0428-316-hunt43envleak/hunt43-env-leak-disk.md) and [run dossier](../evidence/2026-11-27/0428-316/akte.md), alongside [product PR #1883](https://github.com/mcpdev80/baseharbor/pull/1883), runs [46793991990](https://github.com/mcpdev80/baseharbor/actions/runs/46793991990) and [47577085763](https://github.com/mcpdev80/baseharbor/actions/runs/47577085763), and merge commit [36738cb61b4dd7557b91c0d3bca962b1357e3209](https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209). PR #1883 remains preserved as historical evidence and is not reopened.
