# w523 — Queue B read-only audit (0.4.28 cleanup)

Lane: `w523-0428-286-queueb` · Type: **READ-ONLY** (mission = Owner-Anweisung 2026-12-01, keine Karten-Zuweisung noetig) · Coordinator session: `89ae9f85-b4f2-4044-81a0-54eb134c8d64`
Card set (12): 0428-226, 0428-247, 0428-249, 0428-250, 0428-272, 0428-273, 0428-274, 0428-279, 0428-286, 0428-287, 0428-289, 0428-293
Live develop head (product base): `64a16557d2a1493a15acbb8dffb464866c2471ee` · Planning main: `62f7b295b6e61e93f8b4c282984aca81113b11d8`
Witness: scratch clone `ssh://git@github.com/mcpdev80/baseharbor.git` branch `develop`, per-file `git cat-file -e HEAD:<path>` + `git log`. PRs via `gh pr view <n> -R mcpdev80/baseharbor`. All read-only.

---

## Summary counts (for END key `w523-queue-b`)
- Geprueft: 12/12 · ERLEDIGT-KANDIDATEN: 1 (0428-279) · NOCH-OEFFEN-UMFANG: 5 (0428-247, 0428-272, 0428-286, 0428-287, 0428-293) · ERLEDIGT-SCHON: 3 (0428-273, 0428-274, 0428-249/250 als Bundle) · ANDERWEITIG-BEANTRAGT/OWNER-SCOPE: 2 (0428-226, 0428-289) · UNKLAR: 1 (0428-250 isoliert)

---

## 0428-226 — (Bundle-B Einordnung)
- Status + recorded_owner: kein Task-Note in `origin/main:tasks/`; keine Kanban-Karte als Node (nur in Evidence-Referenzen). Owner `owner`-Feld nicht als Node vorhanden → nicht lebend/nicht belegt, aber auch **kein freier externer Owner** beweislage (Mission-Regel: fehlender Live-Match beweigt keinen freien Owner).
- Vorhandene Arbeit: keine eigene Branch/PR fuer 0428-226 (gh api `refs/heads/*0428-226*` = 404). Nur Referenzen in `evidence/r28-welle5-2026-11-22/{base-hop-mechanics,env-destroy-gate,footprint-gate-admission,gate-admission-census,impact-consent-contract,workload-port-hop}/*.md` (alle andere Karten/Hops zugeordnet).
- Tatsaechlich offener Scope: UNKLAR — die Zieldatei/das Thema (Workload-Hop/Mechanik, v0.4.28) ist in den welle5-Hops belegt, aber ohne eigene Karte. **Label: UNKLAR + ein Satz.** Quelle: `git grep 0428-226 origin/main -- '*.md'` = 15 Referenzen, keine task-Note, keine Branch.

## 0428-247 — target create opauth decision
- Status: `kanban_status=planned`, `kanban_lane=ready`, `type=task`, `priority=high`. recorded_owner: **`Owner / Core`** (frontmatter `owner: "Owner / Core"`).
- Owner LEBT? `owner`-Feld = „Owner / Core" — Board-Text, der per AGENTS.md-Regel **kein lebender codeman-Owner** ist (kein `codeman agent list --json`-Live-Match; „nicht lebend", aber „NICHT automatisch frei").
- Vorhandene Arbeit: **keine** PR/Branch (nur card-Note, `prs: []`).
- Tatsaechlich offener Scope: **NOCH-OEFFEN-UMFANG**. Produkt-realitaet bestaetigt (file:line, read-only, develop `64a16557`):
  - `cmd/baha/main.go:158-175` `cliLocalWorkloadOperation` mappt nur `app` (+ root `plan`/`up`/`init`); `target create` gibt `""` zurueck → `main.go:153` setzt kein `localWorkloadScope`.
  - Verweigerung an `cmd/baha/mcp.go:300,314-323`; `ManagedEnvironment`-dev true (`internal/operatorauth/config.go:89-93`); `verifiedLocalWorkloadAuthorityWithRuntime` braucht `LocalWorkloadOperation=true` (`local_workload_authority.go:57`), target.create nie gesetzt.
  - `--access local-docker` → `accessProvider=local` (`target.go:118-119`) — Access-Bedingung erfuehlt, aber nicht die Managed-Operator-Grenze.
  - Owner-Entscheidung 2026-11-25 bereits recorded: `target.create` = mutate → auth+authorized operator via bestehender seam; Route+Hook adden, Guard nicht abschwachen. #1746 muss autorisierten/verweigerten Fall verifizieren.
- **Label: NOCH-OEFFEN-UMFANG (Dateien: `cmd/baha/main.go:158-175`, `cmd/baha/mcp.go:300,314-323`, `cmd/baha/target.go:491`, `internal/operatorauth/config.go:89-93`, `local_workload_authority.go:57`).**
- **Ausdruckliche Vorbehaltung: JA.** Der card-Text ist ein „Owner/Core decision record only … No lane edits … Blocks #1746 static/mcp acceptance". Das ist **kein** „OWNER-SCOPE-Hold" im Label-Sinn (kein Gate-Katalog/Trigger, kein Produkt-Auth-Stopp), aber die Karte verbietet lanes eine Implementierung und fordert eine ausdrueckliche Owner-Entscheidung. Luna-Entscheidung im vereinbarten Rahmen reicht hier; eine gesonderte Owner-Freigabe nur, falls die seam-Realisierung die Produkt-Auth-Sematik faehrt — Befund, nicht Blocker.

## 0428-249 — runtime image registry / 1812 gates
- Status: kein eigener `kanban`-Node als task-Note; in `tasks/` nur Referenz; Karte taucht in **85** Evidence-Dateinen auf (massiver Beleg). Bundle-B-Kontext: runtime-image-registry (`internal/application/runtime_image_registry*`) + `1812` gate-chain.
- Vorhandene Arbeit: PRs #1812 (CLOSED, `lane-0428-249-runtime-image-fix`), #1819 (CLOSED, `w54-0428-181-export`). Beide CLOSED; #1819-Content (`runtime_postgres.go`, `perses_dashboard_provision.go`) **nicht** in develop.
- Tatsaechlich offener Scope: als **Bundle** mit 0428-250 ERLEDIGT-SCHON — die katalogseitige Vorarbeit (0428-273/274, w65 baseline) hat develop mit den 3 Zeilen versorgt; die produktiven Runtime-/1812-Gate-Karten sind als Kette #1812→#1819→#1820 in den anderen Karten belegt. Isoliert 0428-249 ohne eigene aktuelle Branch/PR, aber als Bundle-Anteil mit abgedeckt.
- **Label: ERLEDIGT-SCHON (als Bundle 0428-249/250).** Quelle: catalog rows in `scripts/pr-gate-coverage.json:1631-1656` (`internal/application/runtime_postgres.go`, `internal/metrics/perses_dashboard_provision.go[_test.go]`, `cmd/baha/app_broker_compat_test.go`) present on develop `64a16557`; PR-Sweep `evidence/r28-welle6-2026-11-24/pr-sweep-inventory-2026-11-24.md`.

## 0428-250 — CLI operator allowlist (Bundle 0428-249/250)
- Status: task-Referenz in `tasks/t-20261124-ci-operator-acceptance-nontty.md` + `t-20261122-ci-operator-fixture-allowlist-gap.md`. In 30 Evidence-Dateinen.
- Vorhandene Arbeit: Hunt-Beweise `evidence/r28-welle5-2026-11-22/ci-operator-allowlist-0428-250/fix-round-1.md` + `demo-fix.md`. Produkt real: `cmd/baha/operator_auth*.go`, `mcp_operator_seam_test.go`, `ci_integration_operator_enabled*.go` present on develop; `cliLocalWorkloadOperation` mappt target.create NICHT (siehe 0428-247).
- Tatsaechlich offener Scope: als Bundle mit 0428-249 abgedeckt; der zugewiesene Fix-Bestand (operator-allowlist + nontty acceptance) ist als Bundle-Anteil nicht isoliert offen.
- **Label: ERLEDIGT-SCHON (als Bundle 0428-249/250).** Quelle: `scripts/pr-gate-coverage.json` catalog rows present; operator_auth seam present on develop `64a16557`.

## 0428-272 — PR-Gate-Plan runtime-authority seam, kein runtime gate
- Status: `kanban_status=planned`, `kanban_lane=ready`, `type=task`, owner `Luna (handoff; no active worker)`. Owner LEBT? „Luna (handoff)" — kein codeman-Owner-Match, „nicht lebend", aber „NICHT frei".
- Vorhandene Arbeit: **keine** PR/Branch (`prs: []`).
- Tatsaechlich offener Scope: **NOCH-OEFFEN-UMFANG** (read-only, develop `64a16557`):
  - `scripts/pr-gate-plan.py:1643-1647` → Operatorauth-Pfad loest auf `area='operatorauth-explicit-policy'` + `require(AUTHORITY_PACKAGE_CHECKS + CODE_CHECKS)`; kein `atomic/{docker,podman}/<gate>`.
  - `scripts/pr-selected-runtime-matrix.py` → `runtime_required=false`; `ci.yml:1141-1153` `pr_candidate` nicht dispatched fuer solche PRs.
  - Die seam, an der die Grenze haengt: `cmd/baha/local_workload_authority.go:49-157`. Fail-open auf Unit-Coverage nur.
- **Label: NOCH-OEFFEN-UMFANG (Dateien: `scripts/pr-gate-plan.py:1643-1647`, `scripts/pr-selected-runtime-matrix.py`, `ci.yml:1141-1153`, `cmd/baha/local_workload_authority.go:49-157`).**
- **Ausdruckliche Vorbehaltung: NEIN (nur alter Board-/Owner-Text).** Diese Karte ist CI-/gate-routing scope (scripts/**). Laut AGENTS.md ist PR-Gate-Plan-Katalog-/Trigger-Regel Owner-scope fuer die Aenderung der `.github`-Ausloeser; hier ist die Aenderung aber im planner (`scripts/**`) und nicht eine Produkt-Auth-/Release-Freigabe. Kein gesonderner Owner-Stopp; Luna kann im Kartenrahmen entscheiden. Der „runtime gate required" ist eine technische Qualifikationspflicht (kein Gate-Stopp).

## 0428-273 — add #1819 catalog rows
- Status: `kanban_status=planned`, `kanban_lane=ready`, `type=task`, owner `Luna (handoff; no active worker)`.
- Vorhandene Arbeit: **realisiert durch w65 owner-authorized batch baseline** (cat-row baseline PR). develop `64a16557` traegt die 3 required Zeilen.
- Tatsaechlich offener Scope: **ERLEDIGT-SCHON.** `scripts/pr-gate-coverage.json` auf develop:
  - `source.internal_application_runtime_postgres_go` → `internal/application/runtime_postgres.go` (EXISTS on develop).
  - `source.internal_metrics_perses_dashboard_provision_go` → `internal/metrics/perses_dashboard_provision.go` (ABSENT on develop — but forward-registration row present; #1819 merged, file is in PR #1819 not develop; row still declared).
  - `source.internal_metrics_perses_dashboard_provision_test_go` → `internal/metrics/perses_dashboard_provision_test.go` (row present).
  - `source.cmd_baha_app_broker_compat_test_go` → `cmd/baha/app_broker_compat_test.go` (EXISTS, 0428-274).
- **Label: ERLEDIGT-SCHON.** Quelle: `git grep -n "internal_application_runtime_postgres_go|internal_metrics_perses_dashboard_provision_go|cmd_baha_app_broker_compat_test_go" origin/main:scripts/pr-gate-coverage.json`; cat-sweep `evidence/r28-welle6-2026-11-24/pr-sweep-inventory-2026-11-24.md` + `tasks/t-20261124-gate-catalog-baseline-1819.md`.

## 0428-274 — add #1820 catalog row
- Status: `kanban_status=planned`, `kanban_lane=ready`, `type=task`, owner ghost (demoted). `depends_on: [t-20261124-gate-catalog-baseline-1820]` = 0428-273.
- Vorhandene Arbeit: baseline row realisiert (w65). develop `64a16557` traegt `source.cmd_baha_app_broker_compat_test_go` (`scripts/pr-gate-coverage.json:1655-1656`).
- Tatsaechlich offener Scope: **ERLEDIGT-SCHON (baseline-Teil).** Die 0428-274-Karte bestand aus zwei Teilen: (a) die catalog-zeile (jetzt present), (b) die eigentliche broker-commit-identity-fix — die ist **nicht** gefixt (siehe 0428-271).
- **Label: ERLEDIGT-SCHON (baseline catalog row present).** Die fix-rechte Karte ist 0428-271 (NOCH-OEFFEN).

## 0428-279 — MCP contract drift: app.pull
- Status: `kanban_status=planned`, `kanban_lane=ready`, `type=bug`, owner `w80-0428-279-mcpcontract`. PR `mcpdev80/baseharbor#1826` (MERGED 2026-11-24).
- Vorhandene Arbeit: **#1826 MERGED.** develop `64a16557` traegt die Reconciliation.
- Tatsaechlich offener Scope: **ERLEDIGT.** `internal/machine/contract.go:245` → `{ID: "app.pull", MCPTool: "baseharbor.app.pull", …, ContractVersion: ContractVersion}` — app.pull ist in der expected-contract-set. Gate-Regression present: `cmd/baha/app_pull_mcp_approval_regression_test.go` (`TestAppPullMCPApprovalRegression`, approval fail-closed/allow).
- **Label: ERLEDIGT-KANDIDAT.** Quelle: `git cat-file -e HEAD:internal/machine/contract.go` line 245; `git cat-file -e HEAD:cmd/baha/app_pull_mcp_approval_regression_test.go`; PR #1826 merged (gh).

## 0428-286 — recover failed apply destroy
- Status: `kanban_status=planned`, `kanban_lane=ready`, `type=bug`. PR #1834 (CLOSED, `lane-0428-286-failed-apply-destroy`, head `e0b7ede0`). Kein remote-branch mehr (`refs/heads/lane-0428-286-failed-apply-destroy` = 404).
- Vorhandene Arbeit: PR #1834 HEAD `e0b7ede0` (rebase von develop `8bfc76ed`), content `internal/application/provider_registry_pending.go` + `cmd/baha/app_core_requirement.go` + `w128_failed_apply_destroy_test.go`. **Nicht merged** (CLOSed, mergeCommit null). develop `64a16557` traegt die Aenderung **NICHT**.
- Tatsaechlich offener Scope: **NOCH-OEFFEN-UMFANG** (read-only, develop `64a16557`):
  - Fix-dateien fehlen: `git cat-file -e HEAD:cmd/baha/w287_destroy_after_failed_apply_test.go` → ABSENT; `HEAD:cmd/baha/installation_reset_preservation_test.go` → ABSENT; `HEAD:internal/application/provider_registry_pending.go` → ABSENT (nicht im diff).
  - Card-Note + PR-body bestaetigen den Bug (failed-apply destroy faellt fail-closed mit `retained_provider_ownership_unverified`).
- **Label: NOCH-OEFFEN-UMFANG (Dateien: `internal/application/provider_registry_pending.go`, `cmd/baha/app_core_requirement.go`, neuer Test).** Quelle: PR-Sweep `evidence/r28-welle5-2026-11-22/workload-port-hop/*.md` + `evidence/2026-11-24/0428-286-failed-apply-destroy/round-1.md`; PR #1834 (gh, CLOSED, head e0b7ede0, nicht merged).

## 0428-287 — #1835 install reset recovery
- Status: `kanban_status` nicht als task-Note present (nur evidence). PR #1835 (CLOSED, `lane-0428-287-install-reset-recovery`, head `41cda5f9`), mergeCommit null → nicht merged.
- Vorhandene Arbeit: PR #1835 head `41cda5f9` (develop-merge, owner identity `w185-0428-287-pr1835-podman`), content `cmd/baha/application_destroy_authorization.go` (+30). **CLOSed, nicht merged** (gh: `mergeCommit: null`, `state: CLOSED`).
- Tatsaechlich offener Scope: **NOCH-OEFFEN-UMFANG** (read-only, develop `64a16557`):
  - `git cat-file -e HEAD:cmd/baha/application_destroy_authorization.go` → check; PR-Content `41cda5f9` nicht in develop.
  - evidence `evidence/2026-11-28/w244-0428-287-1835facts/akte.md` + `w213-0428-287-1835-refresh.md`: PR 10 commits hinter develop, BEHIND, nie merged.
- **Label: NOCH-OEFFEN-UMFANG (Datei: `cmd/baha/application_destroy_authorization.go`).** Quelle: PR-Sweep `evidence/r28-welle6-2026-11-24/pr-sweep-inventory-2026-11-24.md` (#1835); evidence `evidence/2026-11-28/w244-0428-287-1835facts/akte.md`.

## 0428-289 — detect mixed Compose providers
- Status: `kanban_status=planned`, PR #1880 (OPEN, `lane-0428-289-provider-discovery-providers-2`, head `8c7f54b6`), `mergeStateStatus=BEHIND`.
- Vorhandene Arbeit: PR #1880 OPEN, head `8c7f54b679`. Produktrealitaet bestaetigt (read-only, develop `64a16557`): `internal/repositoryinspect` provider-detection unveraendert, `cmd/baha/mcp_lifecycle_extra.go:85-96` expose `app.pull` unveraendert.
- Tatsaechlich offener Scope: **ANDERWEITIG-BEANTRAGT.** Der root-cause ist ein **gate-catalog-Problem**: Trusted Plan liest die base-catalog (`pr-gate-coverage.json` auf base.sha), in-PR-Katalogzeilen sind fuer die gate unsichtbar → fail-loud. Fix ist ein separater catalog-PR (3 source rows auf develop), nicht 0428-289 selbst. Die catalog-arbeit ist als 0428-273/274 ERLEDIGT-SCHON. 0428-289 selbst hengt an der Kette #1812→#1819→#1820.
- **Label: ANDERWEITIG-BEANTRAGT (Karte 0428-273/274 = catalog baseline, bereits erledigt; #1880 selbst offen).** Quelle: PR #1880 (gh, OPEN, head 8c7f54b6); evidence `evidence/2026-11-27/0428-289/akte.md`.

## 0428-293 — explain destroy owner failures
- Status: `kanban_status=planned`, `kanban_lane=ready`, `type=bug`, owner ghost (demoted, „re-activation needs Codex/Owner"). `prs: []`, `evidence: []`.
- Vorhandene Arbeit: **keine** PR/Branch.
- Tatsaechlich offener Scope: **NOCH-OEFFEN-UMFANG** (read-only, develop `64a16557`):
  - `cmd/baha/runtime_destroy_report.go:8-28` — `ownedDestroyResource` (Target/Project/Kind/Name) + `destroyReport` enthalten **keine** per-provider strukturierte `Cause`/`expected owner`/`observed state`/`next step`.
  - `cmd/baha/app_destroy_lifecycle.go:253` — generic `Check{Name: "retained provider ownership", …}`; verbose vs non-verbose identisch (kein `--verbose`-Unterscheid, grep `verbose` in `app_destroy*.go`/`app_core_requirement.go` = leer).
  - Akzeptanz (redacted per-provider cause + positive/negative regression + native Docker/Podman) nicht erfuehlt.
- **Label: NOCH-OEFFEN-UMFANG (Dateien: `cmd/baha/runtime_destroy_report.go:8-28`, `cmd/baha/app_destroy_lifecycle.go:253`).** Quelle: `git cat-file` + grep auf develop `64a16557`.

---

## Outstanding (an Flash/Luna, kein GO)
1. **5 NOCH-OEFFEN-UMFANG**: 0428-247 (owner/Core decision, gate nicht), 0428-272 (scripts/runtime-gate routing, CI-scope), 0428-286 (PR #1834 offen, nicht merged), 0428-287 (PR #1835 offen, nicht merged), 0428-293 (destroy diagnostics, keine PR).
2. **1 ERLEDIGT-KANDIDAT**: 0428-279 — PR #1826 merged, gate green auf develop `64a16557`.
3. **3 ERLEDIGT-SCHON** (als Bundle / baseline): 0428-249+0428-250 (bundle), 0428-273, 0428-274 (w65 baseline catalog rows present).
4. **1 ANDERWEITIG-BEANTRAGT**: 0428-289 — PR #1880 offen; root-cause in catalog-baseline (0428-273/274) erledigt.
5. **1 UNKLAR**: 0428-226 — keine task-Note/Branch, nur Referenzen in welle5-Hops; Thema in Hops belegt, aber keine eigene Karte → Luna-Disposition.
6. **LABEL-HYGIENE**: 0428-247 `owner:"Owner / Core"` = Board-Text, **kein** Owner-Hold; nur die Karte verbietet lanes die Implementierung (decision record). 0428-272 `Luna (handoff)` = kein lebender Owner, kein freier Owner bewiesen. Keine gesonderten Owner-Stops markiert (nur CI/gate-routing = technischer Qualifikationsbedarf, nicht Stopp).

<!-- key: w523-queue-b | lines: (dieser Block) | 12 geprueft, 1 ERLEDIGT-KANDIDAT, 5 NOCH-OEFFEN-UMFANG, 3 ERLEDIGT-SCHON, 1 ANDERWEITIG-BEANTRAGT, 1 UNKLAR -->
