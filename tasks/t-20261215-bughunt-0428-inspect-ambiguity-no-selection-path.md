---
id: t-20261215-bughunt-0428-inspect-ambiguity-no-selection-path
type: bug
areas: [cli, compose]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-devcontainer-source-selection]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2089"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974334", "https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3"]
---

- [x] t-20261215-bughunt-0428-inspect-ambiguity-no-selection-path · HF-11 · Actionable ambiguous source selection #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2089](https://github.com/mcpdev80/baseharbor/pull/2089)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974334), [proof 2](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-devcontainer-source-selection](t-20261215-bughunt-0428-devcontainer-source-selection.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2089](https://github.com/mcpdev80/baseharbor/pull/2089)  
**Source:** 
<!-- /generated:links -->

## Goal

Two equally viable Compose files -> explicit selection required, but inspect has no selector or next command; unknown option misreported as two paths (report #11).

## Scope and implementation entry points

`cmd/baha/app_inspect.go` (`parseAppInspectArgs`, `printRepositoryInspection`), `internal/repositoryinspect/workload_source.go` (`ResolveWorkloadSource`), existing `app setup init --workload-source KIND:PATH` parser and selection path.

Keep inspect read-only and noninteractive; no new wizard/guessing. Provide exact existing valid selection command with candidate path; unknown flags get correct usage error. Preserve structured candidate list/status and JSON compatibility; #09 owns fixture candidate filtering; #01 owns fresh local adoption. Verify explicit init selection is functional before claiming resolution.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Two viable root files (compose.yaml/docker-compose.yml), no implicit choice or mutation, correct next command in human output and compatible JSON candidate evidence, unknown --workload-source on inspect classified as option, explicit init selects exactly requested source and rejects unknown/foreign source; production dominance remains unchanged.
- **Test binding:** normal package discovery for `TestAppInspectGuidesExplicitWorkloadSelection` through the selected Go CLI shard 0 check.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. Coordinate with [t-20261215-bughunt-0428-devcontainer-source-selection](t-20261215-bughunt-0428-devcontainer-source-selection.md); no duplicate implementation.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Intake from Bug Hunt report #11, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Focused CLI tests passed for the exact explicit source selection, shell-safe quoting and actionable option handling. The product PR awaits protected runtime checks.

- 2026-12-16: Published v0.4.28 gave no supported selection action for ambiguous root Compose files and treated an unsupported option as another path. The corrected CLI gives shell-quoted explicit init commands and rejects the unsupported option. `TestAppInspectGuidesExplicitWorkloadSelection` passed in the [selected Go CLI shard 0 job](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974334) from inspection source changes on shared pull request [#2107](https://github.com/mcpdev80/baseharbor/pull/2107), exact head `a3b51acd73c9db6ac896f3e8be78ec859749edda`. The [same run](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159) passed both atomic connectivity gates and the required selected-check aggregate.
- Technical self-review verified that original head `ef81ed23cb3ffea66c78a632e68881ee4495af2a` remains an ancestor of the [protected merge](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3) and that the merged tree matches the tested tree.
