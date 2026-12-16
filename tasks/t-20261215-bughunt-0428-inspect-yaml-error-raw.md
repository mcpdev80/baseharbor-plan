---
id: t-20261215-bughunt-0428-inspect-yaml-error-raw
type: bug
areas: [cli, compose]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: low
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2097", "mcpdev80/baseharbor#2107"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974382", "https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3"]
---

- [x] t-20261215-bughunt-0428-inspect-yaml-error-raw · HF-05 · Structured Compose YAML errors #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/compose #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** low  
    **PR:** [baseharbor#2097](https://github.com/mcpdev80/baseharbor/pull/2097), [baseharbor#2107](https://github.com/mcpdev80/baseharbor/pull/2107)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974382), [proof 2](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** unassigned  
**Priority:** low  
**PRs:** [baseharbor#2097](https://github.com/mcpdev80/baseharbor/pull/2097), [baseharbor#2107](https://github.com/mcpdev80/baseharbor/pull/2107)  
**Source:** 
<!-- /generated:links -->

## Goal

Malformed YAML indentation produces raw decode error with parser line 1 although defect is around line 4; exit 2 (report #05).

## Scope and implementation entry points

`cmd/baha/app_inspect.go` (`appInspectCommand`), `internal/repositoryinspect/workload_source.go` (`composeWorkloadSourceAdapter.Resolve`), `compose_detection.go` (`detectComposeServices`), existing CLI/machine error conversion.

Return standard structured error with affected relative file, actionable validation instruction and correct class. Preserve parser cause for verbose; only report reliable source location, do not invent line numbers. No custom YAML parser. Keep JSON envelope and sensitive-data redaction.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Malformed indentation fixture, invalid syntax and invalid structure, valid Compose, included-file failure and missing file. Assert human/JSON error contract, stable documented exit, filename/next step, truthful parser position and no sensitive values.
- **Test binding:** normal package discovery for `TestAppInspectMalformedComposeHasActionableError` through the selected Go CLI shard 1 check.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. No extra product prerequisite beyond the hotfix baseline.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Former intake card 0429-034 in PR #515; stable task ID preserved. Intake from Bug Hunt report #05, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Published v0.4.28 returned an internal error and a misleading parser line for malformed selected YAML. The corrected CLI reports the relative file and validation instructions while redacting sensitive data. `TestAppInspectMalformedComposeHasActionableError` passed in the [selected Go CLI shard 1 job](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159/job/153136974382) from inspection source changes on shared pull request [#2107](https://github.com/mcpdev80/baseharbor/pull/2107), exact head `a3b51acd73c9db6ac896f3e8be78ec859749edda`. The [same run](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159) passed both atomic connectivity gates and the required selected-check aggregate.
- Technical self-review verified that original head `143c22f0e8ea815cbf63fb783fab6b159ecb0a0f` remains an ancestor of the [protected merge](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3) and that the merged tree matches the tested tree.
