---
id: t-20261126-hunt46-collectable-orphans-reserved-namespace
card_number: "0428-327"
card_short_title: "collectable orphan skip dir"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "CollectableOrphans (internal/deployment/deploymentlist.go:185) enumerates each direct child directory of deployments/ as a…"
kanban_title: 0428-327 · collectable orphan skip dir
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor-plan#147, mcpdev80/baseharbor#1890]
sources: []
blocker: ""
wait_reason: ""
resolution: dropped
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md", "https://github.com/mcpdev80/baseharbor/pull/1890", "https://github.com/mcpdev80/baseharbor/actions/runs/46278038530", "https://github.com/mcpdev80/baseharbor/actions/runs/46285754600", "https://github.com/mcpdev80/baseharbor/actions/runs/46533406090"]
blocked_by: [t-20261202-affected-go-shells]
---

- [x] t-20261126-hunt46-collectable-orphans-reserved-namespace · 0428 hunt H-V46: CollectableOrphans lists the reserved never-delivered dir as a collectable orphan UUID (medium) #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor-plan#147](https://github.com/mcpdev80/baseharbor-plan/pull/147), [baseharbor#1890](https://github.com/mcpdev80/baseharbor/pull/1890)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1890), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46278038530), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46285754600), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/46533406090)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** dropped  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Blocker follow-ups:** [t-20261202-affected-go-shells](t-20261202-affected-go-shells.md)  
**Required by:** [t-20261125-hunt47-config-mutation-migration-parity](t-20261125-hunt47-config-mutation-migration-parity.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor-plan#147](https://github.com/mcpdev80/baseharbor-plan/pull/147), [baseharbor#1890](https://github.com/mcpdev80/baseharbor/pull/1890)  
**Source:** 
<!-- /generated:links -->

## Goal

`CollectableOrphans` (internal/deployment/deployment_list.go:185) enumerates each direct child directory of `deployments/` as a would-be deployment UUID. The reserved `never-delivered/` directory is a direct child of `deployments/`, so it is enumerated; it is only not listed as an orphan by accident (a missing `never-delivered/deployment.json` read bails early). This card adds an explicit reservation skip so the reader (orphan/damage scan) excludes the namespace the writer (adoption) creates at `never-delivered/<applicationID>/<environment>.json`.

## Scope

- In scope:
  - `internal/deployment/deployment_list.go` `CollectableOrphans`: skip the reserved `never-delivered` subdirectory explicitly at the enumeration loop (before `deploymentOwnerMissingForDetach`), not by relying on a missing-record read.
  - Positive regression: a crafted `never-delivered/deployment.json` whose `DeploymentID=="never-delivered"` and `Target==target` is NOT returned as a collectable orphan (reproducible with the existing deployment harness).
- Out of scope:
  - The `DamagedDeploymentNamespace` reserved-namespace guard: same root cause, different seam — separate card 0428-328.

## Same-PR CI correction — Owner directive 2026-11-29

- Keep this correction in the existing product PR. The product change, its tests/fixtures, and the required test/gate mapping stay together; do not create a separate pre-PR catalog change.
- This card owns only the following source rows in `scripts/pr-gate-coverage.json`:
- `source.internal_deployment_collectable_orphans_test_go` (`internal/deployment/collectable_orphans_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- Preserve every existing catalog row. Do not edit `scripts/pr-gate-plan.py`, its validator, `.github/**`, or planner files handled by the Owner. The Owner is implementing the trusted-base planner fix; do not overlap that write-set.
- Shared-file integration: these row IDs are disjoint across their existing PRs. Each worker changes only its assigned IDs in its isolated branch. Before final qualification, integrate current `origin/develop` with ordinary `git merge origin/develop`, retain already landed rows, and push normally. No force push or cherry-pick. Flash coordinates any merge conflict and the order of develop integrations; each card's existing PR owner remains integration owner for its own candidate.
- Wait to launch fresh Hosted CI until the Owner's planner fix is available to the candidate. Then the PR owner runs and monitors the exact-head Trusted Plan, PR Selected Checks, and all task-required tests/gates through terminal status. Preserve prior evidence and avoid repeated unchanged runs.

## Acceptance

- The same-PR correction includes exactly the listed catalog row IDs, with both Docker and Podman capability surfaces and `runtime_specific: true`; no separate catalog PR or Owner-owned planner/workflow edits.

- `CollectableOrphans` explicitly skips the reserved `never-delivered` subdirectory regardless of its contents.
- The crafted reserved-dir record (DeploymentID/Target match) is no longer advertised as a collectable orphan.
- Positive regression via the existing deployment harness proving the reserved dir is excluded.
- Every required test is reachable by a real CI check in the same PR; test registered and mapped in the same PR (Gate Rule). Docker/Podman: n/a (pure state-file seam).
- Exact source SHA -> test ID -> mapped CI gate -> trigger -> actual run recorded in handoff.

## Dependencies and file ownership

- Owned files or areas: `internal/deployment/deployment_list.go`.
- Shared files: n/a.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from hunt H-V46 (akte evidence/r28-welle6-2026-11-27/bughunt-hv46-state-lifecycle/ on origin/main 62de9bb74, anchor develop 2a141387d; re-verified against develop 384d857b5 at intake). BF-46-3 LIVE (proven by repro at intake). `CollectableOrphans` iterates `os.ReadDir(root/deployments)` and treats each `IsDir()` child name as a `deploymentID`. The `never-delivered/` directory is a direct child of `deployments/`, so it is enumerated at line 189 (`deploymentID := entry.Name()` => "never-delivered"); current code only avoids listing it by relying on the read of a nonexistent `never-delivered/deployment.json` to bail. If the subtree ever contains a `deployment.json` whose embedded `DeploymentID=="never-delivered"` and `Target==target` (which the current code now admits), the guard attributes the reserved dir as a collectable orphan UUID. Reproduced at intake with a crafted record: `CollectableOrphans` returned the reserved dir. Fix: make `CollectableOrphans` explicitly skip the reserved `never-delivered` subdirectory (matching the reservation the adoption writer creates at `never-delivered/<applicationID>/<environment>.json`, never_deliveredProofPath:21).

## Claim-gap receipt (2026-11-27)

- Plan PR #147 remains OPEN at head 3a560adde4cef48bc8ce3c5a577e65e7dd58905e. Its corrected Akte identifies the reproduced never-delivered record as a collectable orphan and rejects the old “NO PRODUCT LEAK” conclusion. This receipt carries that card-relevant finding; it does not absorb #147’s broad file tree or close the PR. No product PR is linked; the card remains unassigned and planned.

V2 claim verified against live worker session 43bb6838-2821-4e5e-a342-ff823cc5df78 and fresh isolated lane; Flash holds for published-claim verification and GO.

V2 process deviation: Flash sent GO without a recorded CLAIM_READY for w409. Read-only review found only in-scope changes to deployment_list.go and collectable_orphans_test.go, no commit or push, and both file mtimes after GO; preserve them. Resume this same lane only after Flash rechecks the claim and sends a fresh explicit GO. Hosted CI and independent review gates remain required.

Recovery disposition: the original GO lacked a durable CLAIM_READY; that process deviation remains recorded above. The lane has now supplied a one-line recovery CLAIM_READY and Flash verified its live identity and preserved worktree. Luna re-authorizes this same lane to continue only in the two existing in-scope edits. Flash must verify this active owner on origin/main and deliver a fresh GO before further edits. Hosted CI and independent review gates remain required.

END v2 und eigener Hosted-Run gegen exakten Remote-Head 57c4a476e285bdcfa9f6aa302b9244dc4dbf2b29 verifiziert; Run 46285754600 ist completed/failure (nicht success). Trusted Plan rot wegen OQ-6; cmd/baha-Fail ist vorbestehend und kartenfremd. Status review zur unabhängigen Kandidatenprüfung, keine Acceptance.

## Historical reissue report retained — 2026-11-30

The original corrected report from Plan #147 head `3a560adde4cef48bc8ce3c5a577e65e7dd58905e` is preserved at [w339 reissue report](../evidence/2026-11-27/w339-0428-327-reissue132/akte.md). It supersedes the earlier contrary historical conclusion about the crafted reserved namespace; its code and CI observations remain bound to the historical refs in the report, not current qualification of product #1890. Plan #147 carries a much larger historical stack that still requires disposition, so this preservation does not close it. The product card and PR remain open and unaccepted.


## Luna disposition — PR #1890 ancestry diagnosis, 2026-11-30

The bounded read-only 0428-362 report is accepted and archived at [0428-362 exact-head evidence](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-362-develop-delta.md). GitHub Compare reports PR #1890 head `57c4a476e285bdcfa9f6aa302b9244dc4dbf2b29` 6 ahead/36 behind current develop `59205b274d004dc7c71bd6e114660e9c73440267`, with the three PR files not overlapping develop's changed paths and current GitHub mergeability `MERGEABLE`. The local 6/34 count and merge-tree result are not relied upon because the shared checkout is shallow. The normal develop sync remains held until the trusted-planner Owner prerequisite recorded above is available; remeasure immediately before any later sync. No push, CI, acceptance or merge was performed.


## Luna correction-round dispatch — 2026-12-01

Owner CI PR #1894 is merged (`5d7386ffed4531afe264a4195271cd19f9c5cb73`) and current develop is `59205b274d004dc7c71bd6e114660e9c73440267`. The old #1890 head `57c4a476` is behind and its Trusted Plan/PR Selected Checks failed before this trusted-base fix. Fresh CLAIM_READY from w475 is verified; authorize only one normal `git merge origin/develop` transport onto the existing #1890 branch, then normal push and exact-head Hosted checks. Preserve the task’s exact row-only catalog scope; conflicts mean abort/STOP. No acceptance or merge.


## Luna-Disposition nach Handoff 1265 — 2026-12-01

Flash verifizierte END für w475 und gab die Lane frei. PR #1890 Head `6a0f494ce9d805244122c3915aa8daad91fb916e`, Run 46533406090: `PR · Affected Go packages` ist rot, weil `TestEndToEndInstalledZshAndFishWrappers` zsh und fish voraussetzt, die in dieser Runner-Zelle fehlen; alle übrigen berichteten Gates am exakten Head waren grün. Das ist der bereits in QUEUE.md dokumentierte Owner-scope Runner-/Test-Routing-Blocker, nicht der Dispatcher-Fix 0428-367. Karte 0428-327 daher `blocked`; Trigger ist Owner-Korrektur oder genehmigte, coverage-erhaltende Test-Routing-Lösung. Keine unveränderte Wiederholung.


Flash-Nachtrag nach Handoff 1271: Attempt 2 für Run 46533406090 ist terminal `failure`; Job 142265413767 meldet `TestEndToEndInstalledZshAndFishWrappers` und `context_terminal_test.go:467: zsh is required` / `exec: zsh: executable file not found in PATH`. Der bereits dokumentierte Owner-Queue-Runner-Blocker bleibt; keine neue Runde bis zur Korrektur.

## Linked blocker source — 2026-12-02

The successor now owns the outstanding fix. Original diagnostic:

> Owner-scope CI runner correction: affected Go package job lacks zsh and fish for TestEndToEndInstalledZshAndFishWrappers. Trigger: Owner provisions these shells in the runner cell or approves a test route that executes the unchanged required test.

## Disposition

The original and current writers place never-delivered proofs under `targets/<target>/never-delivered/<applicationID>/<environment>.json`. `CollectableOrphans` reads the separate `deployments` directory. The proposed regression only creates a noncanonical nesting that the production writer has never used. Independent review confirmed the reported collision has no product path. The PR was closed and its source branch retained. The genuine one-shot proof consumption work remains on 0428-326. [Core #1890](https://github.com/mcpdev80/baseharbor/pull/1890).
