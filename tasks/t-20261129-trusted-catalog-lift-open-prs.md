---
id: t-20261129-trusted-catalog-lift-open-prs
card_number: "0428-353"
card_short_title: "lift trusted catalog for four"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Add trusted-base catalog rows on develop for the nine source paths currently blocking the Trusted Plan gate on open PRs #1868,…"
kanban_title: 0428-353 · lift trusted catalog for four
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1868", "mcpdev80/baseharbor#1890", "mcpdev80/baseharbor#1891", "mcpdev80/baseharbor#1892"]
sources: []
blocker: ""
wait_reason: ""
resolution: superseded
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1868", "https://github.com/mcpdev80/baseharbor/pull/1890", "https://github.com/mcpdev80/baseharbor/pull/1891", "https://github.com/mcpdev80/baseharbor/pull/1892"]
  - "https://github.com/mcpdev80/baseharbor/pull/1868"
  - "https://github.com/mcpdev80/baseharbor/pull/1890"
  - "https://github.com/mcpdev80/baseharbor/pull/1891"
  - "https://github.com/mcpdev80/baseharbor/pull/1892"
superseded_by: t-20261126-hunt46-never-delivered-proof-leak

---

- [x] t-20261129-trusted-catalog-lift-open-prs · 0428-353 CI: lift trusted catalog for four open PRs #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868), [baseharbor#1890](https://github.com/mcpdev80/baseharbor/pull/1890), [baseharbor#1891](https://github.com/mcpdev80/baseharbor/pull/1891), [baseharbor#1892](https://github.com/mcpdev80/baseharbor/pull/1892)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1868), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1890), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1891), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1892), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1868), [proof 6](https://github.com/mcpdev80/baseharbor/pull/1890), [proof 7](https://github.com/mcpdev80/baseharbor/pull/1891), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1892)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** superseded  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1868](https://github.com/mcpdev80/baseharbor/pull/1868), [baseharbor#1890](https://github.com/mcpdev80/baseharbor/pull/1890), [baseharbor#1891](https://github.com/mcpdev80/baseharbor/pull/1891), [baseharbor#1892](https://github.com/mcpdev80/baseharbor/pull/1892)  
**Source:** 
<!-- /generated:links -->

## Goal

Add trusted-base catalog rows on `develop` for the nine source paths currently blocking the Trusted Plan gate on open PRs #1868, #1890, #1891, and #1892. This card only repairs the shared catalog baseline; it does not change candidate PR behavior or weaken any gate.

## Scope

- In scope: `scripts/pr-gate-coverage.json` only; nine explicitly listed source IDs and paths below.
- Out of scope: `.github/**`, validators, gate policy, product files, candidate PR catalog edits, tests, CI bypasses, merges of the four product PRs.
- Add rows with both `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`, and preserve `runtime_specific: true`.
- #1868: `source.cmd_baha_app_runtime_retirement_go` (`cmd/baha/app_runtime_retirement.go`); `source.cmd_baha_w341_never_delivered_retire_proof_test_go` (`cmd/baha/w341_never_delivered_retire_proof_test.go`).
- #1890: `source.internal_deployment_collectable_orphans_test_go` (`internal/deployment/collectable_orphans_test.go`).
- #1891: `source.internal_coreupdate_ha_spilo_compose_go` (`internal/coreupdate/ha_spilo_compose.go`); `source.internal_coreupdate_plan_go` (`internal/coreupdate/plan.go`); `source.internal_coreupdate_plan_test_go` (`internal/coreupdate/plan_test.go`).
- #1892: `source.cmd_baha_shared_core_dedup_runtime_test_go` (`cmd/baha/shared_core_dedup_runtime_test.go`); `source.cmd_baha_test_environment_audit_test_go` (`cmd/baha/test_environment_audit_test.go`); `source.internal_telemetry_otlp_test_go` (`internal/telemetry/otlp_test.go`).
- Use #1885 / 0428-310 as the catalog-row pattern. Shared-file integration plan: own only these nine IDs; preserve #1885's rows. After #1885 lands, integrate via `git merge origin/develop` and normal push, resolving both row sets. If rows overlap or cannot be reconciled, stop and report to Coordinator; no force push or cherry-pick.
- If trusted-plan evidence identifies additional missing paths, stop and report them to Coordinator for a scope decision; do not silently expand this list.

## Acceptance

- Exactly the nine listed IDs have one row each in `scripts/pr-gate-coverage.json`, with the two specified surfaces and `runtime_specific: true`.
- The candidate changes only `scripts/pr-gate-coverage.json`; base is `develop`; no existing row is removed or altered.
- Schema/coverage validation passes and Hosted CI reports Trusted Plan and PR Selected Checks green on the exact candidate SHA.
- After the catalog change lands on `develop`, each affected PR owner integrates it with ordinary `git merge origin/develop`, pushes normally, and reports fresh exact-head Trusted Plan and PR Selected Checks runs. This card does not authorize merging those PRs.
- No gate is bypassed, and no local tests are run.

## Required checks

- Run the repository's catalog/schema validation as a non-test precheck and record its result.
- Hosted CI: Trusted Plan and PR Selected Checks must pass on the exact card candidate; record SHA, run IDs, URLs, and outcomes.
- For each of #1868/#1890/#1891/#1892, record the post-integration candidate SHA and fresh exact-head gate run IDs/outcomes when available; otherwise leave the affected PRs blocked and report the missing handoff.

## Dependencies and file ownership

- Owned files or areas: `scripts/pr-gate-coverage.json`, limited to the nine IDs/paths listed above.
- Shared files: same file is used by #1885 / 0428-310. Preserve its rows and follow the explicit merge-based integration plan above.
- Dependencies: none; dispatch may begin while #1885 is open, with integration serialized only at the shared-file merge point.

## Handoff

- Current state: planned and ready for dispatch. Related open PRs: #1868, #1890, #1891, #1892; catalog pattern PR #1885.
- Record branch, candidate SHA, PR, hosted run IDs, exact validation evidence, and any additional missing IDs here.

Owner-Hold: Der urspruengliche CI-Ansatz und der fehlgeschlagene Run werden geprueft. 0428-353 nicht dispatchen und nicht als festgelegte Loesung behandeln. Nach Owner-Entscheidung Scope aktualisieren; laufende PRs, Claims und Evidence erhalten. Produkt-PRs bleiben ohne Katalog-Edits.

Superseded under Owner instruction: no separate pre-PR catalog lift. Same-PR CI/test corrections are tracked by existing cards 0428-326, 0428-327, 0428-331, 0428-348, and 0428-349. Owner fixes the Trusted Plan planner separately; no parallel planner-file edits.
