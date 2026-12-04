---
id: t-20261116-r28-bug-destroy-diagnostics
card_number: "0428-293"
card_short_title: "Explain destroy owner failures"
type: bug
areas: [lifecycle]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: baha app destroy --yes --verbose printed the same generic retained provider ownership error as nonverbose; neither affected…
kanban_title: 0428-293 · Explain destroy owner failures
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1928]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1928", "https://github.com/mcpdev80/baseharbor/actions/runs/46695403323", "https://github.com/mcpdev80/baseharbor/actions/runs/46794483848", "https://github.com/mcpdev80/baseharbor/actions/runs/46800480087", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-293-codex-review.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46822765160", "https://github.com/mcpdev80/baseharbor/actions/runs/46832131657", "https://github.com/mcpdev80/baseharbor/actions/runs/46855632560", "https://github.com/mcpdev80/baseharbor/commit/07fb6c7ff2662c46b3df25b053eff75452f13bca", "https://github.com/mcpdev80/baseharbor/actions/runs/47240928158"]
kanban_owner_hold: true
kanban_followup_needed: "Owner hold OQ-6 remains: the workflow/dispatcher correction is Owner-reserved (.github/**); this card must not edit those files. Historical evidence: run 46832131657 failed at former PR #1928 head 551aa7a4e937cb4f95f9f4c618c537fd96d446d0 because required candidate child jobs were skipped (matrix names were not expanded and integration_matrix resolved not-required despite runtime_required=true). That is not the current-head result. Live PR #1928 is OPEN at head 7d606790405b5e3c4414eeaf35cf0bc70a5b19ff, based on b4263688ac53e352e795251c77e1f1f146df4f1d; latest run 47240928158 selected the CLI shard but failed PR Go unit cli-1: TestRetainedOwnershipPreflightErrorKeepsEveryProviderCauseVisible reported a CLI machine error contract mismatch (job 144732283750). Trigger: after the Owner-scoped workflow fix lands on Develop, correct this current-head regression on the same PR, merge current Develop normally, then obtain exact-head Hosted qualification and independent review. Preserve the existing candidate/worktree; no acceptance or merge."
---

- [ ] t-20261116-r28-bug-destroy-diagnostics · Explain destroy owner failures #task #release/v0-4-28 #status/planned #view/planned #area/lifecycle #kind/bug
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor#1928](https://github.com/mcpdev80/baseharbor/pull/1928)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1928), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46695403323), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46794483848), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46800480087), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-293-codex-review.md), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46822765160), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/46832131657), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46855632560), [proof 9](https://github.com/mcpdev80/baseharbor/commit/07fb6c7ff2662c46b3df25b053eff75452f13bca), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47240928158)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** normal  
**PRs:** [baseharbor#1928](https://github.com/mcpdev80/baseharbor/pull/1928)  
**Source:** 
<!-- /generated:links -->

## Goal

`baha app destroy --yes --verbose` printed the same generic `retained provider ownership` error as nonverbose; neither affected provider ID nor canonical owner/renderer path was identified.

## Reproduction (2026-11-16 J-Commerce live test)

Use failed J-Commerce registration and compare normal/verbose destroy output.

## Acceptance

- Return structured, redacted per-provider cause: instance ID, expected owner, observed canonical state, failed verification and safe next step; same useful diagnostics for standalone app destroy and installation destroy. Avoid logging secrets.
- Preserve existing BaseHarbor safety, immutable candidate consent, source ownership and shared-provider isolation. Never bypass preflight or delete foreign resources.
- Include positive/negative regressions and classify baseline-red vs candidate-green.

## Required checks and CI mapping

- Discover all affected existing tests; implement smallest causal regression and register it in existing package tests / PR-gate selection. Prove touched paths select the test and unrelated paths do not trigger unnecessary full native gates.
- Capture exact SHA, test ID, actual CI check/trigger and passing run URL. Where behavior is common to Docker and rootless Podman, produce independent native evidence in existing appropriate integration/release qualification gates. No separate CI framework.
- Reproduction is local user evidence; its observations must be verified in code before declaring a product fix.

## Mandatory regression and existing-green-test audit

- **Investigate the green-test gap before implementing the fix:** identify all existing unit, contract, integration, native Docker, native rootless Podman and release/guided journey tests that *claim or should claim* this behavior; record exact test IDs, assertions, fixtures, mocks, skipped paths, CI selectors, job names and actual run evidence. Do not infer coverage from a green check.
- Prove whether the existing green test path actually executed the failing behavior and rejected it (including Compose detection -> generated manifest -> apply/preflight -> interrupted deployment -> app destroy -> installation destroy where relevant). Classify each gap: missing test, too-weak assertions, fixture mismatch, skipped/conditional path, wrong CI mapping, or actual product regression.
- **Red-first proof is mandatory:** add a deterministic reproduction that fails against the affected current baseline with the exact J-Commerce failure mode, then passes on the candidate. A test that remains green on the broken baseline cannot close the bug.
- Validate the changed test is discovered and executed in the *real* appropriate hosted CI check with a positive path-selection proof; show that unrelated changes do not relaunch costly native suites. Capture exact commit SHA, test ID, check name, selector/trigger, run URL and assertion result. Never count a skipped, mocked-only or non-executed assertion as native PASS.
- Where lifecycle behavior is supported for both engines, provide independent native Docker and rootless Podman verification, using existing acceptance/release qualification runs rather than adding duplicate heavyweight PR gates. Do not change gate/permission/security semantics merely to turn tests green.

## Dependencies and file ownership

- Coordinate shared CLI, wizard, lifecycle and provider files with existing v0.4.28 CLI redesign owners; no competing writes or blanket permissions.

## Handoff

- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.

2026-12-01 Luna-PO-Entscheidung: Historischer Ghost-Claim/Reaktivierungsvorbehalt nach direkter Owner-Vorgabe zur Belegung freier Ready-Arbeit aufgehoben. Neue Lane w530-0428-293-destroydiag; unabhängige Write-Sets und eigene Regressionstests.

Luna-PO-Entscheidung nach V2 2077: Die bislang fehlende source.cmd_baha_runtime_destroy_cause-Abdeckung gehoert als exakt zweckgebundene Katalogzeile in PR #1928 selbst, zusammen mit den Regressionen dieses Tasks. Keine separate Owner-Zeile und kein Baseline-PR. 0428-356 besitzt disjunkte Executor-/Impact-Map-Dateien; 0428-355 besitzt den Planner. w530 darf nur die benoetigte neue Zeile in scripts/pr-gate-coverage.json anfuegen, passende vorhandene Gate-Surfaces aus dem konkreten Testnachweis ableiten, bestehende Zeilen erhalten und Planner/.github/** unveraendert lassen. Erst danach zwei terminale Hosted-Runs am neuen exakten Head wie Flash beauftragt hat; keine Acceptance vor gruener Required-CI und Review.

PO-Disposition nach Flash-Handoff 2161 und Live-Verifikation: Lane w530 ist nach Neustart verschwunden; PR #1928 steht weiterhin OPEN auf exakt 7bb10d043ff562e2f745d982f013f953241ac975. Run 46695403323 ist terminal SUCCESS einschließlich PR Selected Checks und ausgeführtem Docker data-capabilities Gate. Status review statt active, da kein Worker mehr aktiv ist. Keine Acceptance/Merge: Kartenvertrag verlangt bei gemeinsamem Lifecycle-Verhalten unabhängige Docker- und rootless-Podman-Evidence in vorhandener Qualifikation; Run meldet Podman übersprungen. Außerdem unabhängiger Codex-Review erforderlich. Keine große CI starten.

## Luna-Disposition — Codex-Review r1, 2026-12-01

Unabhängiger read-only Codex-Review auf exaktem Head `7bb10d043ff562e2f745d982f013f953241ac975`: **BLOCK**. Report: [0428-293 Codex-Review](../evidence/2026-12-01/0428-293-codex-review.md). Run 46695403323 ist SUCCESS mit Docker `data-capabilities`, rootless Podman jedoch übersprungen. Zusätzlich überschreibt `runtime_destroy_report.go:231-245` bei mehreren Providerfehlern wiederholt denselben Summary-Eintrag, sodass nur der letzte Provider in Human/Verbose sichtbar ist; der Mehrfachfall hat keinen Regressionstest.

Korrekturrunde am selben PR #1928: `cmd/baha/runtime_destroy_report.go` muss die Providerursachen vollständig und redigiert zusammenfassen; `cmd/baha/app_destroy_provider_diagnostics_0428_293_test.go` erhält eine Regression mit mindestens zwei fehlerhaften Providern und prüft, dass jede Ursache sichtbar bleibt. Die neue Regression muss zuerst auf dem unveränderten Baseline-Verhalten in einem Hosted-Lauf fehlschlagen; danach implementieren und den finalen exakten Kandidaten mit den erforderlichen Hosted Checks qualifizieren. Weil der Task-Vertrag rootless-Podman-Evidence ausdrücklich verlangt, ist eine ausschließlich zweckgebundene Ergänzung in `scripts/pr-gate-coverage.json` erlaubt, damit der bestehende rootless-Podman-Gate für genau diese Abdeckung ausgewählt wird. Keine neue Gate-/Workflow-Definition und keine Änderungen an Auth/Consent. Ein Skip oder Docker-Pass gilt nicht als Podman-Nachweis. Status auf `planned`, damit Flash die unabhängige Korrektur sofort zuweisen kann. Nach Änderung: frischer unabhängiger Codex-Review; keine Acceptance/Merge.

PO-Fortschreibung zu Flash-Handoff 2449: Run 46775721687 scheiterte am Head `bee282683da` bei Source format, Candidate-added checks und PR Selected Checks. Die erste Arbeitssequenz prüft den exakten Job-Output und meldet jede konkrete Formatdatei; danach wird auf dem unveränderten Ausgangs-Head zunächst die verpflichtende Mehrfach-Provider-Regression hosted als rot nachgewiesen. Implementierung bleibt auf die Ursache aus Review sowie die fehlende/fehlerhafte Auswahl der betroffenen Regression und erforderlichen Runtime-Gates begrenzt. Bestehende Tests/Zeilen bleiben erhalten. PR #1928 allein; keine neue Gate-/Workflow-Definition, keine Consent/Auth-Änderung. Hosted Baseline- und finale Runs werden nach exaktem SHA und tatsächlicher Gate-Auswahl dokumentiert; rote, übersprungene oder unsichere Pflichtchecks blockieren Acceptance.

- Owned files or areas: `cmd/baha/runtime_destroy_report.go`, `cmd/baha/app_destroy_provider_diagnostics_0428_293_test.go`, `scripts/pr-gate-coverage.json`


## Luna disposition — 2026-12-02

PR #1928 is OPEN at exact head `5ee14cf75ff35c97e561109bd0b4da3653d90cbc`. Hosted run `46794483848` and `PR Selected Checks` succeeded on that head, but the run executed only the selected Docker data-capabilities gate; the Podman path was skipped. The PR currently has no submitted reviews, and the previous independent Codex review is BLOCK on an earlier candidate. Keep this task in review and do not accept or merge until a fresh independent review covers the exact head, the documented multi-provider regression is present, and the required rootless-Podman evidence passes. The owned `scripts/pr-gate-coverage.json` reservation remains in place until acceptance; do not release it based on the green aggregate alone.


## Luna status update — 2026-12-02, current PR head

GitHub now reports PR #1928 OPEN at head `46545427b309d43851ca09f679516ad281f9e923`. Hosted run `46800480087` is in progress on that exact head; Docker and rootless-Podman selected runtime jobs are both running. Do not accept, release the `scripts/pr-gate-coverage.json` reservation, or dispatch conflicting work until the run reaches a terminal state and its evidence is reviewed. The PR still has no submitted reviews; the previous Codex BLOCK applies only to the earlier head, so a fresh independent review is required after this candidate is fixed.


## Luna status update — 2026-12-02, hosted qualification terminal

PR #1928 remains OPEN at exact head `46545427b309d43851ca09f679516ad281f9e923`. Hosted run `46800480087` reached terminal SUCCESS on that head; the Docker and rootless-Podman selected `data-capabilities` runtime gates both executed successfully, and `PR Selected Checks` succeeded. GitHub still lists no submitted reviews. Keep the card in review and the `scripts/pr-gate-coverage.json` reservation in place until an independent Codex review covers this exact head. No acceptance or merge is recorded.

Independent Codex BLOCK on PR #1928 HEAD 46545427b309d43851ca09f679516ad281f9e923 vs develop 64a16557d2a1493a15acbb8dffb464866c2471ee; review session dcf5bb88-1f50-4993-b424-3ac244ccab83, report baseharbor/coordinator/evidence/0428-293-review/review-46545427.md. Correction on same PR: expose cause.Next in normal and --verbose CLI error and assert both; complete existing test/fixture/assertion/skip/CI-selector audit with inspectable J-Commerce journey evidence through Compose detection, generated manifest, apply/preflight, interrupted deployment, app destroy and installation destroy; verify exact red-first hosted assertion. Preserve ownership/preflight safety; no workflow/gate framework change. Docker, Podman and Selected Checks passed current HEAD; rerun required for changed head. Fresh independent review required; no acceptance/merge/reservation release until all criteria pass.

PO-Entscheidung nach Flash 2649/2650: PR #1928/Branch lane-0428-293-diag-w530 bleibt der 0428-293-Kandidat mit genau einem künftigen Writer; 0428-324 darf dort nicht mehr pushen und setzt seine eigene Arbeit auf #1907/#1911 fort. Keine Historie umschreiben. Head 5711cbbbe ist nicht abnahmefähig (Run 46816992709 zeigt Go cli-1 und Candidate-added FAILURE); Flash meldet den Run terminal, aber Live-GitHub zeigt ihn weiterhin in_progress — vor jedem Push erneut prüfen und bis terminal nicht pushen. e5e8ad2bc ist ein sauberer 293-Beitrag, aber sein Hosted-Run wurde abgebrochen und ist kein final qualifizierter Kandidat. Danach einzige 293-Lane: forward-fix am bestehenden PR, alle Providerursachen samt cause.Next sichtbar halten, offene r2-Testaudit/J-Commerce/Red-first-Nachweise vervollständigen; kein Force-Push/Cherry-Pick, keine konkurrierenden Pushes, finalen exakten SHA qualifizieren und unabhängig reviewen. Runner-Health-Concurrency-Mangel separat mit Workflow-Datei/Zeile berichten; keine .github-Änderung in dieser Karte. Keine Acceptance/Merge/Reservationsfreigabe.

Policy-Update 2656 geprüft: aktuelle AGENTS.md und RUNBOOK erlauben notwendige Test-, Gate- und Workflow-Änderungen innerhalb des vereinbarten Scopes im selben PR; keine pauschalen seriellen Fenster. 0428-293 arbeitet auf PR #1928, head e9f43433e070eab8192f540045a7c2e44add18d0, Owner w595-0428-293-1928fwdfix. Commit e9f4343 ändert nur runtime_destroy_report.go (+11/-4); Hosted-Run 46819906424 läuft am exakten head. Scope bleibt bei den offenen Review-Findings; Pflichtchecks, Red-first, Audit und unabhängiges Review bleiben erforderlich. Keine Acceptance, kein Merge und keine Reservationsfreigabe.

Live-Abgleich nach Flash-Handoff 2662: PR #1928 head 8a6b3fd59b22e9621bbe876a796048cb5a467308, Run 46822110586 in_progress am selben head; w595 ist aktuell working. Commits e9f4343 und 6471ab8 sowie Merge 8a6b3fd tragen fälschlich author/committer w424-0428-324-scrubfresh. Flash und die geschriebene Lane-Evidence ordnen den Inhalt w595 zu; der Commit-Graph bestätigt keine weitere PR-Änderung nach dem verifizierten Stand 5711. PO-Disposition: Kandidat bleibt für technische Prüfung offen, Metadatenabweichung als Prozessabweichung dokumentieren; keine History-Umschreibung oder Neuimplementierung. Vor einem weiteren Commit effektive Git-Identität von w595 verifizieren. Exakte Hosted-Checks und frischer unabhängiger Review bleiben Pflicht; keine Acceptance, kein Merge und keine Reservationsfreigabe.

Live-Abgleich nach Flash-Handoff 2662: PR #1928 steht auf red-first head 70794fb9f637f3f1ae848e64b06f9a0e9161e22f, Kind von 8a6b3fd. Run 46822110586 auf 8a6b3fd ist in_progress; absichtlicher Red-first-Run 46822765160 auf 70794fb9 ist pending. Commits e9f4343/6471ab8/70794fb/8a6b3fd tragen author/committer w424-0428-324-scrubfresh; Flash-Evidence ordnet Inhalt w595 zu. Diese Provenance-Abweichung ist dokumentiert; 70794fb ist nur der absichtliche Red-first-Kandidat, kein Final-Head. Keine weitere Codeänderung bis beide Runs terminal sind. Danach frische 293-Lane in isoliertem Worktree mit vorab verifizierter Git-Identität beauftragen, die den grünen Fix vorwärts auf demselben PR ergänzt. Keine History-Umschreibung, kein Force-Push/Cherry-Pick. Pflichtchecks, r2-Audit, unabhängiger Review und Reservationsschutz bleiben bestehen.

2026-12-02 PO disposition after w595 release: live Codeman API has no w595 session; PR #1928 remains at red-first 70794fb. Run 46822110586 is completed/cancelled; Run 46822765160 remains in_progress. Transfer passive watch to Flash, preserve worktree/evidence, and keep the task waiting until the current run is terminal. Do not start another run or code correction yet.

2026-12-02 PO clarification: active owner is Flash solely for passive status observation of run 46822765160; the independent watcher runs it without a worker-seat reservation. w595 lane is released. Do not dispatch another 0428-293 worker until this run is terminal; then resume the already published fresh-lane fix-forward sequence.

2026-12-02 PO disposition: run 46822765160 reached terminal failure on the deliberate red-first head 70794fb9f637f3f1ae848e64b06f9a0e9161e22f; Candidate-added checks, cli-1 and PR Selected Checks are red as expected, Docker data-capabilities passed. Gate is now clear for w600 fresh forward-fix. Before any commit/push, Flash verifies isolated full worktree/PR branch at 70794fb and effective Git identity exactly matches w600; worker observes its own exact-head Hosted requalification to terminal. No rerun or broad matrix.

2026-12-02 PO disposition from Flash handoff 2837: w600 lane released; product and cause.Next evidence are present, but required workflow aggregator is red on exact head. Move to blocked with Owner trigger, no duplicate product dispatch. PR is BEHIND, so after Owner fix the fresh lane must merge current develop normally before qualifying.

2026-12-02 Prozess-/Identitaetsbefund nach Flash 2956: PR #1928 wechselte ohne live beauftragte Lane mehrfach; aktueller Head f8d5890aff000b137a3897cdab1021f7b26bcabc stammt von w424-0428-324-scrubfresh und ist ein leerer Commit (keine geaenderten Dateien, Parent 2442a7084a8b3ff63d9d538811a2e6daf9c4aa34). Hosted Run 46855632560 laeuft noch; keine Acceptance, kein Review und kein Merge. Task bleibt am bestehenden Owner-Workflow-Blocker; Branch-/Worktree bleibt unberuehrt.


## Reservation status after Core #1929 merge — 2026-12-04

Core #1929 merged as `07fb6c7ff2662c46b3df25b053eff75452f13bca`; its diff includes `scripts/pr-gate-coverage.json`. Core PR #1928 nevertheless remains OPEN at head `7d606790405b5e3c4414eeaf35cf0bc70a5b19ff`, base `b4263688ac53e352e795251c77e1f1f146df4f1d`, with GitHub reporting `DIRTY`. The #1929 merge does not implement #1928's distinct `source.cmd_baha_runtime_destroy_cause` diagnostics mapping and does not release that existing reservation or imply acceptance/dependency changes for 0428-293. Keep its recorded Owner hold and scope intact.
