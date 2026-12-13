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
kanban_status: planned
kanban_lane: ready
kanban_summary: Keep Docker Compose child environments fail-closed while applying the explicitly selected engine and preserving supported…
kanban_title: 0428-316 · hunt43-env-leak-disk
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: [https://github.com/mcpdev80/baseharbor/pull/1883, https://github.com/mcpdev80/baseharbor/actions/runs/46793991990, https://github.com/mcpdev80/baseharbor/actions/runs/47577085763, https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209, https://github.com/mcpdev80/baseharbor/commit/c1818faec99691c8e97a78def121d05657142aa5, https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine.go#L332-L368, https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/command_env_test.go#L74-L92, https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine_test.go#L258-L300, https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L288-L332, https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L385-L392]
merge_heads: [mcpdev80/baseharbor#1883@76b289445d8d7184f6b308bcd7723827c8f51c75]
---

- [ ] t-20261125-hunt43-env-leak-disk · Bind Docker Compose environment to selected engine #task #release/v0-4-28 #status/planned #view/ready #area/runtime #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Prerequisites accepted**  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1883), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46793991990), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47577085763), [proof 4](https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209), [proof 5](https://github.com/mcpdev80/baseharbor/commit/c1818faec99691c8e97a78def121d05657142aa5), [proof 6](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine.go#L332-L368), [proof 7](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/command_env_test.go#L74-L92), [proof 8](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine_test.go#L258-L300), [proof 9](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L288-L332), [proof 10](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/providers/runtime/podman/quadlet_render.go#L385-L392)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Keep Docker Compose child environments fail-closed while applying the explicitly selected engine and preserving supported application overrides. This is the remaining independently mergeable Docker FUND-B work after the existing environment-filtering implementation.

## Scope

- In `internal/runtime/docker_engine.go`, apply selected-engine binding on the empty-application-environment path in `composeChildEnvironment`.
- Preserve an explicit supported application value when the same key is already present in the filtered ambient environment; the current `seen` handling skips both values when they collide.
- Add focused regressions in `internal/runtime/docker_engine_test.go` and `internal/runtime/command_env_test.go` for the empty-map selected-engine case and the ambient-key/explicit-override collision.
- Keep the change limited to these two Docker environment cases and their tests. Use the existing affected-Go-package selection and PR Selected Checks route.

Out of scope: repeat or reopen merged product PR #1883, redesign the ambient allowlist, alter Docker selection semantics, edit shared gate catalogs, or add a new CI framework.

## Acceptance

- The empty-map Compose child environment includes the selected endpoint and excludes ambient Docker redirection variables.
- When a documented key is present both in ambient `base` and the explicit application map, the explicit application value is retained and replaces the ambient value.
- Focused regressions for both cases fail against the current `develop` implementation and pass after the fix.
- Existing affected Go package checks run through the repository's normal PR check selection; no manual CI dispatch.
- Keep Docker live-runtime qualification as a later release acceptance requirement; it does not block starting or merging this isolated unit-tested correction.

## Evidence and preserved work

Product PR #1883 is merged at PR head `76b289445d8d7184f6b308bcd7723827c8f51c75`, merge commit `36738cb61b4dd7557b91c0d3bca962b1357e3209`. This Docker-only follow-up does not reopen it. The current published `develop` revision `c1818faec99691c8e97a78def121d05657142aa5` still returns the base environment early when the application environment map is empty (`docker_engine.go`), before applying the selected engine endpoint. Its merge loop also skips an explicit value when the same key is already in `base` (`docker_engine.go`); `TestComposeChildEnvironmentOverrideWinsOverAmbient` does not cover that collision because the key is not set ambient.

The earlier independent review also recorded two Podman concerns in `internal/providers/runtime/podman/quadlet_render.go`: a value collision may write the ambient value in clear text to `.env`, and a generated unit header may use the service key instead of the referenced ambient name. They remain preserved as unresolved findings and are not claimed fixed by this Docker remainder. The broader two-runtime finding must not be considered accepted until a separate Plan disposition records either a linked follow-up or an approved limitation. This Docker-only work makes no Podman change and does not reopen #1883.

No open product PR is currently assigned to the remaining Docker edge. The earlier local candidate is historical evidence only and does not authorize reusing its branch or claiming the remaining fix is complete.

The original H-V43 investigation and prior runtime probes are preserved at [historical investigation](../evidence/2026-11-27/w331-0428-316-hunt43envleak/hunt43-env-leak-disk.md) and [run dossier](../evidence/2026-11-27/0428-316/akte.md), alongside [product PR #1883](https://github.com/mcpdev80/baseharbor/pull/1883) and its recorded runs [46793991990](https://github.com/mcpdev80/baseharbor/actions/runs/46793991990) and [47577085763](https://github.com/mcpdev80/baseharbor/actions/runs/47577085763). Older notes about #1883 being open or containing only Podman work are superseded by the merged PR and current `develop` evidence above.
