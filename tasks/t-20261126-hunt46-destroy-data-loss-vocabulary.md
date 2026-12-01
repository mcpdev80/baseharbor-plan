---
id: t-20261126-hunt46-destroy-data-loss-vocabulary
card_number: "0428-330"
card_short_title: "unify destroy data-loss words"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: Luna (dependency wait; no active lane)
kanban_status: wait
kanban_lane: wait
kanban_summary: "Two differently-named destructive scopes both delete owned volumes, but the data-loss severity wording is split across…"
kanban_title: 0428-330 · unify destroy data-loss words
priority: ""
depends_on: [t-20261129-trusted-plan-additive-coverage]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1888]
sources: []
blocker: ""
wait_reason: "Abhaengigkeit t-20261129-trusted-plan-additive-coverage (0428-355) ist unaccepted. Live-Pool enthaelt w515 nicht; PR #1888 steht auf 91b56c86b22016f84f3f0f4db1dd79ea0a4a8e2a, base develop 64a16557d2a1493a15acbb8dffb464866c2471ee, mergeState BLOCKED. Erst nach bestaetigter 355-Akzeptanz aktuelle PR-Basis, Write-Set und Pflichtchecks neu pruefen; Arbeitsstaende erhalten."
resolution: ""
evidence: []
---

- [ ] t-20261126-hunt46-destroy-data-loss-vocabulary · 0428 hunt H-V46: destroy --all and control-plane destroy --delete-data use split data-loss consequence vocabulary (low) #task #release/v0-4-28 #status/wait #view/wait #kind/task
    <!-- generated:card -->
    **Owner:** Luna (dependency wait; no active lane)  
    **PR:** [baseharbor#1888](https://github.com/mcpdev80/baseharbor/pull/1888)  
    **Waiting:** Abhaengigkeit t-20261129-trusted-plan-additive-coverage (0428-355) ist unaccepted. Live-Pool enthaelt w515 nicht; PR \#1888 steht auf 91b56c86b22016f84f3f0f4db1dd79ea0a4a8e2a, base develop 64a16557d2a1493a15acbb8dffb464866c2471ee, mergeStat…  
    **Needs:** [t-20261129-trusted-plan-additive-coverage](t-20261129-trusted-plan-additive-coverage.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261129-trusted-plan-additive-coverage](t-20261129-trusted-plan-additive-coverage.md)  
**Owner:** Luna (dependency wait; no active lane)  
**Priority:** not set  
**PRs:** [baseharbor#1888](https://github.com/mcpdev80/baseharbor/pull/1888)  
**Source:** 
<!-- /generated:links -->

## Goal

Two differently-named destructive scopes both delete owned volumes, but the data-loss severity wording is split across `full-destroy` (installation) and `delete-data` (Core), so an operator (and the MCP/JSON surfaces) can conflate them. This card unifies the "delete owned volumes permanently" warning so it is surfaced identically for both scopes, or explicitly documents that they are distinct scopes.

## Scope

- In scope:
  - Review the "after" consequence text in `cmd/baha/control_plane_destroy.go` (`buildSelectedCoreDestroyPlan`, DeleteData branch) and the `full-destroy` discovery/reporting surface (`cmd/baha/runtime_destroy_discovery.go`), and surface the "owned volumes permanently lost" consequence identically, or add an explicit shared "DESTRUCTIVE DATA LOSS" tag in one place.
  - Low severity: intended behavior; risk is operator conflation. Scope the change to wording/consent surface, not to what either scope deletes.
- Out of scope:
  - The recovery/backup volume provenance heuristic: 0428-329.
  - The never-delivered proof leak: 0428-326.

## Acceptance

- Both destructive scopes surface the owned-volumes-permanently-lost consequence with identical wording (or an explicit shared tag), with no silent divergence.
- The actual deletion scope of each command is unchanged (full-destroy deletes all owned; selected-core --delete-data deletes only canonical Core volumes).
- No product behavior delta beyond the consequence/consent wording.
- Every required test is reachable by a real CI check in the same PR where the change warrants a regression (consent-surface/JSON contract path). Docker/Podman: n/a.
- Exact source SHA -> test ID -> mapped CI gate -> trigger -> actual run recorded in handoff.

## Dependencies and file ownership

- Owned files or areas: consequence/consent wording in the destroy surface.
- Shared files: n/a.

## Handoff

- Current state, branch, PR and evidence links. Newest first.

## Task

Cast from hunt H-V46 (akte evidence/r28-welle6-2026-11-27/bughunt-hv46-state-lifecycle/ on origin/main 62de9bb74, anchor develop 2a141387d; re-verified against develop 384d857b5 at intake). BF-46-1 LIVE. The whole-installation `destroy --all` path is discovered/reported as `full-destroy` (runtime_destroy_discovery.go: discoverFullDestroyTargets, discoverFullDestroyDeployments, fullDestroyResult). The single Core module path, `control-plane destroy`, is gated by a different context key `selectedCoreDataDeletionKey` / `DeleteData` flag, not by `full-destroy` (control_plane_destroy.go:19, 39, 70-72). Vocabulary gap: the "after" consequence text is built conditionally on `p.DeleteData`; full-destroy names "continuing to preserve application-owned workload data volumes" (CHANGELOG.md:473) while the selected-core `--delete-data` path (line 71) says "Volume contents are permanently lost". Neither surfaces a shared "DESTRUCTIVE DATA LOSS" tag in one place. Fix: unify the data-loss consequence vocabulary, or explicitly document that they are distinct scopes.

## Handoff to Codeman (2026-11-29)

PR https://github.com/mcpdev80/baseharbor/pull/1888 is open at c16b52dd60aa90bea6f41229ca1d885af8bac1d1. Trusted Plan and PR Selected Checks fail. BHR-4 identifies invalid Go test selection / uncatalogued changed sources in run 46250902398; inspect the current logs and repair on the existing branch before independent review. Preserve the LobeHub worker workspace.

Active claim published in parallel with the verified Flash dispatch on 2026-12-01 under the Owner immediate-start rule. Mission requires the fresh worktree at the exact current PR head, normal develop integration only, purpose-bound tests and no .github changes; preserve all prior worktrees and artifacts.

## Luna-PO-Entscheidung (2026-12-01)

- PR #1888 behält seine fünf geänderten Source-Zeilen und zwei nativen Gate-Zuordnungen in `scripts/pr-gate-coverage.json`; sie gehören zur Regression dieses Tasks und werden nicht als separates Baseline-PR nach `develop` gehoppt.
- Den 0428-330-spezifischen Hardcode-Hunk in `scripts/pr-gate-plan.py` entfernen: Karte 0428-355 besitzt diese Datei und die generische Same-PR-Trusted-Coverage-Arbeit. Der Fehler in Run 46668958071 ist `coverage_status=unresolved` für `internal/application/provider_change_consent.go`; keine Abnahme, bis 0428-355 integriert ist und #1888 auf dem exakten neuen Head alle Pflichtchecks erfüllt.
- Abhängigkeit zu 0428-355 ist erfasst. Karte bleibt aktiv bis w515 den korrigierten Stand und Handoff gesichert hat; danach auf `wait` setzen.
