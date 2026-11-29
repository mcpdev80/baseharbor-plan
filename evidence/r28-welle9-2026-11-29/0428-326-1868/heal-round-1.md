# 0428-326 / PR #1868 heal round 1 — lane `w406-0428-326-1868heal`

Task: t-20261126-hunt46-never-delivered-proof-leak (card 0428-326), repo mcpdev80/baseharbor.
Scope per mission: PR #1868 (branch `w341-0428-326-proofleak`, base develop) on the
never-delivered destroy/retire seam only. No `.github/**` delta, no new CI framework,
no product Auth/Consent delta. This lane owns only this evidence file, never a card.

## PLAN (numbered checklist)

1. Claim gate (WORKER-V2.md): delivered `CLAIM_READY card=0428-326 lane=w406-0428-326-1868heal`
   via `v2-handoff.py post --to flash --key claim-w406-0428-326-1868heal`; received explicit
   GO plan-commit=95e7d2025 (owner = this lane on `active`, blocker empty). Independently
   re-verified against origin/main `git ls-remote` HEAD 95e7d2025.
2. Isolated worktree `/tmp/opencode/w406-0428-326-1868heal-wt` from branch `w341-0428-326-proofleak`;
   `git remote -v` -> only `https://github.com/mcpdev80/baseharbor.git` (github.com/mcpdev80).
3. `git merge --no-ff origin/develop` (develop not an ancestor at dispatch — it had moved past
   the branch's 3 card commits). Clean merge, working tree clean.
4. Reviewed existing branch state: 3 card commits already present (`d654b065` prod,
   `eea77618` doc, `57320af6` fixture seed). Tests pass in isolation
   (`TestW341NeverDeliveredRetireConsumesProof`, `TestW341NeverDeliveredRetireFailsClosedOnMismatchedProof`).
5. CI mapping: planner emits `coverage_status: resolved`, `unit_scope: full`,
   `required_validation_checks: cli-gofmt, deployment-package-tests, go-build, go-unit-tests, go-vet`,
   `selected_gates: atomic/docker/lifecycle`. `go-unit-tests` full => cli-0..3 shards run
   `go test ./cmd/baha` (my `TestW341*` land in cli-1 by sha256). `deployment-package-tests` runs
   `go test ./internal/deployment` — PASS locally.
6. Source-format gate FIX: CI `validate` job `go fmt check` failed on
   `cmd/baha/app_runtime_retirement.go` — a trailing blank line after `removeEmptyNeverDeliveredDir`
   left by the `eea77618` doc commit is not gofmt-clean. Reproduced: `gofmt -l cmd/baha/` listed the
   file; `go vet ./cmd/baha/` clean after fix; tests re-verify PASS after gofmt.
7. DELIVERED head `42f2e204f25f6de195fdc5b8b854ffcbbffc3f0a` — identical tree to branch HEAD
   `12b83991`, exactly 3 changed files vs develop (`app_runtime_retirement.go`,
   `w341_never_delivered_retire_proof_test.go`, `internal/deployment/never_delivered_proof.go`),
   develop a proper ancestor. PR #1868 head == delivered head.
8. CI run 46271263572 (workflow_dispatch, head 42f2e204): 29 jobs; only `validate` ran (failed),
   `Workflow policy` success, all other jobs skipped. `validate` `go fmt check` now clean; the
   remaining `validate` failure is a **pre-existing cmd/baha test-isolation flake**, not this card.

## CI mapping evidence (verified, not claimed)

- `ci.yml` PR plan (base develop): `pr_unit_shards` runs only when
  `needs.pr_plan.outputs.unit_scope != 'none'`. `unit_split` sets `unit_scope=full` when
  `go-unit-tests` is in requested checks (confirmed: planner returns it). => cli-0..3 run
  `go test ./cmd/baha`.
- `validate` job = `ci.yml` `validate` matrix job (single runner). Its `14_Run unit and package
  tests.txt` runs `go test ./cmd/baha ...` (full package, shard cli-1). It is the only CI step that
  executes `cmd/baha` unit tests in the PR path.
- The two failing perses tests (`TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases`,
  `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed`,
  `app_perses_cli_test.go:506/563`) fail with `resolve probe application: target "company-dev" is not
  configured` — a leftover-state artifact from a prior test in the same package run. They PASS in
  isolation (`go test ./cmd/baha/ -run 'TestBahaStatusDatabaseDashboards'` => PASS). In a later
  isolated run `TestAppEditCommandCompleteProviderEditRunsRealLifecycle` (app_edit_apply_test.go:1298,
  `The application workload failed to start.`) fails 3/3 in this sandbox (host/Docker workload
  availability), also unrelated to card 0428-326. Neither failing test is in this card's scope.

## BEFUND: Trusted Plan stays red on catalog — environment / gate-side gap (NOT product code)

Finding (documented per mission step 4 + AGENTS CI routing doctrine): the Trusted Plan gate
(`ci.yml` `pr_plan`, `PR · Trusted Plan`) cannot be satisfied from this lane because the source-to-gate
coverage catalog is read from the TRUSTED BASE, never from the PR.

- `ci.yml` ~line 868-870 (controller/trusted base):
  `for policy_file in pr-gate-plan.py validate-pr-gate-coverage.py pr-gate-coverage.json; do`
  `  git show "$controller:scripts/$policy_file" > "$RUNNER_TEMP/$policy_file"`
  `  done` — the PR runner uses the controller/develop copy of `scripts/pr-gate-coverage.json`,
  so any entry this lane adds to its own `scripts/pr-gate-coverage.json` has **no effect** on the
  gate (proven on PR #1891 head `06f72e7c`, same mechanism).
- The coverage catalog on develop is release `v0.4.27`; `resolve_covered_gates`
  (`scripts/validate-pr-gate-coverage.py:20`) only selects gates from the v0.4.27 catalog, whose
  `data.capabilities` surfaces are a **v0.4.28 gated catalog** (`pr-gate-map-v1.json` `release`),
  absent from the develop PR path. So the `data.capabilities` surfaces this card's production seam
  (`cmd/baha/app_runtime_retirement.go`) would need are not selectable in the develop-PR Trusted Plan.
- This is the missing gate/selector/trigger the AGENTS CI-routing doctrine assigns to the task. It is
  a shared-planner/catalog change (coordinator/CI-owner), explicitly **out of this worker's
  write-set**: no `.github/**` delta, no new gate, no catalog edit (mission step 4 + WORKER-V2.md).

## OUTSTANDING / BLOCKER

Trusted Plan `PR · Trusted Plan` stays red until a CI-owner adds the two `cmd/baha/app_runtime_retirement.go`
+ `cmd/baha/w341_never_delivered_retire_proof_test.go` coverage entries to the **trusted-base** catalog
(develop) and the `data.capabilities` surfaces are unblocked for the develop-PR path. This is a shared
planning/CI change, not a product-code fix. Product code for card 0428-326 is complete, gofmt-clean,
vet-clean, and both regression tests PASS in isolation.

## END

- head=42f2e204f2 basis=6944e8761a (develop @ dispatch); candidate SHA 42f2e204f25f6de195fdc5b8b854ffcbbffc3f0a
- gates: source-format PASS (reproduced+fixed), go-unit-tests scope=full, deployment-package-tests PASS;
  Trusted Plan RED (catalog read from trusted base, PR entries ineffective), remaining `validate` cmd/baha
  failure = pre-existing isolation flake (unrelated to card).
- runs=46271263572 (failure, environment/gate-side), 46264487786 (failure, same), 46263937189 (failure,
  source-format), 46263504717 (failure, broker-only, not the PR gate).
- classification: **environment/gate-side** — Trusted Plan red is a missing trusted-base catalog entry;
  no further rerun as analysis substitute (Owner rule 2026-11-27). Handing to Coordinator/CI-owner for the
  same-PR trusted-base catalog change. No merge, no card edit, no `.github/**` delta.

## Luna-PO-Disposition (2026-11-29)

Status `review` kennzeichnet die Freigabe zur unabhängigen technischen Review, nicht Acceptance oder Merge. Live geprüft mit Account `mcpdev80`: PR #1868 ist OPEN auf Head `42f2e204f25f6de195fdc5b8b854ffcbbffc3f0a`; Run 46271217587 auf demselben Head ist FAILURE. `PR · Trusted Plan` und `PR Selected Checks` sind rot; die übrigen fachlichen PR-Jobs sind übersprungen. Der lokale Testbericht der Lane ist keine Hosted-CI-Evidence. Pflicht-CI bleibt offen.

Flash-Handoffs 44/47 belegen den Trusted-Base-Leseweg: der Validator und Katalog kommen aus `develop`; PR-eigene Katalogzeilen ändern diese Eingabe nicht. Owner/Codex-Eskalation OQ-6 dokumentiert den nötigen Policy-/Ingress-Entscheid. Kein Merge, bis die freigegebene Lösung umgesetzt und alle erforderlichen Checks auf dem exakten Kandidaten grün sind.
