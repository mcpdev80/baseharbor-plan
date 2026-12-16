---
id: t-20261215-bughunt-0428-podman-host-docker-default
type: bug
areas: [cli, runtime]
release: v0.4.28.1
version: v0.4.28.1
parent: v0.4.28.1
owner: ""
priority: high
depends_on: [t-20261017-release-0-4-28-1-updates, t-20261215-bughunt-0428-fresh-host-auth-deadend]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2091"]
sources: []
kanban_status: planned
kanban_lane: planned
blocker: ""
wait_reason: ""
resolution: ""
evidence: []
---

- [ ] t-20261215-bughunt-0428-podman-host-docker-default · HF-03 · Podman-only local target selection #task #release/v0-4-28-1 #status/planned #view/waiting #board/planned #area/cli #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#2091](https://github.com/mcpdev80/baseharbor/pull/2091)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md), [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#2091](https://github.com/mcpdev80/baseharbor/pull/2091)  
**Source:** 
<!-- /generated:links -->

## Goal

Podman-only host reports implicit local runtime Docker and misleading Docker endpoint remediation; explicit Podman target creation hits auth gate (#01).

## Scope and implementation entry points

`internal/deployment/target.go` (`Config.ResolveTarget`, `TargetNames`), `runtime_provider.go`, `runtime_selection.go`; `cmd/baha/target.go` local target list/show/create and actual runtime probing. Check default construction versus endpoint verification.

Choose verified available local Podman when Docker absent, or present a clear deterministic selection with an executable Podman path. Preserve explicit configured runtime and existing identity, never silently switch a configured target or remote endpoint; both-engine case must be deterministic and documented. #01 owns auth for local target creation.

## Acceptance

- Reproduce the reported symptom on the actual published v0.4.28 binary (qualified source 1e50fd9e560758daa01632b22583ebf7b77e130c; published main tag commit 7989ba873438814bcd0d9e541be00ff730cab9ef). The dossier tested develop 9b3aa259, not the release binary. Record any difference; if not present on released line, stop and return to normal roadmap rather than invent a hotfix.
- Implement the smallest correction described above; retain existing security, ownership, state and public contracts except the specific defect. No unrelated refactor or dependency upgrade.
- All regression cases below pass, and the original defect case demonstrably fails before the correction. Update affected help/docs and existing tests in the same PR.

## Required checks

- Regression fixtures: Native Docker-only and Podman-only rootless hosts; both engines, no engine, installed but unusable socket, explicit config, remote target, JSON/plain output and target list/show agreement. Prove real runtime identity and minimal workload using existing native gates.
- **Test binding:** contract/REQUIRED-set for acceptance invariants, using the existing package equivalent. Ordinary package tests remain auto-discovered; do not create a new per-test registration system. Confirm exact binding against actual existing test inventory and update this row if the package's established route differs.
- One card, one product PR, one selected CI candidate. Identify actual package/test names, fixtures, existing selected check/native gate, selector and event. Register contract coverage in the existing required set where applicable; prove relevant selection and unrelated non-selection. No new blanket gates, duplicate matrices or synthetic auth for real fresh-host journeys. Missing/skipped/failed mandatory execution blocks acceptance.
- Record red baseline and green candidate SHA, test ID, check/gate, trigger and run URL/outcome. Native Docker rootless and Podman rootless independently where required; unit mocks are not live evidence. Run affected existing tests, not unrelated suites. Forward-port to develop separately under existing release policy; do not include 0.4.29 features in hotfix.

## Dependencies and scope

- Hotfix release: [v0.4.28.1](../releases/v0.4.28.1.md); base published v0.4.28. Coordinate with [t-20261215-bughunt-0428-fresh-host-auth-deadend](t-20261215-bughunt-0428-fresh-host-auth-deadend.md); no duplicate implementation.
- One independent bug card; no release authorization implied.

## Public status history and evidence

- Former intake card 0429-032 in PR #515; stable task ID preserved. Intake from Bug Hunt report #03, 2026-12-15, tested 0.4.28-dev+9b3aa25. Reports are reproduction evidence, not proof of released-binary behavior or final cause. Source entry points are starting points, not prescribed edits. No implementation or acceptance yet.

- 2026-12-16: The exact candidate `f142f0b92cc74b8adb6616e0c4a8c2401906f564` reports why implicit local startup cannot use Docker on the Podman VM. Its exact suggested command registers an explicit Podman Target in an isolated empty rootless store. Target list and show both report the selected Podman Target. Native CI and final integrated Core startup remain pending.
