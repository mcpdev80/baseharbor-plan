---
id: t-20261126-hunt46-destroy-data-loss-vocabulary
card_number: 0428-330
card_short_title: unify destroy data-loss words
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: Use the same permanent data-loss warning in both destroy previews. The baha destroy --all and baha control-plane destroy…
kanban_title: 0428-330 · unify destroy data-loss words
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1888", "https://github.com/mcpdev80/baseharbor/actions/runs/47265456883"]
---

- [ ] t-20261126-hunt46-destroy-data-loss-vocabulary · 0428 hunt H-V46: destroy --all and control-plane destroy --delete-data use split data-loss consequence vocabulary (low) #task #release/v0-4-28 #status/planned #view/ready #kind/task
    <!-- generated:card -->
    **Prerequisites accepted**  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1888), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47265456883)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** not set  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Use the same permanent data-loss warning in both destroy previews. The `baha destroy --all` and `baha control-plane destroy --delete-data` previews each explain their own deletion and preservation boundaries to operators and JSON/MCP consumers.

## Scope

- In scope:
  - Share the permanent data-loss warning in `cmd/baha/control_plane_destroy.go` (`buildSelectedCoreDestroyPlan`, `DeleteData` branch) and `cmd/baha/runtime_destroy_impact.go` (`buildRuntimeDestroyImpact`, `--all` preview).
  - Cover the warning and the existing scope boundaries in `cmd/baha/control_plane_destroy_test.go` and `cmd/baha/runtime_destroy_impact_test.go`.
- Out of scope:
  - Changes to resource selection, deletion execution, authorization, consent validation or the JSON/MCP schema.
  - `internal/application/provider_change_consent.go`, `scripts/pr-gate-plan.py` and coverage mapping.
  - The recovery/backup volume provenance heuristic: 0428-329.
  - The never-delivered proof leak: 0428-326.

## Acceptance

- Both destructive previews use the same permanent data-loss warning, including in the effect text exposed to JSON/MCP consumers. The selected-Core preview without `--delete-data` omits that warning.
- Installation-wide destroy covers the displayed owned resources, application deployments and selected installation state and configuration. Selected-Core destroy limits volume deletion to explicitly selected canonical owned Core volumes. Preserve external application-owned data and operator-held recovery material under the existing rules. Explain that retained credentials and keys cannot recover deleted volume contents.
- Use the existing preview and consent-denial fixtures to assert warning text and scope boundaries without executing deletion.
- **Test binding (normal auto-discovery).** Run the focused `./cmd/baha` preview wording regressions in the existing PR Go CLI shards. They use local fixtures without a native runtime. Verify that the four scoped paths select the checks and record each exact test ID, fixture, check, trigger, and passing execution at the product candidate SHA. Record the results of any additional checks selected by the existing coverage.

## Dependencies and file ownership

- The four scoped source and test files already have coverage mappings. The earlier dependency on [0428-355](t-20261129-trusted-plan-additive-coverage.md) applied to the broader candidate in PR #1888. The wording-only scope has no start prerequisite on that card.

## Handoff

The card is Planned and unassigned after the wording scope correction. Record the product candidate and its exact verification evidence here when it reaches review under the normal workflow.

## Task

Hunt H-V46 finding BF-46-1 identified the split warning vocabulary at intake. The finding was rechecked against develop `384d857b5`. See the [original hunt evidence](../evidence/r28-welle6-2026-11-27/bughunt-hv46-state-lifecycle/README.md).

## Historical candidate and dependency decision

The 2026-12-01 decision tied PR #1888 to 0428-355 for trusted-plan coverage. The old PR included five source entries and two native gate mappings in the coverage catalog, as well as a task-specific planner edit slated for removal. The preserved blocker snapshot recorded head `91b56c86b22016f84f3f0f4db1dd79ea0a4a8e2a` with develop base `64a16557d2a1493a15acbb8dffb464866c2471ee`. CI reported unresolved coverage for `internal/application/provider_change_consent.go`. [Run 46668958071](https://github.com/mcpdev80/baseharbor/actions/runs/46668958071)

## Development reset disposition

[#1888](https://github.com/mcpdev80/baseharbor/pull/1888) was closed unmerged at `804c4f25ed184d820ee682b24d1fefaf3c9d9bf5`. The stale candidate failed [its exact hosted run](https://github.com/mcpdev80/baseharbor/actions/runs/47265456883). The existing Docker fixture expected the removal of operator-held recovery material, which the destroy scope preserves. The Podman check stopped before deletion. The card returns to Planned without an active candidate. The remaining work is to express the same data-loss warning in both destroy previews, with tests for the existing ownership and recovery boundaries.
