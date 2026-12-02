---
id: t-20261124-r28-runtime-authority-gate-routing
card_number: "0428-272"
card_short_title: "authority seam no runtime gate"
type: task
areas: [ci, testing, security]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: ready
kanban_summary: A PR that changes the local-runtime / trusted-authority seam is qualified by at least one native runtime gate (Docker and…
kanban_title: 0428-272 · authority seam no runtime gate
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1936]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1936"]
---

- [ ] t-20261124-r28-runtime-authority-gate-routing · PR-Gate-Plan routes the runtime-authority seam to package checks only, so a fail-open regression there is never qualified by a native runtime gate. #task #release/v0-4-28 #status/planned #view/ready #area/ci #area/security #area/testing #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1936](https://github.com/mcpdev80/baseharbor/pull/1936)  
    **Ready to assign** · prerequisites accepted  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1936)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** ready  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1936](https://github.com/mcpdev80/baseharbor/pull/1936)  
**Source:** 
<!-- /generated:links -->

## Goal

A PR that changes the local-runtime / trusted-authority seam is qualified by at least one native runtime gate (Docker and rootless Podman) in addition to its package checks. Witnessed on develop 3ebfb90d (bughunt-hv26 F5):

- `scripts/pr-gate-plan.py:1643-1647`: any path in `OPERATORAUTH_POLICY_FILES` (declared at `scripts/pr-gate-plan.py:85-92`, which includes `internal/operatorauth/config.go`, `internal/operatorauth/local_runtime.go` and their tests) resolves to `area = 'operatorauth-explicit-policy'` and calls `require(AUTHORITY_PACKAGE_CHECKS + CODE_CHECKS)` only.
- Consequence: no `atomic/{docker,podman}/<gate>` is added, so `scripts/pr-selected-runtime-matrix.py` reports `runtime_required=false` and the `pr_candidate` job that builds `baha-ci-operator-testonly` (`ci.yml:1141-1153`) is never dispatched for such a PR.
- The engine-owner plus grant boundary the seam depends on lives in `cmd/baha/local_workload_authority.go:49-157`; a fail-open regression there passes CI on unit coverage alone with no native acceptance.

## Scope

- In scope: the routing decision in `scripts/pr-gate-plan.py` (extend the operatorauth branch so it also requires a bounded native runtime gate, or move `internal/operatorauth/local_runtime.go` into the rule that already escalates), plus the registration that keeps the gate map self-consistent.
- Out of scope: changing product code, inventing a new gate, adding a CI framework, or editing `.github/workflows/**` beyond what the existing PR-gate jobs already consume.

## Acceptance

1. A PR touching `internal/operatorauth/local_runtime.go` (or `authorization.go`) selects at least one native runtime gate for Docker and one for rootless Podman, visible in the plan artifact of the exact-head run.
2. A PR touching an unrelated path (for example `internal/metrics/**`) still does NOT select that runtime gate, so the escalation stays precise instead of broadening every PR.
3. The existing planner tests cover both directions in the same PR, registered in the CI group that executes the `scripts/pr-gate-plan.py` tests; the evidence names the job, trigger and run URL for both selections (AGENTS 5.3).

## Dependencies and file ownership

- Owned files or areas for this correction: `scripts/pr-gate-plan.py`, `scripts/test_pr_gate_plan.py` only. Do not edit gate registration data or `.github/**`; report a necessary additional write-set to Luna first.
- Shared files: `.github/workflows/ci.yml` only if a dispatch wiring change is unavoidable — that file is Owner scope and must be reported as a finding with file:line, not edited by a lane.

## Handoff

- OWNER SCOPE: `scripts/pr-gate-plan.py` is the trusted gate planner (Owner-adjacent per the H-V26 dossier note, and a `scripts/**` routing change binds later PRs under CI policy). The Owner implements; this card documents the need with file:line.
- Pairs with [0428-270](t-20261124-r28-trusted-local-failopen-seam-dead.md), which fixes the seam itself: neither card substitutes for the other, and 0428-270's regression is only as strong as the gate that actually executes it.
- Source: bughunt-hv26 F5 dossier `evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).

## Handoff to Codeman (2026-11-29)

LobeHub BHR-7 is paused. Existing workspace: /home/marcel/lobehub-work/agents/flash-worker-1/core on baha-runner-docker; branch lane-0428-272-authority-gate. Before dispatch inspect branch, dirty changes, current develop, and task instructions. This overlaps planner files with 0428-278; avoid concurrent writes. Data-capabilities routing policy must be checked against the task and repository rules before implementation. No product PR is recorded.

2026-12-02 Flash dispatch-Runde 2984: Live-Lane w614-0428-272-272gateplanroute arbeitet bereits am neuen Kandidaten von develop; Write-Set scripts/pr-gate-plan.py plus Planner-Tests. Mission verlangt Abort/STOP bei Konflikt mit offenem #1901; keine parallele Aenderung desselben Planner-Skripts.

2026-12-02 Luna disposition after independent Codex BLOCK at exact head 89917d15aaf881b0225739060258813a0e4fd8f3: w614 is released; return card to planned and resume the same PR #1936 on a fresh isolated worker lane. Fix both review findings only: route authorization.go to Docker and rootless Podman lifecycle gates; add metrics-only negative planner regression. Local LLM worker implements; no Codex implementation session. Preserve no-merge/no-accept until independent review and exact-head Hosted checks pass.

## Independent review handoff — 2026-12-02

Codex returned BLOCK on PR #1936 at `89917d15aaf881b0225739060258813a0e4fd8f3`; no merge occurred. Finding 1: `internal/operatorauth/authorization.go` is absent from `OPERATORAUTH_POLICY_FILES`, so it does not select both `atomic/docker/lifecycle` and `atomic/podman/lifecycle`. Finding 2: add the metrics-only negative case asserting `selected_gates == []`. Existing hosted Run 46864149317 is green but does not close either gap. Correction must stay on PR #1936, use a fresh isolated worker lane and these two exact files, then run Hosted checks on the new exact head to terminal. Independent review and all required gates remain mandatory.
