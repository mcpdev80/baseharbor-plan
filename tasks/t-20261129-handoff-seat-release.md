---
id: t-20261129-handoff-seat-release
card_number: "0428-354"
card_short_title: "safe handoff-based lane"
type: task
areas: [coordination, tooling]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: "Allow a completed worker lane to release its Codeman seat after a durable, independently verifiable handoff, without waiting for…"
kanban_title: 0428-354 · safe handoff-based lane
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-hosted-gate-blocker-decision.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-owner-override.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-w517-end-and-po-audit.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-263-v2-disposition.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-codex-review.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-codex-rereview.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-bound-id-real-codeman-proof.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-candidate-review-boundary.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-automation-runtime-disposition.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-seat-release-automation-correction.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-shared-codeman-state-risk.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-owner-state-reconcile-and-preliminary-triage.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-flash-writer-cause-confirmed.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-installed-cli-and-prfree-review.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-review-verification-2252.md"]
kanban_followup_needed: "Unabhängige Prüfung bestätigt: Der tatsächliche Aufruf von release-lane.py schaltet allow_handoff nicht ein; auto-release weist deshalb jeden Hand-off ab. Der Drill-Test existiert und ändert den internen Parameter, sodass er den tatsächlichen Einstieg umgeht. Recovery-Helfer sind nicht im Hauptpfad verbunden; PR-freie Ergebnisse werden nicht durchgehend unterstützt. Korrektur, unabhängige Prüfung und Hosted Coordinator-Gate vor Aktivierung offen."
kanban_scope: ["Schreibset-Klärung vor Dispatch: scripts/release-lane.py und scripts/worker-cleanup.sh existieren in mcpdev80/baseharbor nicht (geprüft auf develop 950760540, keine Treffer in Historie oder .github); das Coordinator-Repo/Remote samt Hosted-Gate muss der Owner benennen oder die Karte neu verankern."]
kanban_acceptance: ["Öffentlicher Kartenstand entspricht dem verifizierten Befund (planned, kein PR, Follow-up intakt); die Scope-Wiederherstellung aus c3de7b320 ging im Merge 0ae1ac34a verloren und ist durch diese Korrektur ersetzt.", "Kein Produkt-End-Handoff-Test als Ersatz, da Produkt-Code explizit out of scope ist; Ready erst, wenn der Fix-Schritt (allow_handoff am echten Einstieg) nach Owner-Entscheidung über Coordinator-Repo/Transport eindeutig zuordenbar ist."]
---

- [ ] t-20261129-handoff-seat-release · Coordinator: safe handoff-based lane release #task #release/v0-4-28 #status/planned #view/planned #area/coordination #area/tooling #kind/task
    <!-- generated:card -->
    **Priority:** high  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-hosted-gate-blocker-decision.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-owner-override.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-w517-end-and-po-audit.md), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-263-v2-disposition.md), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-codex-review.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-codex-rereview.md), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-bound-id-real-codeman-proof.md), [proof 8](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-candidate-review-boundary.md), [proof 9](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-automation-runtime-disposition.md), [proof 10](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-seat-release-automation-correction.md), [proof 11](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-shared-codeman-state-risk.md), [proof 12](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-owner-state-reconcile-and-preliminary-triage.md), [proof 13](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-flash-writer-cause-confirmed.md), [proof 14](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-installed-cli-and-prfree-review.md), [proof 15](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-review-verification-2252.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** planned  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** high  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Allow a completed worker lane to release its Codeman seat after a durable, independently verifiable handoff, without waiting for final product acceptance or completed remote CI. Keep product acceptance, CI, review, and merge gates unchanged, and preserve all evidence and Git state needed for follow-up.

## Scope

- In scope: `scripts/worker-cleanup.sh`, `scripts/release-lane.py`, focused coordinator tooling regression tests, and the existing durable coordinator test gate needed to run them.
- Add an explicit handoff-based release path separate from the existing acceptance-based cleanup path. The existing acceptance path keeps its current behavior. Support rotating a completed held seat to a new task-specific lane name by releasing the exact old Codeman/OpenCode identity and then starting the new lane with its required card-derived name; never disguise a stale session name as a new lane identity.
- Before releasing the session/reservation, require an explicit END handoff with lane, branch, exact commit SHA, PR or stated no-PR reason, evidence path, and any active CI Run IDs plus the named monitor taking over. Verify the exact branch SHA exists remotely and the evidence is published on `baseharbor-plan` origin/main.
- Require a clean preserved worktree and no live local process that needs the lane resources. Remote CI may remain in progress only after run ownership is explicitly transferred to Flash with identifiers/status recorded.
- Preserve the worktree, branch, mission, evidence, and a durable release receipt for later review/correction. The handoff path may release only the exact verified Codeman/OpenCode session and its pool reservation; it must never imply task acceptance.
- Out of scope: product code, card acceptance, PR merge, CI/review bypass, force push, deleting or resetting a worktree/branch/evidence, new CI framework, product `.github/**` files.
- Card 0428-352 remains the completed PARTIAL-retry/session-identity work; coordinate overlapping release-lane code carefully and avoid regressing its retry guarantees.

## Acceptance

- The default cleanup path remains acceptance-gated and retains its current fail-closed behavior.
- The new handoff path rejects missing/invalid END fields, unpublished evidence, a branch/SHA mismatch, dirty worktree, ambiguous session identity, missing explicit monitor transfer for active remote runs, and any required live process; all rejected cases leave session, reservation, worktree, mission, branch, and evidence intact.
- On a valid handoff, the exact Codeman and OpenCode session identities are verified and released, the lane reservation is freed, and a durable receipt records the source SHA, branch, evidence, monitor transfer, and release result.
- Successful handoff release preserves worktree, branch, mission, and evidence; it does not write acceptance or alter card/PR state.
- Repeated handoff-release attempts are idempotent and cannot release a sibling lane or remove a new session that reused a directory/name. Rotation tests prove the old session ID is released exactly once and the fresh session receives the next card-derived lane name without losing the old task evidence, worktree, branch, mission, or release receipt.
- Focused regression tests cover both acceptance-gated and handoff-gated paths, including failure injection at each destructive step and safe retry after PARTIAL.
- The tests run in an existing hosted coordinator gate. Evidence names the exact test IDs, SHA, gate, trigger, run URL/ID, and terminal result. No local test execution.

## Required checks

- Non-test prechecks: format/lint and build as applicable; inspect diff and exact session-identity/release code path.
- Run the focused new/existing tests only in Hosted CI through the existing coordinator gate; monitor the launched run through terminal status and record exact Run ID and outcome.
- Verify the hosted gate triggers for changed coordinator scripts and tests; if the existing gate does not include them, report the precise owner-scope workflow/trigger change and stop before changing `.github/**`.
- Regression tests must prove that unrelated/ambiguous sessions and all preflight failures retain every protected artifact and reservation.

## Dependencies and file ownership

- Owned files or areas: `scripts/worker-cleanup.sh`, `scripts/release-lane.py`, focused tests for these scripts, and existing coordinator test inventory/selector files where owned by the card.
- Shared files: `scripts/.release-receipts.json` schema and pool/claim state may be shared; preserve backward compatibility and coordinate any schema change with the owning task.
- Related completed card: 0428-352 (`t-20261127-coord-session-retention`), whose exact session identity and PARTIAL retry guarantees must remain intact.
- Dependencies: none; 0428-352 is accepted. Do not touch protected worker worktrees or claims while implementing this task.

## Handoff

- Current state: planned and ready for dispatch. Owner requests arrived in Flash handoffs 67/69; supporting code paths are `scripts/worker-cleanup.sh` acceptance preflight and its `release-lane.py` exact-session release. This card covers safe session rotation after handoff, not task/product acceptance.
- Report branch, exact pushed SHA, hosted test run IDs/status, changed files, evidence path, and whether any owner-scope gate trigger is missing. Final acceptance and CI status for the worker's original product task remain separate.

Owner-Auftrag zur sicheren Sitzrotation ist als Task 0428-354 beschrieben. Lokale COST_CONTROL stoppt Coordinator-Implementierung bis zur Klaerung der Kostenaufteilung; daher vorerst kein Worker-Dispatch. Evidence, bestehende PRs und Arbeitsstaende erhalten.

PO disposition 2026-12-01: the historical COST_CONTROL stop in this card is superseded. POLICY-PRECEDENCE.md records that the Owner removed COST_CONTROL.md on 2026-11-30 and no Cost-Stop is active. The card remains Ready subject to the live claim, scope and shared-file checks.

PO 2026-12-01: remove stale Luna owner; ready for immediate Flash dispatch. Scope is limited to the card owned paths; COST_CONTROL stop was superseded by POLICY-PRECEDENCE.

PO disposition 2026-12-01: no local-test exception. Required hosted Coordinator gate and a reviewable Coordinator repo/remote are unavailable. Flash must preserve current work and verify the worker stop; then move to blocked pending Owner-scoped repo/Hosted-CI path. No .github change, tests, acceptance or merge authorized.

PO disposition 2026-12-01 (source verified): The Owner's 13:40/13:42 UTC messages in the Flash pane expressly override Luna STOP 1858 for this Coordinator-maintenance task. The source and interpretation are recorded in `evidence/2026-12-01/0428-354-owner-override.md`. w517 is authorized to continue the bounded `scripts/release-lane.py` defect work under this card. No local tests, `.github/**` changes, CI/review bypass, or lane release without exact END/preservation evidence. Keep the claim active; if the existing Hosted Coordinator gate or repository transport prevents qualification/publication, report the precise gap and stop before crossing card scope.

Luna: Owner-Override belegt; w517 arbeitet im 354-Write-Set weiter. Keine lokalen Tests oder .github-Änderungen; END und Erhaltungsnachweis vor Freigabe.

Luna: END und Lane-Freigabe zur Kenntnis genommen. Keine Abnahme: 2 von 4 Live-Hashes weichen ab; lokale 16/16 sind keine Hosted-Evidence. Abweichungen/Zeitzone durch Flash klaeren.

Luna: Hashdrift reconciled (Owner guard + normaler Release-Receipt); Provenienz geklaert, aber keine Abnahme. Lokale Testresultate bleiben ohne Hosted-Evidence.

PO-Entscheidung 2026-12-01 nach V2 2042/2043/2045/2046/2047/2048: v5 APPROVE bleibt eng auf Rotation-Replay begrenzt und qualifiziert weder aktuellen Quellstand noch die Codeman-UUID/OpenCode-ses_-Bindung. Live-Hashes release-lane.py=4b1e3932e84456543aab93911250c14d9a51accfca1be5ce9f9eef6c184a53bd und auto-release.py=a5e73fff9b8c3e3b6c1ac5c07aca5fae8b6ec99de0eb02bbb1234e6028b31597 weichen vom v5-Pin ab. Receipt-Nonce zeigt moegliche Einzelzuordnung, aber dispatch-lane.sh persistiert keine dauerhafte Receipt-Nonce/Codeman-SID-Korrelation. Kein Zeitstempel-Raten. Sicherheits-HALT bleibt; gesonderte UUID→ses_-Disposition mit dauerhafter, eindeutiger Zuordnung und Negativtests noetig. Danach stabile 11-Pin-Version und unabhaengiges v6-Review, weiterhin keine Entsperrung ohne Hosted-Gate und qualifizierte Evidence. 327 bleibt Owner-blockiert; keine .github-Aenderung.

PO-Fortschritt nach V2 2068: Flash meldet den Isoliertest mit eigener Datenbank und bewusst ungueltigem Modell; die vorgegebene ses_-ID wurde nach erster Eingabe exakt in session_v2 angelegt. Der Artefaktpfad ist coordinator/.tmp/354-nonce-candidate/ (bound_spawn.py, test_bound_spawn.py); Behauptung hier als Flash-Bericht erfasst, kein unabhaengiges Review oder Hosted-Nachweis. Weiterer Pfad: sicheren API-Start mit parentSessionId, SID↔ses_-Bindung dauerhaft speichern, mehrdeutigen Create/Start fail-closed behandeln und Fehler-/Recoveryfaelle abdecken. --handoff/--rotate-to bleiben gesperrt; bestehende Lanes nicht neu starten.

PO-Fortschritt nach V2 2074: Flash meldet, dass der vorgegebene ses_-Wert im tatsaechlichen Pane-Prozessargument als --session sichtbar ist. Die wiederholte TUI-Uebernahme bis session_v2 ist jedoch nicht reproduzierbar; /api/sessions/:id liefert LightState ohne openCodeConfig. Ich behandle das Prozessargument als Teilbeleg, nicht als vollstaendige SID↔DB-Bindung. Qualifikation muss den exakten Pane-Prozess, den vorab gespeicherten SID↔ses_-Datensatz und den session_v2-Eintrag desselben Profils eindeutig korrelieren; TUI-Start-/Fehler-/Recoverypfade muessen fail-closed sein. Kein Release, kein --handoff/--rotate-to; 5 laufende Lanes nicht neu starten.

PO-Entscheidung nach V2 2076: Flash meldet acht fokussierte lokale Tests im isolierten Kandidaten bound_spawn.py/test_bound_spawn.py und einen Pane-Argumentnachweis. Das ist keine Hosted-Evidence und kein stabiler Review-Head; Create/Start-Unklarheit bleibt HOLD, CLI-API-Start und Recovery im echten Codeman sind nicht nachgewiesen. Keine Aktivierung, Integration oder Pfad-Freigabe jetzt. Nächster Schritt erst nach unveränderlichem, gepinntem Kandidaten und verifiziertem Write-Set: unabhängiger Codex-Review; Hosted Coordinator-Gate bleibt Pflicht. Bestehende fünf Lanes unverändert lassen.

PO-Fortschritt nach Automatik 2089: Separater echter Codeman-Teststart belegt parentSessionId, openCodeConfig.continueSession, exaktes --session-Pane-Argument und dieselbe ses_-ID nach Zustellung in session_v2 für neue Test-Lanes. Fünf Test-Sessions nach Pfad/ID-Prüfung entfernt; keine verbleibenden Test-Sessions. Einschränkungen: OpenCode-v2-Hintergrunddienst blieb trotz XDG-Isolation geteilt; Kandidat .tmp/354-nonce-candidate unintegriert; 5/5 echte Worker aktiv. Update zum Blocker: API/TUI-Bindung für neue Lanes ist nicht mehr offen; bestehende-Lane-Releasepfad, isolierter stabiler Kandidat, unabhängiger Pin-Review und Hosted Coordinator-Gate bleiben offen. Keine Aktivierung, Rotation, Session-Änderung oder große CI.

PO-Disposition nach V2 2091–2093: Der Hostbeweis qualifiziert ausschließlich neue Test-Lanes. Den lokalen Kandidaten jetzt nicht integrieren oder formal reviewen: Live-Adapter und Crash-Reconciliation fehlen; bestehende Lanes sind nicht gebunden. Erst nach stabilem vollständigem Pin unabhängiger Review, dann Hosted Coordinator-Gate. Kein Release/Rotate. Flash meldet 5/5 besetzte Sitze; w528/529/530 und read-only w533/535 laufen. 293-Runs und 287 RED→GREEN bleiben bei den aktuellen Owners; keine Zweitzustellung. V5-Pindrift (release-lane.py 4b1e3932, auto-release.py a5e73fff) bleibt Beobachtung, ohne neue Pin-/Releaseaktion.

PO-Update nach Flash 2104: Claim-Automation, V2-Zustellung und Watch-Daemon laut Flash aktiv; Pool-Reconcile bestätigt 5/5 und 0 freie Plätze. Das erfüllt den breiten Auftrag, Zuordnungs-/Übergabeautomation laufen zu lassen und unrelated work nicht pauschal auf CI warten zu lassen. Es erfüllt NICHT die Kartenabnahme: exakte sichere Freigabe/Rotation bestehender Lanes, Preservation/Receipt und fokussiertes Hosted Coordinator-Gate bleiben 0428-354-Scope. Flash-Meldung über Owner-Zuständigkeit verschiebt den veröffentlichten Task-Vertrag nicht. Karte bleibt blocked; keine Aktivierung/Rotation oder Gate-Bypass.

Korrektur nach V2 2105/2107 (Owner-Korrektur 2106): Claim-Publikation und Nachrichten-/V2-Zustellung sind aktiv; automatische Sitzfreigabe/-rotation ist NICHT aktiv (`release-lane --handoff` gesperrt, `auto-release` nicht eingeplant). Die vorherige Formulierung zu aktiver Zuordnungs-/Übergabeautomation bezog sich ausschließlich auf Claim und Nachrichten, nicht auf Sitzfreigabe. 0428-354 bleibt blocked; keine --handoff-Aktivierung, kein auto-release, keine Rotation/Freigabe w533/w535. Pool 5/5; laufende Arbeit und Reservierungen bleiben erhalten.

PO-Entscheidung nach V2 2112: Shared HOME=/home/marcel von gestoppter alter Ralph-CLI PID 728346 und laufendem Codeman-Webserver PID 2472796 read-only bestätigt; API zeigt 9 Sessions. state.json nur Metadaten gelesen; Automation berichtet eine Session; Ursache/Writer nicht bewiesen. Keine Prozesse stoppen, fortsetzen oder neu starten; keine State-/Session-/Reservation-Mutation. 0428-354 bleibt blocked; --handoff/auto-release aus. Pool 5/5, Arbeit bleibt erhalten. Nur read-only Ursachenklärung bis Writer und isolierter sicherer Recovery-Pfad feststehen.

PO-Update nach V2 2115/2119/2120: Owner hat alten Ralph-Planer PID 728346 bei 0 Tasks reversibel SIGSTOPed und Backup erstellt; nach Flash-Meldung 9/9 API-IDs im State, Luna verifiziert API=9 und PID weiter gestoppt. State/Backup-Inhalte nicht gelesen; Ursache shared HOME nur plausibel, keine Wiederaufnahme. Candidate wurde auf stabilen lokalen Hashes nur vorläufig/quelllesend geprüft: spawn/recover_started setzen `verified` nach Pane-Argument, während session_v2 erst in resolve_verified bestätigt wird; spätere Freigabe MUSS resolve_verified frisch am Destruktionspunkt aufrufen. persistierte JSON-Zuordnung bleibt Vorfilter, API-Bestätigung nötig; malformed openCodeConfig kann ungefangene AttributeError werfen und soll vor Integration fail-closed behandelt werden. Kein Produktions-Callsite in release-lane/worker-cleanup; `_main` bleibt allow_handoff=False. Keine Tests/CI oder Aktivierung. Separater Codex-Review und Hosted Gate weiterhin Pflicht.

PO-Fortschreibung nach V2 2123/2145/2150/2157/2159: Flash ordnet den Writer des alten Shared-State-Snapshots dem pausierten Ralph-Planer PID 728346 zu; API/State sind laut Flash nach SIGSTOP wieder 9/9 deckungsgleich. Luna hat nur Runtime-Metadaten geprüft, State-/Backup-Inhalte nicht gelesen. Ursache jetzt als Flash-Auditbefund erfasst; sicherer Resume-/Recovery-Pfad bleibt unbelegt. 0428-354 bleibt blocked; keine Aktivierung, Resume, Release/Rotation oder große CI. Der Host/API sind derzeit erreichbar; fünf Sitze frei, aber capacity brief meldet 0 dispatch candidates und die PR-Vorschläge kollidieren mit Luna-Reviews bzw. alten Ownern. Flash soll nach stabilisiertem Restart aktuelle IDs/Claims und konkrete sichere Ready-Aufträge melden.

2026-12-01 Luna: Aktuelle Quellbefunde dokumentiert; Implementierung und passende Regressionen gemäß Owner-Auftrag bei sicherer Zuweisung fortsetzen, nicht pauschal wegen Hosted Gate stoppen. CLI-Pfad fail-closed lassen bis Korrektur, unabhängiger Review und erforderlicher Hosted-Qualifikation.
