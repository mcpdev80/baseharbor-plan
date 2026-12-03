---
id: t-20261120-gate-catalog-ci-fast-check
card_number: 0428-205
card_short_title: "Gate catalog: ci-fast-check"
type: bug
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: blocked
kanban_lane: blocked
kanban_summary: Re-qualify the already-landed v0.4.28 ci-fast-check route on the current BaseHarbor develop head and publish exact-run evidence.…
kanban_title: "0428-205 · Gate catalog: ci-fast-check"
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1746", "mcpdev80/baseharbor#1761", "mcpdev80/baseharbor#1771", "mcpdev80/baseharbor#1774"]
sources: []
blocker: "The exact-head hosted qualification run 47066319793 selected atomic/static/ci-fast-check (static_count=1), but the Static matrix job was skipped with zero execution steps. The gate cannot be qualified until the owner-held pre-release matrix-expansion repair is accepted."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/44943804395", "https://github.com/mcpdev80/baseharbor/actions/runs/44944570763", "https://github.com/mcpdev80/baseharbor/pull/1746", "https://github.com/mcpdev80/baseharbor/actions/runs/47066319793"]
kanban_repository: mcpdev80/baseharbor-plan
kanban_scope: [evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md]
kanban_acceptance: ["Read the current BaseHarbor develop SHA and verify that atomic/static/ci-fast-check is registered for v0.4.28, dispatched by pre-release-runtime-suite, and uses scripts/ci-fast-check.sh as its sole test-selection source.", Run the existing supported static ci-fast-check route against the exact recorded develop SHA. The run must execute the uncatalogued-test regression and demonstrate its expected missing-catalog-ID failure behavior within the regression harness., "Record the exact test ID, catalog row, workflow trigger, candidate SHA, run URL, and actual outcome. Do not rely on historical PR #1746 evidence.", "Write only the specified evidence file in baseharbor-plan and publish it after python3 scripts/plan.py render and python3 scripts/plan.py check pass. Do not modify product code, workflows, or open a replacement PR."]
blocked_by: [t-20261203-pre-release-static-matrix-expansion]
---

- [ ] t-20261120-gate-catalog-ci-fast-check · 0428-205 · Wire ci-fast-check into the release gate catalog #task #release/v0-4-28 #status/blocked #view/blocked #area/ci #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1746](https://github.com/mcpdev80/baseharbor/pull/1746), [baseharbor#1761](https://github.com/mcpdev80/baseharbor/pull/1761), [baseharbor#1771](https://github.com/mcpdev80/baseharbor/pull/1771), [baseharbor#1774](https://github.com/mcpdev80/baseharbor/pull/1774)  
    **Blocker:** The exact-head hosted qualification run 47066319793 selected atomic/static/ci-fast-check (static\_count=1), but the Static matrix job was skipped with zero execution steps. The gate cannot be qualified until the owner-held pre-release matri…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/44943804395), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/44944570763), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1746), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47066319793)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Blocker follow-ups:** [t-20261203-pre-release-static-matrix-expansion](t-20261203-pre-release-static-matrix-expansion.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1746](https://github.com/mcpdev80/baseharbor/pull/1746), [baseharbor#1761](https://github.com/mcpdev80/baseharbor/pull/1761), [baseharbor#1771](https://github.com/mcpdev80/baseharbor/pull/1771), [baseharbor#1774](https://github.com/mcpdev80/baseharbor/pull/1774)  
**Source:** 
<!-- /generated:links -->

## Owner decision — 2026-11-21

Eigentümer-Entscheidung 2026-11-21: Umfang von 0428-208 zweckgebunden erweitert auf den echten Pre-Release-Dispatcher `.github/workflows/pre-release-runtime-suite.yml:264-270` plus die zugehörige Dispatch-Verkabelung; keine anderen .github-Dateien. Vollständige Registrierung behalten (Katalog-Eintrag + Workflow-Eintrag + Gate-Nachweis im selben PR). Umsetzung läuft unter PR #1746; der veraltete Verweis auf den lokalen Kandidaten fa b709a45 ist zu streichen. Zusätzlich freigegeben: ein einzelner zsh-Installationsschritt in pre-release.yml, zweckgebunden für #1746, keine Ausweitung auf den normalen CI-Pfad.

The authorization is retained here as the decision record. The canonical `blocker` field is empty while the card is waiting, as required by the planning schema.

## Goal

Re-qualify the already-landed v0.4.28 `ci-fast-check` route on the current BaseHarbor `develop` head and publish exact-run evidence. This follow-up makes no product changes.

## Scope

- Read-only inspection of current `develop` catalog and dispatch wiring for `atomic/static/ci-fast-check`.
- The only write is `evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md` in baseharbor-plan.
- Do not edit product files or workflows, reuse closed PR #1746, or create a replacement PR.

## Acceptance

- Record the current `develop` SHA and confirm the v0.4.28 catalog row and dispatch route use `scripts/ci-fast-check.sh` as the sole test-selection source.
- Run the existing supported static `ci-fast-check` workflow route on that exact SHA. The run must execute the uncatalogued-test regression and its expected missing-catalog-ID behavior.
- Record the exact test ID, workflow trigger, candidate SHA, run URL, and actual outcome. Historical PR #1746 evidence does not qualify.
- Publish the evidence after `python3 scripts/plan.py render` and `python3 scripts/plan.py check` pass. No code PR or product CI changes are part of this follow-up.

## Test binding

| Attribute | Value |
| --- | --- |
| Required check | Existing static `ci-fast-check` workflow route |
| Test identifier | `ci-fast-check` uncatalogued-test regression |
| Route | Existing `pre-release.yml` `workflow_dispatch` static gate route (`only_gates=atomic/static/ci-fast-check`), which dispatches `pre-release-runtime-suite.yml`; the `targeted-demo-acceptance` static route is unavailable on the current heads because its reusable `Atomic Acceptance Gate` workflow has no retrievable runs on either candidate repository |

## Current handoff — 2026-11-22

- PR [#1746](https://github.com/mcpdev80/baseharbor/pull/1746), exact head `9ddcde356e9ed452ddbf00440ab8189add586d3e`.
- PR CI run [#44942308935](https://github.com/mcpdev80/baseharbor/actions/runs/44942308935): SUCCESS.
- New standalone `ci-fast-check` gate [#44943804395](https://github.com/mcpdev80/baseharbor/actions/runs/44943804395): SUCCESS on that exact head.
- Full Pre-Release run [#44944570763](https://github.com/mcpdev80/baseharbor/actions/runs/44944570763): FAILURE; existing static gates `shell-ux`, `init`, `config-matrix` and `mcp` failed. This does not satisfy the positive proof for the full suite.
- The uncatalogued-gate negative regression is part of `scripts/ci-fast-check.sh`; the exact-head Release Suite gate run #44943804395 executed that script successfully on this same candidate. The standalone run therefore covers the negative selector test at the current head; the full-suite positive proof remains incomplete.
- The local unpublished candidate `fab709a45` is withdrawn and is not an acceptance candidate.
- Scope review: the current `pre-release.yml` diff installs both `zsh` and `fish` in one cli-3 setup step. The Owner authorized a single zsh installation step; Coordinator must confirm that the fish addition is already covered by that authorization or narrow it before merge. `ci.yml` remains unchanged.

EIGENTUER-ENTSCHEID UMGESETZT: der additive hop/recheck ist aktiv auf einer worker-lane (ffe7611b, frei nach ihrem halte-auftrag zu 1762) INNERHALBST der bestehenden vollmacht, ohne neue .github-vollmacht. ABHAENGIGKEIT ERLEDIGT UND UMGEZOGEN, gemessen: die karte zeigte depends_on auf t-20261120-r28-cli-shard-operator-env (0428-198); 0428-198 ist closed/superseded durch t-20261121-develop-full-suite-red (0428-223), und 0428-223 ist closed mit resolution accepted. Ihre wart-war damit GEOEFFNET - depends_on steht jetzt auf der acceptierten karte (plan bf5403c6c). ZWEITER PUNKT, von ihm verlangt: in .github/workflows/pre-release.yml steht im diff 'sudo apt-get install --no-install-recommends -y zsh fish' plus zwei echo-zeilen; die karte deckt NUR EINEN zsh-schritt, fisch ist nicht genannt - die lane muss die zeile auf zsh einschraenken ODER mit datei:zeile eine bestehende autorisierung belegen, sonst nichts. rueckstand 29 commits, additiver hop auf develop 8629450ef3c, danach EIN durchgang mit den vier static-job-ids (config-matrix, shell-ux, mcp, init) als zeugen - skipped ist kein beleg. HINWEIS INTEGRATION: karte 0428-208 eroeffnet denselben PR 1746; 0428-205 ist die INTEGRATIONS-karte, 0428-208 bleibt der zensus-verweis (gate-deckung), damit niemand zwei schreiber annimmt.

cli-3-failure 45027607903 = workflow-ref-Fehler (main statt kandidat), nicht #1746. Berichtigter Durchgang 45028181619 (ref lane-0428-208, workflow-head 887058a6) aktiv. target.create auth weiterhin separater, ungeklaerter blocker.

0428-249 owner-freigabe dokumentiert (plan-main 624d2e76): genau EIN eng begrenzter ursachenfix-PR fuer die pre-release dateien; .github ci.yml + normaler CI-pfad AUSGESCHLOSSEN; exakter PR-head braucht gruen docker+podman LIGHT runtime gates. Schwere diagnose -> GEHT AN CODEX (runner session), NICHT an einen worker. Karte auf planned (ready in v0.4.28), erst active wenn echte Codex-session die technische ursachenpruefung uebernimmt. Dateigrenze exakt einhalten.

## PO-Disposition — 2026-11-30

Do not dispatch a worker. PR #1746 is closed without merge, and the task's recorded full Pre-Release run failed. The remaining .github/workflows/pre-release* scope is Owner-controlled; keep this card waiting for an Owner-designated continuation and current candidate. This is not a reason to bypass release or CI gates.


2026-12-02 Live-Abgleich: #1746 CLOSED, #1761/#1771/#1774 MERGED. Der Task-Handoff verlangt eine Owner-designierte Fortsetzung für den verbleibenden .github Pre-Release-Umfang; bis zu einem aktuellen Owner-Kandidaten bleibt die Karte wait.

## Owner disposition — 2026-12-02

The Owner reactivated this card and re-scoped it to requalify the gate already present on `develop`, superseding the earlier no-dispatch hold. PR #1746 remains closed and must not be reused. The gate's implementation and CI wiring are not to be edited by this follow-up; exact current-head run evidence and all required outcomes remain mandatory.

## Handoff — 2026-12-02 (worker session 51357fef, card 0428-205)

- Evidence file: evidence/r28-welle8-2026-12-02/ci-fast-check-requalification.md (repository-relative path).
- Candidate: BaseHarbor `develop` head `df7b974c0a3c4dc67d7595465f27bc710509acb8`; catalog row, dispatch branch and sole test-selection source verified read-only at that exact SHA.
- Executed test-identity route: `bash scripts/ci-fast-check.sh` at the candidate head, which ran the uncatalogued-test regression `scripts.test_pre_release_check_plan.ReleaseCheckPlanTests.test_uncatalogued_static_gate_fails_with_id_and_fix` together with the full module suite (exit 0); retained log `/home/marcel/tmp-ops/ci-fast-check-develop-df7b974c-full.log`.
- The card's Test-binding route, `targeted-demo-acceptance` static dispatch, reached the exact head in hosted runs [#46977554024](https://github.com/mcpdev80/baseharbor/actions/runs/46977554024) and [#46978182883](https://github.com/mcpdev80/baseharbor/actions/runs/46978182883), but its `Validate gate resource declaration` step never reaches `Run static gate` on the `workflow_dispatch` path because the dispatcher supplies no `TAG`; the regression therefore executed in the direct gate-script run at the exact head instead (see the evidence file for the step-level record).
- Hosted `pre-release.yml` `workflow_dispatch` attempts at the exact head completed with the `Static · ci-fast-check` matrix job skipped despite `static_count=1` (runs 46965841644, 46966865553, 46967264434, 46974020997, 46979526957); root-cause analysis and non-warranted-route exclusion are recorded in the evidence file. Per the Owner disposition no product or workflow files were edited and no PR was opened.
- `python3 scripts/plan.py render` and `python3 scripts/plan.py check` pass on this handoff commit.

## Technical blocker handoff — 2026-12-03 (claim 674b4bf9-17fa-46ce-811d-ca0390537893)

- The evidence-only acceptance work was completed at develop `567b072639f163c286646979d092f4fa5bd27777`: catalog, dispatch, sole test source and the uncatalogued-gate regression were verified; the regression passed in `scripts/ci-fast-check.sh`.
- Hosted exact-head run [47066319793](https://github.com/mcpdev80/baseharbor/actions/runs/47066319793) executed Source Plan/Qualified and all runtime gates successfully, but skipped `Static · ${{ matrix.gate }}` with zero steps while `static_count=1`.
- The remaining matrix expansion defect is outside this card's evidence-only scope. No product/workflow files were edited and no CI was started as part of this Planning disposition.
- Follow-up: [0428-425](t-20261203-pre-release-static-matrix-expansion.md) owns the exact pre-release workflow defect. Its workflow write scope remains Owner-held pending explicit release of that scope.
