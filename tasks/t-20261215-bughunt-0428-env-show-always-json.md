---
id: t-20261215-bughunt-0428-env-show-always-json
type: bug
areas: [cli, environment]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: "mcpdev80"
priority: low
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2084", "mcpdev80/baseharbor#2102"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2102", "https://github.com/mcpdev80/baseharbor/actions/runs/49700813159", "https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576065"]
---

- [x] t-20261215-bughunt-0428-env-show-always-json · HF-06 · Environment show output contract #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/environment #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** low  
    **PR:** [baseharbor#2084](https://github.com/mcpdev80/baseharbor/pull/2084), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2102), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576065)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Owner:** mcpdev80  
**Priority:** low  
**PRs:** [baseharbor#2084](https://github.com/mcpdev80/baseharbor/pull/2084), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102)  
**Source:** 
<!-- /generated:links -->

## Goal

`env show dev`, `--plain` and `-o json` all return identical raw JSON (report #06).

## Scope and implementation entry points

`cmd/baha/env_wizard.go` (`envWizardShow` unconditional `writeJSON`, compare `envWizardNew`, `envWizardEdit` and shared output parsing).

Human/default/plain output consistent with target show; explicit JSON retains exact existing v1 schema and identity; no global format rewrite or API change. Preserve quiet/no-color semantics according to documented contract.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: CLI tests default/plain and all documented JSON aliases, schema keys unchanged, unknown env, invalid format, no-color and quiet per contract; assert stdout/stderr and exit. Inspect existing client tests for dependence on implicit JSON and document compatibility.
- **Test binding:** contract/REQUIRED-set for acceptance invariants, using the existing package equivalent. Ordinary package tests remain auto-discovered; do not create a new per-test registration system. Confirm exact binding against actual existing test inventory and update this row if the package's established route differs.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. No extra product prerequisite beyond the hotfix baseline.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Former intake card 0429-035 in PR #515; stable task ID preserved. Intake from Bug Hunt report #06, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.
- Reproduced identical default, plain and explicit JSON output on published v0.4.28 using one durable local environment identity. The focused CLI regression verifies the human output and exact v1 JSON behavior. Protected checks and integration remain pending. [Core correction](https://github.com/mcpdev80/baseharbor/pull/2084)

- 2026-12-16: Published v0.4.28 returned the same JSON for default, plain and explicit JSON output. `TestCLIEnvShowReportsIdentity` passed in the cli-3 ledger, checking the human and v1 JSON output paths. [Original selected CI](https://github.com/mcpdev80/baseharbor/actions/runs/49694319830) and [shared selected CI](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159) both passed. [Regression ledger](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576065)
- Technical self-review verified that original head `0a484ede17b480b98ee5052ca2d02e4db0f7eea3` reached the protected branch through the tested pilot head `20918d95a089f5685e48822bdc8eb7970f693889`. The [merge commit](https://github.com/mcpdev80/baseharbor/commit/38a75d15b47d49dcc171c4ab930673a394d898a9) has the same tree as the CI candidate and retains all three original heads.
