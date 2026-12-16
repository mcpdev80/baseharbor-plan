---
id: t-20261215-bughunt-0428-no-input-exit-code-flip
type: bug
areas: [cli, access]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-fresh-host-auth-deadend]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2086", "mcpdev80/baseharbor#2102"]
sources: []
kanban_status: closed
kanban_lane: closed
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2102", "https://github.com/mcpdev80/baseharbor/actions/runs/49700813159", "https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576065"]
---

- [x] t-20261215-bughunt-0428-no-input-exit-code-flip · HF-07 · Auth error and exit-code contract #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/access #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2086](https://github.com/mcpdev80/baseharbor/pull/2086), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102)  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2102), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576065)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
**Required by:** [t-20261216-bughunt-04281-app-up-bare-auth-error](t-20261216-bughunt-04281-app-up-bare-auth-error.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2086](https://github.com/mcpdev80/baseharbor/pull/2086), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102)  
**Source:** 
<!-- /generated:links -->

## Goal

`app list`/`target new` without --no-input exit 2, with it exit 1 despite same auth message; plain/JSON remediation differ (report #07).

## Scope and implementation entry points

`cmd/baha/operator_auth_boundary.go` (`resolveOperatorAuthBoundaryConfig` returns ErrConfigurationRequired for no-input/yes but usageError for nonterminal); `cmd/baha/mcp.go`, command error envelope/exit-code mapper and machine errors. Trace actual error causes before normalizing.

Same semantic auth/configuration failure has same documented class/exit independent of input mode; preserve true usage errors and distinguish missing config, expired session, denied permission, noninteractive setup and cancellation. Consistent actionable remediation per cause across human/JSON; no change to auth policy. #01 owns authorization and approved local diagnostics.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: PTY, non-TTY, --no-input, --yes, plain/JSON across gated list/target/app paths; test real usage failure, missing config, expired token, denied access, exit mapping and structured code. Use an actually managed target for denial tests after #01; do not demand fresh local operations fail.
- **Test binding:** contract/REQUIRED-set for acceptance invariants, using the existing package equivalent. Ordinary package tests remain auto-discovered; do not create a new per-test registration system. Confirm exact binding against actual existing test inventory and update this row if the package's established route differs.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. Coordinate with [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md); no duplicate implementation.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Intake from Bug Hunt report #07, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: Native Podman confirmed distinct human exit codes for the same missing configuration denial. The latest candidate `9efe80db66073da901959ecdbc19232fe23ae69c` passed focused CLI and MCP checks that preserve the outer denial message and add structured configuration guidance. Protected CI is pending.

- 2026-12-16: Published v0.4.28 returned exit 2 normally and 1 with `--no-input` for the same missing operator configuration. `TestMissingOperatorConfigurationKeepsExitAndRemediationAcrossInputModes` passed in cli-3. The native data-capabilities checks passed on both engines. [Original selected CI](https://github.com/mcpdev80/baseharbor/actions/runs/49692595157) and [shared selected CI](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159) both passed. [Regression ledger](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159/job/153097576065)
- Technical self-review verified that original head `9efe80db66073da901959ecdbc19232fe23ae69c` reached the protected branch through the tested pilot head `20918d95a089f5685e48822bdc8eb7970f693889`. The [merge commit](https://github.com/mcpdev80/baseharbor/commit/38a75d15b47d49dcc171c4ab930673a394d898a9) has the same tree as the CI candidate and retains all three original heads.
