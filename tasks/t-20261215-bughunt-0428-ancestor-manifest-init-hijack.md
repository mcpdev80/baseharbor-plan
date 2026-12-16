---
id: t-20261215-bughunt-0428-ancestor-manifest-init-hijack
type: bug
areas: [cli, compose]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: []
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/pull/518", "https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990708"]
---

- [x] t-20261215-bughunt-0428-ancestor-manifest-init-hijack · HF-02 · Repository boundary isolation #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/pull/518), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990708)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Required by:** [t-20261215-bughunt-0428-inspect-walk-permission-denial](t-20261215-bughunt-0428-inspect-walk-permission-denial.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

A foreign ancestor baseharbor.yaml captures nested project init; --quick reports unknown option, --yes scans HOME and hits Docker permissions. Moving ancestor manifest removes symptom (report #02).

## Scope and implementation entry points

`cmd/baha/app_input_resolver.go` (`currentRepositoryManifest` is cwd-only on tested source, so do not blame it blindly), `app_runtime_init.go` (`parseRepositoryInitOptions`), downstream `resolveApplication` / project detection and manifest root selection; `internal/repositoryinspect/inspect.go`. Trace root selection before and after wrappers, including global argument routing.

Explicit adoption must stay inside chosen project/Git boundary; preserve valid existing project/monorepo semantics and explicit source selection. Never read or mutate foreign manifest/runtime state, never silently fall back to HOME. Keep quick option handling consistent. Permission policy belongs to #08; do not hide wrong root via ignored errors.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Temp parent with foreign manifest and nested Git repo with Compose, no own manifest: both --quick and --yes operate only on nested project; snapshot ancestor and assert untouched; guard traversal outside project. Existing own manifest quick is idempotent, legitimate nested project/worktree and symlink boundary cases, explicit path and JSON/plain parity. Confirm actual CLI wrapper path, not helper-only tests.
- **Test binding:** contract/REQUIRED-set for acceptance invariants, using the existing package equivalent. Ordinary package tests remain auto-discovered; do not create a new per-test registration system. Confirm exact binding against actual existing test inventory and update this row if the package's established route differs.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. No extra product prerequisite beyond the hotfix baseline.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Former intake card 0428-462 in PR #515; stable task ID preserved. Intake from Bug Hunt report #02, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Native Docker comparison with a real verified operator and authoritative membership on published v0.4.28 `1e50fd9e560758daa01632b22583ebf7b77e130c` and candidate `77a2d20eaad873f84d8afe87570067f6376f904b`: `--quick` exits zero and writes the nested Git repository manifest with and without a valid ancestor. The ancestor remains byte-identical. `--yes` alone yields the same deterministic-selection usage error in both cases. Combining `--yes` with explicit source/component yields the same unsupported-option error in both cases. The reported ancestor capture did not reproduce in this fixture.

- On 2026-12-16, technical self-review confirmed that the relevant resolver sources match between the reported develop revision and the published v0.4.28 source. In the actual released CLI comparison, a valid ancestor manifest did not change quick initialization, deterministic argument handling or the nested repository boundary. The unchanged `TestCurrentRepositoryManifestIgnoresAncestorApplication` passed through normal discovery in the [exact integration CLI shard](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457/job/153141990708). The investigation is complete with no reproduced v0.4.28 defect and no source change. Any new reproducible variant goes to normal intake.
