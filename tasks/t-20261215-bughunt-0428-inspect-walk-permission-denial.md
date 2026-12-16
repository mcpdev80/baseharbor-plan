---
id: t-20261215-bughunt-0428-inspect-walk-permission-denial
type: bug
areas: [cli, compose]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-ancestor-manifest-init-hijack]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2099", "mcpdev80/baseharbor#2107"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974867", "https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3"]
---

- [x] t-20261215-bughunt-0428-inspect-walk-permission-denial · HF-08 · Bounded repository inspection errors #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2099](https://github.com/mcpdev80/baseharbor/pull/2099), [baseharbor#2107](https://github.com/mcpdev80/baseharbor/pull/2107)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-ancestor-manifest-init-hijack](t-20261215-bughunt-0428-ancestor-manifest-init-hijack.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974867), [proof 2](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-ancestor-manifest-init-hijack](t-20261215-bughunt-0428-ancestor-manifest-init-hijack.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2099](https://github.com/mcpdev80/baseharbor/pull/2099), [baseharbor#2107](https://github.com/mcpdev80/baseharbor/pull/2107)  
**Source:** 
<!-- /generated:links -->

## Goal

Explicit `inspect .` and `init --quick` in HOME fail raw permission denied in rootless Docker internals, even with no ancestor manifest (report #08).

## Scope and implementation entry points

`internal/repositoryinspect/inspect.go` (`collectSnapshot`, `filepath.WalkDir`, ignored directories, depth and budget); `cmd/baha/app_inspect.go` and init error conversion.

Respect chosen root and existing scan budgets; avoid known irrelevant runtime/state trees, reject unsafe broad root or warn on intentionally skipped irrelevant subtrees. Never silently omit unreadable selected workload/source files or declare complete inspection when incomplete. Do not blanket-ignore permissions or follow symlink escapes. #02 owns ancestor resolution, #05 owns YAML-specific error.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Temp fixture with unreadable unrelated subtree and unreadable required source separately, permission test as non-root; explicit HOME-like tree with synthetic Docker internals, legitimate project dot directories, symlink escape, cancellation and scan budget. Assert bounded walk, truthful completeness, actionable human/JSON errors, no foreign mutation.
- **Test binding:** normal package discovery for `TestInspectBoundsHomeAndUnreadableSources` through the selected repository inspection package check.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. Coordinate with [t-20261215-bughunt-0428-ancestor-manifest-init-hijack](t-20261215-bughunt-0428-ancestor-manifest-init-hijack.md); no duplicate implementation.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Intake from Bug Hunt report #08, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Published v0.4.28 returned an internal error containing an absolute path for unreadable internal state under HOME. Inspection now rejects an overly broad HOME root and reports unreadable required project files with relative diagnostics. `TestInspectBoundsHomeAndUnreadableSources` passed in the [selected repository inspection package job](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974867) from inspection source changes on shared pull request [#2107](https://github.com/mcpdev80/baseharbor/pull/2107), exact head `a3b51acd73c9db6ac896f3e8be78ec859749edda`. The [same run](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159) passed both atomic connectivity gates and the required selected-check aggregate.
- Technical self-review verified that original head `9b805e648c537a45d6449e0f3574592cfcdc359c` remains an ancestor of the [protected merge](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3) and that the merged tree matches the tested tree.
