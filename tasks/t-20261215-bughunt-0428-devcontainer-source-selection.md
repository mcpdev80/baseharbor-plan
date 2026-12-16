---
id: t-20261215-bughunt-0428-devcontainer-source-selection
type: bug
areas: [cli, compose]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2100", "mcpdev80/baseharbor#2107"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974867", "https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3"]
---

- [x] t-20261215-bughunt-0428-devcontainer-source-selection · HF-09 · Exclude devcontainer auto-selection #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2100](https://github.com/mcpdev80/baseharbor/pull/2100), [baseharbor#2107](https://github.com/mcpdev80/baseharbor/pull/2107)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974867), [proof 2](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Required by:** [t-20261215-bughunt-0428-inspect-ambiguity-no-selection-path](t-20261215-bughunt-0428-inspect-ambiguity-no-selection-path.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2100](https://github.com/mcpdev80/baseharbor/pull/2100), [baseharbor#2107](https://github.com/mcpdev80/baseharbor/pull/2107)  
**Source:** 
<!-- /generated:links -->

## Goal

Miniflux repo reports `.devcontainer/docker-compose.yml` as single_candidate while contrib/docker-compose/{basic,caddy,traefik}.yml are generic config (report #09).

## Scope and implementation entry points

`internal/repositoryinspect/workload_source.go` (`composeWorkloadSourceAdapter.Detect`, `ResolveWorkloadSource`, `selectWorkloadSource`, `workloadSourceCandidateScore`); `workload_source_compose_quadlet.go` (`isComposeSourceFile`), `inspect.go` artifact projection.

Do not auto-select devcontainer fixtures as deployable source; preserve explicit supported selection if intentional and validated. Reuse existing explicit source resolver for nonstandard names where supported; otherwise show honest no-source/actionable instruction, no broad new filename/content heuristics or artifact-output redesign in hotfix. Do not infer deployment exposure from devcontainer.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Fixture devcontainer-only, root production Compose plus devcontainer, nonstandard files, explicit selection and invalid/foreign path; assert no automatic fixture exposure/managed DB classification, normal root Compose unchanged, deterministic plain/JSON. Reproduce pinned Miniflux commit f01cb4e4ddf2e9515f83aae745b2bd466d9544ef where available; no external clone needed for unit tests.
- **Test binding:** normal package discovery for `TestInspectRequiresExplicitDevcontainerComposeSelection` through the selected repository inspection package check.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. No extra product prerequisite beyond the hotfix baseline.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Intake from Bug Hunt report #09, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Published v0.4.28 automatically selected devcontainer-only Compose. Repository inspection now requires explicit selection and preserves automatic selection of root production Compose. `TestInspectRequiresExplicitDevcontainerComposeSelection` passed in the [selected repository inspection package job](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974867) from inspection source changes on shared pull request [#2107](https://github.com/mcpdev80/baseharbor/pull/2107), exact head `a3b51acd73c9db6ac896f3e8be78ec859749edda`. The [same run](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159) passed both atomic connectivity gates and the required selected-check aggregate.
- Technical self-review verified that original head `aac3bd9a4e9276288479a7787e2b9d6b5aec13ea` remains an ancestor of the [protected merge](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3) and that the merged tree matches the tested tree.
