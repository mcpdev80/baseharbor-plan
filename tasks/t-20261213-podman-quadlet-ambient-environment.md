---
id: t-20261213-podman-quadlet-ambient-environment
card_number: "0428-434"
card_short_title: "Podman Quadlet env fixes"
type: task
areas: [runtime]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Prevent ambient environment values from being written as clear text to generated Podman .env output, and preserve the referenced…"
kanban_title: 0428-434 · Podman Quadlet env fixes
priority: high
depends_on: [t-20261125-hunt43-env-leak-disk]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#2013]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence:
  - https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L288-L332
  - https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L385-L392
  - https://github.com/mcpdev80/baseharbor/pull/2013
  - https://github.com/mcpdev80/baseharbor/commit/dd19c7c05628b04ce2a335a2be53f55ec96cfb31
  - https://github.com/mcpdev80/baseharbor/commit/4a0b85fbfcc27014275c48a0a9ca171b834c7d60
  - https://github.com/mcpdev80/baseharbor/actions/runs/49153384378
merge_heads: [mcpdev80/baseharbor#2013@dd19c7c05628b04ce2a335a2be53f55ec96cfb31]
---

- [x] t-20261213-podman-quadlet-ambient-environment · Protect ambient values in Podman Quadlet output #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/runtime #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2013](https://github.com/mcpdev80/baseharbor/pull/2013)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L288-L332), [proof 2](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L385-L392), [proof 3](https://github.com/mcpdev80/baseharbor/pull/2013), [proof 4](https://github.com/mcpdev80/baseharbor/commit/dd19c7c05628b04ce2a335a2be53f55ec96cfb31), [proof 5](https://github.com/mcpdev80/baseharbor/commit/4a0b85fbfcc27014275c48a0a9ca171b834c7d60), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49153384378)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt43-env-leak-disk](t-20261125-hunt43-env-leak-disk.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2013](https://github.com/mcpdev80/baseharbor/pull/2013)  
**Source:** 
<!-- /generated:links -->

## Goal

Prevent ambient environment values from being written as clear text to generated Podman `.env` output, and preserve the referenced ambient variable name in generated Quadlet unit headers.

## Scope

- In scope: `internal/providers/runtime/podman/quadlet_render.go` at the ambient collision handling and service unit header generation paths; focused regressions in the Podman runtime package.
- Add one regression proving a colliding ambient value is not emitted in clear text in `.env` output.
- Add one regression proving the generated unit header names the referenced ambient variable rather than the service key.
- Out of scope: Docker Compose behavior completed by PR #2010; changes to merged PR #1883; unrelated Podman rendering or runtime behavior; CI framework changes.

## Acceptance

- When two or more ambient variables contain the same value, generated `.env` output does not serialize that shared value in clear text; it preserves only unambiguous supported references or fails closed on an ambiguous mapping.
- A generated unit header contains the referenced ambient variable name, not the service key.
- Focused regression tests cover both findings at the affected renderer paths and pass in the existing Podman runtime Go package test route.
- The affected package is selected by the normal PR check planner; rootless Podman/Quadlet evidence is recorded at release acceptance when required by the existing gate mapping.
- Public status and evidence link the exact implementation PR, source revision, selected checks and any required runtime evidence; no new CI framework is introduced.

## Dependencies and scope

- Product predecessor: 0428-316 closes the completed Docker slice and links this unresolved Podman follow-up.
- Preserve the two findings as open implementation work until both acceptance criteria are met; do not classify either as an accepted limitation.

## First action

Inspect the current `develop` implementations at both cited renderer paths and add the two focused Podman package regressions before changing rendering behavior.

## Integration evidence

Product PR [#2013](https://github.com/mcpdev80/baseharbor/pull/2013) was independently approved at exact head `dd19c7c05628b04ce2a335a2be53f55ec96cfb31` and merged into `develop` at merge commit [4a0b85fbfcc27014275c48a0a9ca171b834c7d60](https://github.com/mcpdev80/baseharbor/commit/4a0b85fbfcc27014275c48a0a9ca171b834c7d60) on 2026-12-13T20:04:56Z. The [exact-head workflow run](https://github.com/mcpdev80/baseharbor/actions/runs/49153384378) passed `PR Selected Checks`, `PR · Affected Go packages`, `PR · Validation · runtime-provider-package-tests`, and the selected Podman lifecycle execution. Both acceptance findings above are integrated.

## Source evidence

- At `internal/providers/runtime/podman/quadlet_render.go#L288-L332`, an ambient value collision can write the ambient value in clear text to `.env` output.
- At `internal/providers/runtime/podman/quadlet_render.go#L385-L392`, the generated unit header uses the service key instead of the referenced ambient variable name.
- Docker-only work is recorded in [PR #2010](https://github.com/mcpdev80/baseharbor/pull/2010); it does not resolve either Podman finding.
