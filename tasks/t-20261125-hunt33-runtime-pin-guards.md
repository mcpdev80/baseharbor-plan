---
id: t-20261125-hunt33-runtime-pin-guards
card_number: "0428-295"
card_short_title: "hunt33-runtime-pin-guards"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: Luna (PO disposition)
kanban_status: blocked
kanban_lane: blocked
kanban_summary: "Check whether the current CI/runtime workflows make their Docker, Compose and Podman prerequisites explicit and fail clearly…"
kanban_title: 0428-295 · hunt33-runtime-pin-guards
priority: "normal"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: "Owner disposition required: Docker Compose has no explicit prerequisite guard and image-derived runner prerequisites are undocumented. The card authorizes read-only diagnosis only; no .github/** or CI change. Next trigger: Owner decides whether to authorize the narrow workflow/helper correction."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-295-runtime-prerequisites.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-295-runtime-pin-guards.md"]
---

- [ ] t-20261125-hunt33-runtime-pin-guards · 0428 hunt H-V33: hunt33-runtime-pin-guards #task #release/v0-4-28 #status/blocked #view/blocked #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Luna (PO disposition) · **Priority:** normal  
    **Blocker:** Owner disposition required: Docker Compose has no explicit prerequisite guard and image-derived runner prerequisites are undocumented. The card authorizes read-only diagnosis only; no .github/\*\* or CI change. Next trigger: Owner decides wh…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-295-runtime-prerequisites.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-295-runtime-pin-guards.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (PO disposition)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal
Check whether the current CI/runtime workflows make their Docker, Compose and Podman prerequisites explicit and fail clearly when a binary is absent.

## Scope

- Execution: read-only
- Inspect the current develop workflow declarations and directly referenced setup/helper files for Docker, Compose and Podman.
- Record runner image/label, installation or image-provided assumption, version pin/guard behavior and exact file:line evidence.
- Separate Owner-controlled .github/** follow-up from any already-existing product-side evidence. No edits or workflow changes.

## Acceptance
- Exact source SHA and file:line references for each runtime prerequisite.
- State whether absence is guarded, installed, pinned, image-assumed, or unknown.
- Give one minimal Owner-facing recommendation; no implementation or CI run.

## Required checks
## Required checks

- Read-only diagnosis only. No local tests, Hosted CI, workflow dispatch, PR comments, or code edits.

## Dependencies and file ownership
## Dependencies and file ownership

- Owned files or areas: none; inspect immutable source and existing evidence only.
- Shared files: none; no checkout or changes.

## Handoff
Read-only current-source runner prerequisite audit for Docker, Compose and Podman. No workflow edits, tests, CI, or PR actions.

## Task

Hunt H-V33 fund: docker+compose preinstalled without guard/pin anywhere in workflows; podman cell relies on ubuntu-26.04 image shipping podman (no install/pin). Decide: explicit existence guards + documented image prereq (owner workflow scope - keep as FINDING; product-side changes only where in scope).

## PO disposition — 2026-11-30

The read-only report at `evidence/2026-11-30/0428-295-runtime-prerequisites.md` resolves the diagnostic: the shared rootless-runtime script installs Podman and conditionally installs Docker, but versions remain image/repository-derived; separate Compose-model and Docker build steps invoke the binaries without explicit prerequisite guards. This is a finding for Owner-controlled workflow scope. No product-side edit or CI run is authorized by this card; keep it waiting for Owner disposition.

- Evidence target: `evidence/2026-12-01/0428-295-runtime-pin-guards.md`. Commit the read-only report on baseharbor-plan and hand off the measured SHA and file:line evidence.


## Luna-Disposition — 2026-12-01

The refreshed read-only report at develop `96f18baafd6cf25705a6c6c13324ca5de06324a9` confirms runtime/image-derived versions and no explicit Docker Compose prerequisite guard. This is an Owner-controlled workflow finding; the card authorizes no `.github/**` change, CI, or product edit. Block pending Owner disposition of the minimal compose guard / runner-image documentation proposal. See [current report](../evidence/2026-12-01/0428-295-runtime-pin-guards.md).

2026-12-01 refreshed audit confirms the prior finding on develop 96f18baafd6cf25705a6c6c13324ca5de06324a9; no implementation authorized.
