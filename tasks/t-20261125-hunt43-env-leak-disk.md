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
kanban_summary: Keep Docker Compose commands bound to the explicitly selected Docker endpoint even when the application supplies no environment…
kanban_title: 0428-316 · hunt43-env-leak-disk
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: [https://github.com/mcpdev80/baseharbor/pull/1883, https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209, https://github.com/mcpdev80/baseharbor/commit/c1818faec99691c8e97a78def121d05657142aa5, https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine.go#L322-L368, https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine_test.go#L258-L300]
merge_heads: [mcpdev80/baseharbor#1883@76b289445d8d7184f6b308bcd7723827c8f51c75]
---

- [ ] t-20261125-hunt43-env-leak-disk · Bind Docker Compose to the selected engine with an empty application environment #task #release/v0-4-28 #status/planned #view/ready #area/runtime #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Prerequisites accepted**  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1883), [proof 2](https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209), [proof 3](https://github.com/mcpdev80/baseharbor/commit/c1818faec99691c8e97a78def121d05657142aa5), [proof 4](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine.go#L322-L368), [proof 5](https://github.com/mcpdev80/baseharbor/blob/c1818faec99691c8e97a78def121d05657142aa5/internal/runtime/docker_engine_test.go#L258-L300)  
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

Keep Docker Compose commands bound to the explicitly selected Docker endpoint even when the application supplies no environment overrides. This is the remaining independently mergeable Docker FUND-B edge after the existing Podman and Compose environment-filtering work.

## Scope

- In `internal/runtime/docker_engine.go`, apply selected-engine binding on the empty-application-environment path in `composeChildEnvironment`.
- Add one focused regression in `internal/runtime/docker_engine_test.go` using a selected Docker endpoint and an empty environment map. Assert that the selected `DOCKER_HOST` is retained and ambient `DOCKER_HOST` / `DOCKER_CONTEXT` cannot redirect the Compose child.
- Keep the change limited to this path and its test. Use the existing affected-Go-package selection and the existing PR Selected Checks route.

Out of scope: repeat the merged Podman FUND-A change, re-review PR #1883, redesign the ambient allowlist, alter Docker selection semantics, edit shared gate catalogs, or add a new CI framework.

## Acceptance

- The empty-map Compose child environment includes the selected endpoint and excludes ambient Docker redirection variables.
- The focused regression fails against the current `develop` implementation and passes after the fix.
- Existing affected Go package checks run through the repository's normal PR check selection; no manual CI dispatch.
- Keep Docker live-runtime qualification as a later release acceptance requirement; it does not block starting or merging this isolated unit-tested correction.

## Evidence and preserved work

Product PR #1883 is merged at PR head `76b289445d8d7184f6b308bcd7723827c8f51c75`, merge commit `36738cb61b4dd7557b91c0d3bca962b1357e3209`. Its Podman contribution and the existing Compose ambient filtering/tests remain in place. The current published `develop` revision `c1818faec99691c8e97a78def121d05657142aa5` still returns the base environment early when the application environment map is empty (`docker_engine.go`), before applying the selected engine endpoint. Existing `TestBoundDockerAllCommandPathsIgnoreChangedAmbientContext` exercises a non-empty map; the environment tests exercise `Compose{}` without a selected Docker engine. Neither covers the missing combination.

No active writer or open product PR for this card was found in the current Orca worktree inventory or GitHub PR list. The prior local candidate remains historical evidence and is not treated as authorization to reuse its branch or claim the remaining fix is complete.

The original H-V43 investigation and the merged Podman evidence are preserved at [historical investigation](../evidence/2026-11-27/w331-0428-316-hunt43envleak/hunt43-env-leak-disk.md), [product PR #1883](https://github.com/mcpdev80/baseharbor/pull/1883), and its recorded runs [46793991990](https://github.com/mcpdev80/baseharbor/actions/runs/46793991990) and [47577085763](https://github.com/mcpdev80/baseharbor/actions/runs/47577085763). Older notes about #1883 being open or containing only Podman work are superseded by the merged PR and current `develop` evidence above.
