---
id: t-20261215-bughunt-0428-app-setup-new-error-paths
type: bug
areas: [cli, wizard]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-fresh-host-auth-deadend]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2088", "mcpdev80/baseharbor#2102"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2102", "https://github.com/mcpdev80/baseharbor/actions/runs/49700813159", "https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576058"]
---

- [x] t-20261215-bughunt-0428-app-setup-new-error-paths · HF-10 · Scaffold profile and error contract #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/cli #area/wizard #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#2088](https://github.com/mcpdev80/baseharbor/pull/2088), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2102), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576058)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#2088](https://github.com/mcpdev80/baseharbor/pull/2088), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102)  
**Source:** 
<!-- /generated:links -->

## Goal

`app setup new --stack go` prints generated/go; `--stack-profile generated/go` rejected while go works. Unknown profile and nonempty directory raw errors; stack list gated (report #10).

## Scope and implementation entry points

`cmd/baha/app_new.go`, `developmentAdapterID`, profile/catalog resolution through `cmd/baha/stack.go` (`stackCatalog`, `stackListCommand`) and existing development profile registry; inspect success renderer and scaffold metadata separately.

Emit accepted reusable profile selector or support existing canonical ID without identity migration; preserve stored metadata and no overwrite of nonempty directory. Structured error/next for unknown profile, invalid stack and nonempty directory; explicit --directory policy stays, clarify message if required. #01 owns non-sensitive built-in stack discovery, #07 owns generic auth error.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Round-trip emitted selector with generated Go scaffold, existing/custom profile if supported, invalid stack/profile, nonempty directory snapshot, missing --directory, PTY/noninteractive, JSON/plain; validate existing scaffold metadata unchanged and no file writes on failures. Use temp fixtures, no real runtime needed.
- **Test binding:** contract/REQUIRED-set for acceptance invariants, using the existing package equivalent. Ordinary package tests remain auto-discovered; do not create a new per-test registration system. Confirm exact binding against actual existing test inventory and update this row if the package's established route differs.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. Coordinate with [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md); no duplicate implementation.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Intake from Bug Hunt report #10, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Focused scaffold tests passed for retained Go profile and structured Target errors. The product PR awaits protected runtime checks.

- 2026-12-16: Published v0.4.28 accepted `--stack go` but rejected its emitted `generated/go` profile and returned raw scaffold errors. `TestAppNewGeneratedProfileCanBeReused` passed in cli-1. The wizard package selection, both atomic data-capabilities jobs and Docker atomic lifecycle passed. [Original selected CI](https://github.com/mcpdev80/baseharbor/actions/runs/49691819355) and [shared selected CI](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159) both passed. [Regression ledger](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576058)
- Technical self-review verified that original head `f4d69054d1e084721b37acfbd5e4614dbfc15f2d` reached the protected branch through the tested pilot head `20918d95a089f5685e48822bdc8eb7970f693889`. The [merge commit](https://github.com/mcpdev80/baseharbor/commit/38a75d15b47d49dcc171c4ab930673a394d898a9) has the same tree as the CI candidate and retains all three original heads.
