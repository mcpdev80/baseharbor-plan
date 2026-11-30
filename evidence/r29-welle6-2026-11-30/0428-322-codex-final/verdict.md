# Unabhängige Schlussabnahme — PR #1906 / Karte 0428-322

Gesamtverdict: REQUEST-CHANGES

Akzeptanzpunkt 2 ist OFFEN: Der echte Hosted-Lauf von TestGuidedExecExit2Passthrough im cli-2-Job ist UNVERIFIED. Jobstatus SUCCESS und ein leeres Log belegen den Testlauf nicht. Kein lokaler Test und kein Rerun wurden ausgeführt.

- Kandidat: c34ecc1ddc38569b513d3a95952b225930c3bb87
- PR #1906 OPEN gegen develop; zuletzt erneut gelesen: Head unverändert, mergeStateStatus=CLEAN.
- Base/develop: 5d7386ffed4531afe264a4195271cd19f9c5cb73; Kandidat ist ein Commit mit genau diesem Parent.
- Hosted Run: 46321310200, completed/SUCCESS, Head-SHA wie oben.
- Session: 17dc7a1d-db11-4a80-9ad6-50409f7ef087; Rolle/Lane w430-0428-322-codex; Codeman-Modus codex; Backend Codex CLI 0.172.0; angezeigtes Modell GPT-6-Luna.
- Verdict-Zeitstempel: 2026-11-30T00:43:40Z UTC.

## 1. Vertragstreue — PASS

cmd/baha/app_exec.go:266-286 behandelt nichtnull Exit-Status als cli.Presented und hängt cli.WithExitCode(status.ExitStatus(), ...) an Zeile 283 an. internal/cli/cli.go:102-126 erhält den Code; die Usage-Erkennung in ExitCode findet keinen UsageError in diesem Fehlerpfad. cmd/baha/main.go:65-70,248-250 respektiert den Presented-Marker und unterdrückt die zweite generische Ausgabe. Damit bleiben die Codes 1/2 erhalten, ohne UsageError-Masking und ohne Double-Render.

Run-/Jobbeleg: Run 46321310200, PR · Go unit · cli-2, Job 141529884347 SUCCESS; Test-spezifischer Laufbeleg bleibt gemäß Punkt 2 OFFEN.

## 2. Regression für Child-Exit-2 — UNVERIFIED / OFFEN

cmd/baha/app_interact_test.go:361-384 prüft Presented, keinen cli.UsageError und cli.ExitCode(failure)==2. cmd/baha/app_interact_test.go:445-460 startet /bin/sh -c 'exit 2' und prüft den echten ProcessState. scripts/pr-go-unit-shard.py:64-81 routet den Namen per Hash nach cli-2; Zeilen 101-115 validieren ausgewählte Tests als ausgeführt und bestanden oder übersprungen. Da kein Test-Log/Artefakt den konkreten Testlauf im Job belegt, wird aus Job SUCCESS nicht auf den Testlauf geschlossen.

Exakte Logabrufe:

1. Kommando: gh run view 46321310200 --repo mcpdev80/baseharbor --log --job 141529884347 | tail -80
   Pipeline-Exit-Code: 0 (tail); Ausgabe: 0 Bytes. Exit-Code des gh-Prozesses wurde bei diesem Pipelineversuch nicht separat erfasst.
2. Kommando: gh run view 46321310200 --repo mcpdev80/baseharbor --log --job=141529884347 > /tmp/opencode/job-cli2.log
   gh-Exit-Code: 0; Datei: 0 Bytes; kein Testname/Go-Ausgabe gefunden. Kein Artefakt mit Testliste oder Go-Output wurde abgerufen.

Run-/Jobbeleg: Run 46321310200, PR · Go unit · cli-2, Job 141529884347 SUCCESS, aber der Testlauf bleibt UNVERIFIED. Akzeptanzpunkt OFFEN; blockiert Annahme.

## 3. Write-Set und Doku-Kollisionsfreiheit — PASS

git diff --name-only origin/develop...c34ecc1ddc38569b513d3a95952b225930c3bb87 zeigt ausschließlich cmd/baha/app_exec.go, cmd/baha/app_interact_test.go, docs/cli/applications.md und docs/de/cli/applications.md. Keine .github/**-, Planner- oder Catalog-Dateien. docs/reference/cli.md:1-15 leitet zur kanonischen CLI-Dokumentation weiter; der neue App-exec-Abschnitt steht in docs/cli/applications.md:105-120 und der deutschen Seite docs/de/cli/applications.md:90-107. Der Diff ergänzt den app-exec-Abschnitt, ändert weder die globale Taxonomie-/Fehlerseiten noch bestehende Nachbarabschnitte; keine Überschreibung der Inhalte für 0428-321/323 ist im Kandidaten sichtbar.

Run-/Jobbeleg: Run 46321310200, PR · Exact Candidate, Job 141529884295 SUCCESS auf Kandidat-SHA.

## 4. Integrationshistorie — PASS, mit Beweisgrenze

git merge-base origin/develop c34ecc1ddc38569b513d3a95952b225930c3bb87 ergibt exakt die Base-SHA 5d7386ffed4531afe264a4195271cd19f9c5cb73; git merge-base --is-ancestor war erfolgreich. Der Kandidat ist ein einzelner Commit direkt auf dieser Base, ohne Merge-/Cherry-pick-Struktur. PR #1900 bleibt OPEN auf dem unveränderten alten Head 04808134dec277ed5130854444dace295d7e34da und weiterhin BEHIND. Im aktuellen Kandidaten-/Remotezustand wurde kein Force-Push-Indiz gefunden; Transporthistorie lässt sich allein aus dem Commit-DAG nicht beweisen.

Run-/Jobbeleg: Run 46321310200, PR · Exact Candidate, Job 141529884295 SUCCESS. Aktuelle PR-/Remote-Abfragen bestätigen beide Heads.

## 5. Gate-Vollständigkeit — PASS für Runstatus; Testnachweis gemäß Punkt 2 offen

Run 46321310200 ist SUCCESS auf dem exakten Kandidaten-SHA. PR Selected Checks Job 141536927768 ist SUCCESS; PR · Affected Go packages Job 141529884341 ist SUCCESS; CLI-Shards cli-0/1/2/3 (Jobs 141529884374, 141529884392, 141529884347, 141529884390) sind SUCCESS; Docker data-capabilities Job 141530331491 und Podman data-capabilities Job 141530331424 sind SUCCESS. Weitere ausgewählte Validation-Jobs sind SUCCESS. Nicht ausgewählte Draft-/Release-/andere Runtime-Pfade sind als skipped ausgewiesen; sie sind nicht die hier betroffenen Pflichtgates. Der erfolgreiche cli-2-Job ersetzt keinen test-spezifischen Laufbeleg (Punkt 2).

## Schreib-/Prüfbestätigung

Keine Produktdateien, Tests, Configs oder Git-Branches editiert; keine Commits, Pushes, Merges, GitHub-Kommentare oder Review-Submits; keine lokalen Tests/Reruns. Prüfartefakte und Akte liegen unter /tmp/opencode. Einschränkung zur wörtlichen Bestätigung „keine Schreibungen ausser /tmp/opencode“: Der ausdrücklich zulässige git fetch aktualisierte Git-Remote-Tracking-Metadaten/Refs im lokalen Repository außerhalb von /tmp/opencode; daher wäre eine uneingeschränkte Behauptung „nothing written outside /tmp/opencode“ falsch. Es gab keine Änderungen an getrackten Quell-/Produktdateien oder dem Working Tree.
