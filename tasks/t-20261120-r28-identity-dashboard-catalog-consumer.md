---
id: t-20261120-r28-identity-dashboard-catalog-consumer
card_number: 0428-181
card_short_title: identity catalog consumer
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: ""
kanban_title: 0428-181 · identity catalog consumer
priority: ""
depends_on: [t-20261114-r28-perses-datasources, t-20261124-gate-catalog-baseline-1819]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1996"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
kanban_followup_needed: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/47271640153", "https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144835865785", "https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144836587009", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-20/codex-review-wave/1650-0428-078-r7.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle5-2026-11-24/w54-0428-181-export/0428-181-evidence.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/luna-wait-reconcile.md", "https://github.com/mcpdev80/baseharbor/pull/1819", "https://github.com/mcpdev80/baseharbor/pull/1820", "https://github.com/mcpdev80/baseharbor/actions/runs/46183163003", "https://github.com/mcpdev80/baseharbor/actions/runs/48426109217"]
---

- [ ] t-20261120-r28-identity-dashboard-catalog-consumer · Identity dashboard catalog has zero production consumers (P4 of review 1650) #task #release/v0-4-28 #status/active #view/active #kind/bug
    <!-- generated:card -->
    **PR:** [baseharbor#1996](https://github.com/mcpdev80/baseharbor/pull/1996)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144835865785), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144836587009), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-20/codex-review-wave/1650-0428-078-r7.md), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle5-2026-11-24/w54-0428-181-export/0428-181-evidence.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/luna-wait-reconcile.md), [proof 7](https://github.com/mcpdev80/baseharbor/pull/1819), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1820), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/46183163003), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/48426109217)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261114-r28-perses-datasources](t-20261114-r28-perses-datasources.md), [t-20261124-gate-catalog-baseline-1819](t-20261124-gate-catalog-baseline-1819.md)  
**Required by:** [t-20261114-r28-perses-dashboard-identity](t-20261114-r28-perses-dashboard-identity.md)  
**Priority:** not set  
**PRs:** [baseharbor#1996](https://github.com/mcpdev80/baseharbor/pull/1996)  
**Source:** 
<!-- /generated:links -->

## Found by bug hunt H-103 (funded from card t-20261117-hunt-signals-103, AGENTS 3.3.5 finding-to-card duty)

CODEX-REVIEW of PR #1650 (evidence/r28-welle4-2026-11-20/codex-review-wave/1650-0428-078-r7.md, P4) found that git grep at the candidate head shows no production call site for PersesIdentityDashboardAvailability / identityDashboardCatalog - every use is inside the new tests. The reviewer states plainly: a test-only golden is not a release proof. 0428-078 asked whether to widen her write-set into internal/capability/perses_selection.go or internal/application/perses_runtime.go; the coordinator refused both (perses_selection.go is closed by owner ruling, and #1684 is live in perses_runtime.go), and shrank her PR to the predicate-only write-set the owner already ruled.

## Acceptance

1. Wire the catalog into the Perses provision/export path that actually runs, so a dashboard is emitted only for a verified current signal.
2. Byte/hash-stability proof against the pinned Perses schema or a real export (not a hand-written fixture).
3. If the catalog stays unwired for this release: remove it from the tree in a follow-up commit, and record that decision here so no dead 500-line package ships.

## Boundaries

internal/metrics/** plus the one call site in internal/application/perses_runtime.go or internal/capability/perses_selection.go needed to attach it. SEQUENCING: wait until 0428-083 (#1684) is merged, because it writes the same file; if it is still open, this card stays blocked - owner ruling 2026-11-20.

## Premise corrected by the coordinator (2026-11-20, measured, status unchanged)

The card text says the catalog "exists but is unwired". Measured on develop `f5ce95afce1c` both files are ABSENT:

```
git cat-file -e refs/heads/tmp-dev3:internal/metrics/perses_identity_dashboards.go  -> FEHLT
git cat-file -e refs/heads/tmp-dev3:internal/metrics/perses_identity_witness.go      -> FEHLT
```

They are absent because the owner's 0428-078 takeover removed the zero-consumer catalog from PR #1650 (the witness stayed,
with its consumer at `cmd/baha/app_status_result.go:343`), and #1650 is not merged. Acceptance item 3 ("remove it from the
tree") is therefore already satisfied and is NOT the work. The work is item 1 in its full form: add the catalog AND its
consumer in one card, so the tree never again carries a dashboard file that nothing calls.

Declared dependency `t-20261114-r28-perses-datasources` (#1684): that PR is open and its lane is writing
`internal/application/perses_runtime.go` - the file this card's call-site work would also touch. Start here only after #1684
lands, or report the conflict instead of editing the same file twice (AGENTS 4.3).

Dep-free now (#1810 probe merged 951014e9; 0428-083 on develop). w54 dispatched: wire PersesDashboardCatalog/identity selection witness into production provision/export path in internal/application/perses_runtime.go + regression proving keycloak identity dashboard reaches Perses. Write-set CONSTRAINED to perses_runtime.go; MUST NOT edit internal/metrics/perses_dashboards* / app_status_result.go (#1650/w078 owns them) — post QUESTION if needed there. This is the Option-A full-delivery consumer #1650 depends on. no merge; no Codex.

Design decision made (contract silent on export target): Option 1 — provisioning/dashboards/ under providers/management-ui/perses (mirrors globaldatasource/), registered via config.yaml file provider so Perses LOADS them; gated by #1810 PersesBackendAnswersStatusNow + identity witness. Option 2 rejected (Owner Option-A = real delivery, not status-only). Write-set constrained vs #1650/w078. Documented in evidence for Owner/CODEX review. exact-head Hosted; no merge; no Codex.

Owner keeps PR open; coordinator books accepted/closed only on owner exact-diff accept+merge. Target-bound ruling is the linchpin for #1819 + #1818.

TARGET-BOUND RESOLVED (owner question ruled target-bound, secure-by-design; matches coordinator recommendation). Head 69f76b94: exact canonical Keycloak source selector + documented http_server_requests_seconds_count, REAL production eligibility path + fail-closed witness regression (replaces :353 unqualified query + direct-projection bypass). Next: lane marks PR ready -> full hosted checks. Once green -> Owner exact-diff accept+merge #1819 (producer), THEN #1818 (consumer) dependency satisfied. No merge (frost).

Exact JSON entries are in run 45320885286 Trusted Plan log (the error prints them). Owner: file a #1817-style catalog PR; then w54 rebases + reruns.

Rebased onto develop 90086a1f9, head ff261fce9 terminal-green (18 PASS/0 FAIL), MERGEABLE. Handed to CODEX-REVIEW+MERGE. target-bound producer; keycloak-identity NOT in observability catalog.

CODEX-REVIEW verdict CHANGES REQUESTED (not merged, develop 90086a1f9). RC1: producer-path fail-closed regression (unqualified identity witness -> no keycloak-identity.json, via persesDashboardProvisionForLifecycle). RC2: byte/hash stability proof vs pinned Perses schema / real export in CI. Correction round on w54.

RC1+RC2 correction landed: head 92ce49501 terminal-green (18 PASS/0 FAIL) on base develop 05ef48536. Re-handed to CODEX-REVIEW+MERGE (verify producer-path fail-closed regression + byte/hash stability proof).

CODEX re-review: RC1+RC2 fixes correct (run 45375290795) but head 92ce49501 behind develop 05ef48536 (#1821 merged). w54 rebase-onto-05ef48536 + rerun + link RC2 run/hash on card.

## Current PR state — 2026-11-30

GitHub confirms [#1819](https://github.com/mcpdev80/baseharbor/pull/1819) CLOSED without merge at head `b3c5055ad2566b639c2b0d4f4c2848b045221ebf` on 2026-11-27. The historical wait text referring to an open, behind head is no longer actionable. Compare its implementation and card acceptance against current develop and related open Perses work, including #1855 and #1818, before choosing a successor or declaring completion; overlap has not yet been established. No acceptance, duplicate dispatch or change to those PRs is implied.

## Content-successor review — 2026-11-30

Independent read-only comparison identifies open [#1820](https://github.com/mcpdev80/baseharbor/pull/1820) head `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97` as the explicit content successor of closed #1819 head `b3c5055ad2566b639c2b0d4f4c2848b045221ebf`: the closure comment records four identical changed file blobs. Despite its broker title, its actual diff contains the Perses consumer, lifecycle hook, tests and workflow. Current develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` does not contain that provisioner. #1818 and #1855 do not themselves provide the consumer. Before acceptance, reconcile #1820 with current develop and verify target-scoped authorization against the #1855 witness, relevant tests, independent review and exact required CI. Run [46183163003](https://github.com/mcpdev80/baseharbor/actions/runs/46183163003) failed on the historical head. The related broker task 0428-271 remains separately open; the current #1820 content does not establish its implementation. No owner/status change or product mutation is implied.


## Queue disposition — 2026-12-02

This Ready entry is stale for worker dispatch. Preserve all existing PRs, branches and evidence; the recorded dependency/overlap hold must resolve before the card returns to Ready. No code or CI action taken.

## Preserved dependency record

[Core #1820](https://github.com/mcpdev80/baseharbor/pull/1820) is the existing successor for this requirement. Its exact head `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97` changes the Perses dashboard provisioner and test, the Postgres Apply path, and the Owner-scoped runtime workflow. Broker build identity is tracked by 0428-271 with its own separate candidate. The [exact hosted run](https://github.com/mcpdev80/baseharbor/actions/runs/46183163003) failed the Docker and Podman connectivity, full-destroy, policy and reconciliation checks. Synchronize #1820 normally to current develop, preserve the Owner workflow scope, and requalify the affected checks before independent acceptance.

## Live PR fidelity correction — 2026-12-04

The current Core `develop` head is `c84345c08f3077f2d9d574aaee8effecb3736e96`. GitHub reports #1819 closed with `merged=false` at head `b3c5055ad2566b639c2b0d4f4c2848b045221ebf`; #1820 remains open at `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97`. Although #1820's title/body identify Broker Build Identity, the live PR file API shows the same four paths and identical resulting blob SHAs in both PRs: `.github/workflows/pre-release-runtime-suite.yml` (`05115bb15ea54f10bf438883132f02b634335147`), `internal/application/runtime_postgres.go` (`c6128bc343c502b0e6124c39e90f1ee7799380f0`), `internal/metrics/perses_dashboard_provision.go` (`8a532f5154b440c0964465aa6ea95619382c3133`), and `internal/metrics/perses_dashboard_provision_test.go` (`5813ce3a8c42453d2b1b3ec4589b5dd6d604e9cf`). #1820's file list contains no `cmd/baha/app_broker_compat_test.go`; run [46183163003](https://github.com/mcpdev80/baseharbor/actions/runs/46183163003) failed on this exact head. Neither PR is accepted product delivery. Their links remain in evidence for traceability, not as active PR assignments. The actual dependency is datasource readiness plus accepted catalog coverage in 0428-273; Broker Identity 0428-271 is independent. Wait for a newly selected, exact current-develop consumer candidate and qualify it before resuming this card.


## Current active candidate — 2026-12-04

Core #1820 is open at exact head `3f0c09d3e2af650b8a77717e7dec50e9ccf39e3e` with run base `develop` `e2d6abec6ee343a7acb40c553b129eba4c58620b`. Hosted run [47271640153](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153) remains in progress. `PR · Native · native/docker/perses-runtime-smoke` job [144836587009](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144836587009) failed: `TestPersesRuntimeSmokeDockerIsolated` passed, then `TestPersesDashboardImportDockerIsolated` failed while reading the lifecycle-projected dashboard resource because `keycloak-identity.json` is missing from the namespaced provisioning/dashboard root after normal `EnsureRuntime` succeeded. The retained-snapshot finding is separate and historical; it is not the cause of this job. Other affected Go, native Docker/Podman data-capabilities, selected Docker/Podman data-capabilities, and Docker observability jobs were still running at this snapshot. No acceptance or product completion is claimed. The candidate contains two native fixture corrections and the Perses gateway import change. 0428-078 retains the separate live Keycloak PromQL proof.


## Additional exact-head failures — 2026-12-04

On the same Core #1820 head `3f0c09d3e2af650b8a77717e7dec50e9ccf39e3e`, run [47271640153](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153) has two confirmed failures so far. The [Affected Go packages job 144835865785](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144835865785) fails `TestPersesDashboardProvisionWritesEligibleDashboard` because the expected dashboard projection is missing. The [Docker Perses runtime smoke job 144836587009](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144836587009) independently reports the same missing `keycloak-identity.json` in the namespaced provisioning/dashboard root after normal `EnsureRuntime`; its preceding runtime smoke test passes. `PR Selected Checks` remains queued, so the aggregate is not terminal. The candidate remains active and unaccepted.

The [required check](https://github.com/mcpdev80/baseharbor/actions/runs/47271640153/job/144849515501) ended in failure. In this candidate, the metrics package registers the dashboard callback in a separate pointer from the one read by application startup. The verification code also looks up Prometheus in the default namespace instead of the deployment namespace. Both paths remain under correction in #1820.

## Development reset disposition

[#1820](https://github.com/mcpdev80/baseharbor/pull/1820) still points to `3f0c09d3e2af650b8a77717e7dec50e9ccf39e3e` with a failed required check. The card returns to Planned while the existing PR remains open under the overlap hold. The accepted 0428-083 datasource and 0428-273 catalog work are available. The next consumer candidate still has to exercise the target-scoped projection from normal startup. 0428-078 remains downstream of this consumer.

## Ready lane return — 2026-12-10

The recorded follow-up is resolved by the exact current candidate, with no acceptance claim: #1996 at head `9c3c8211b30da38a8312e2985811440a93053f32` sits directly on current develop `950760540` (MERGEABLE) and uses the accepted native datasource selector path. Terminal-green hosted run [48426109217](https://github.com/mcpdev80/baseharbor/actions/runs/48426109217) on that exact head: `TestPersesDashboardImportDockerIsolated` and `TestPersesRuntimeSmokeDockerIsolated` pass — the lifecycle-projected `keycloak-identity.json` now arrives after normal `EnsureRuntime` — and `internal/metrics` is ok in Affected Go packages. Next step: independent review and Owner exact-diff accept+merge of #1996 against the recorded acceptance; the card returns to the Ready lane for that qualification path.

## Regular transition to In Progress — 2026-12-10

Card moves from Ready to In Progress for the regular qualification path. The existing green CI on PR #1996 remains technical proof only and does not constitute business acceptance. This transition prepares the card for independent Cloud review without merging the product PR or the Plan PR. Next step: separate Cloud review performs independent qualification.

<!-- public-workflow:begin -->

## Aktueller Stand

- Perses beim regulären Start mit Dashboard-Provisioning versorgen.
- serviceaccess darf dafür im bestehenden PR angepasst werden. Authentifizierung und Verschlüsselung bleiben erhalten.
- Abnahme: Das Dashboard ist nach regulärem Start über den vorgesehenen autorisierten Zugriff erreichbar.

<!-- public-workflow:end -->
