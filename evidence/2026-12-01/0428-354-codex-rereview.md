# 0428-354 — Read-only Re-Review, Snapshot v4

## Urteil: REQUEST-CHANGES

**Wörtliches Verdikt:** „REQUEST-CHANGES — der Handoff-PARTIAL-Wiederanlauf ist im exakt gespeicherten Identitätspfad erreichbar und die Receipt-Dedupe bindet Codeman-Session-ID und OpenCode-ID; die Rotation ist bei einem Abbruch nach Receipt-Schreiben und vor Abschluss jedoch nicht vollständig wiederanlaufbar, weil `rotate_to` nicht dauerhaft gespeichert wird. Die `--handoff`/`--rotate-to`-Sperre bleibt intakt; dieses Review schaltet sie nicht frei.“

## Snapshot-Pins

Alle elf SHA-256-Werte stimmten mit den vorgegebenen Pins überein; kein Drift:

- `release-lane.py`: `93f51e706f5f0116f7b203bcb3817b810b81de30e59fbd234346e872d1b6c932`
- `release_guard.py`: `08bed30bcbf883e8437e06492aa6c70dd91468315c3b723a293bc2e80af65009`
- `release_scope_guard.py`: `2ebd79472a619f9c43a8e91f75b0a3761f8137f4e4faa5bcd5cebbaa695a3b60`
- `release_proc_scan.py`: `3d2b4f6f4f9b8f8ae414c7080a83acb05c4f576dd6b3a9b24d9916867453c3af`
- `auto-release.py`: `9ae624c0586efaaab1ad2407f0766253085a737f0af80dae16b8f6f24aa7e21f`
- `ci_head_watch.py`: `3373167cdcb56fe0e02a751b51c2cbf2e375cabfdb65f1d0cdc50542c8dfe70f`
- `handoff_events.py`: `054e058b9f93ba5f5082ef981d2d8088f79399a3f9f0c78971721b9c38673684`
- `maintenance.py`: `7ae96c84436a5364d1deba423094253c34fd363ddc15e04e1434b93ac4142220`
- `runtime_config.py`: `0c4ce741690c82c49be507420225d7137cdcd5bd8a5387f7ed71f2d2c7321a9e`
- `v2-handoff.py`: `e52c43f00124e1ef8c3bfe3ca80a05524f49cf40b1163ec3b0df650c9079b99c`
- `worker-cleanup.sh`: `e9a121cdb50f086b9afcbcb03018f67f5739cc970cdb7cc7f6f97018a2e6ba67`

## Befunde

1. **Behoben — Handoff-PARTIAL vor Receipt kann erneut aufgenommen werden.** `_handoff_path` verlangt jetzt die exakte `opencode_id` im Payload (`release-lane.py:444-463`) und liest ein gespeichertes Handoff-Ticket anhand des Ziel-SID (`:611-619`). Beim Retry wird das vollständige gespeicherte Handoff mit erneut gelieferten Daten verglichen; SID, Lane und OpenCode-ID müssen übereinstimmen. Fehlt die Codeman-Session, prüft der Pfad die gespeicherte Pane-PID samt Startzeit, dass die Session/der Lane-Name nicht erneut lebt, das getrennte Worktree und den CI-Monitor, bevor `_release_common` mit `wid=None` und der gepinnten OpenCode-ID fortsetzt (`:620-645`). Bei unklaren oder abweichenden Daten bleibt er im HOLD (`:646-649`). Im Erstlauf wird das Handoff zusammen mit Pane-PID/Startzeit im Pending-Ticket vor dem destruktiven Pfad gespeichert (`:681-697`); `_release_common` persistiert die exakte Zuordnung nochmals vor Codeman-Entfernung (`:1017-1024`). Das schließt die zuvor festgestellte Lücke für den Unterbrechungspunkt nach Codeman-Entfernung und vor Receipt.

2. **Behoben — Receipt-Dedupe prüft beide Identitäten.** Der auto-release-Payload verlangt `opencode_id`; der Dedupe verlangt exakte Gleichheit von `session_id`, Lane, `opencode_id`, Handoff-SHA, Evidence und `release_path` (`auto-release.py:34-45`). Der generische bereits-freigegeben-Zweig prüft eindeutigen Receipt-Key/SID, nichtleere SID/OCID/Name, dass keine gleichnamige oder gleiche SID-Session lebt und dass die exakt gespeicherte OpenCode-ID in der DB fehlt (`release-lane.py:766-793`). Die Durable-Handoff-Recovery prüft `release_path`, SID, OCID und Name und bestätigt beide Session-Enden anhand ihrer jeweiligen Quelle (`:904-921`). Die Übergabe selbst vergleicht aufgelöste Session- und OpenCode-ID mit dem Payload (`:654-658`); Receipt-Schreiben persistiert beide IDs unter dem SID-Key (`:1052-1064`). Abweichung, fehlende IDs oder nicht lesbare DB bleiben fail-closed.

3. **BLOCKER — Rotation wird nicht über alle PARTIAL-Replays bewahrt.** `rotate_to` wird validiert und an `_release_common` übergeben (`release-lane.py:659-662`, `:696-697`), aber weder im Pending-Ticket noch im Receipt gespeichert (`:694`, `:1054-1060`). Nach Receipt-Schreiben wird das Pending gelöscht, bevor Pool-/Watcher-Abschluss und Ausgabe des nächsten Lane-Namens erfolgen (`:1060-1078`). Ein Prozessabbruch in diesem Fenster lässt nur die Receipt zurück. `auto-release.py` erkennt diese Receipt korrekt anhand beider Identitäten und ruft im Dedupe-Fall `release-lane.py SID --run` ohne `--rotate-to` auf (`:37-46`). Der Receipt-Replay reconciliert Pool und Watcher, kann aber den ursprünglichen Rotationsnamen nicht rekonstruieren oder erneut ausgeben (`release-lane.py:766-793`). Damit ist Freigabe-Idempotenz gewahrt, aber die angeforderte Rotation nach einem PARTIAL nicht zuverlässig abgeschlossen/mitgeteilt.

## Sperre und Fail-closed

- `--rotate-to` ohne `--handoff` wird abgewiesen; `--handoff` wird bei `allow_handoff=False` abgewiesen und verlangt zusätzlich `--run` (`release-lane.py:703-712`). Der normale `main()`-Pfad ruft `_main(args)` ohne Freigabeparameter auf (`:1080-1090`); kein Freigabe-Bypass ist im geprüften Pfad sichtbar.
- Branch/SHA, veröffentlichte Evidence, Worktree, Monitor und Prozesszustand werden vor der Freigabe geprüft und nach Quiesce erneut validiert (`release-lane.py:606-610`, `:663-697`). Unsicherheit hält die Arbeit an.
- Der Privileg-Scanner gibt bei Unsicherheit `UNKNOWN` aus; nur `SAFE` wird akzeptiert (`release_proc_scan.py:8-48`, `release_guard.py:78-80`). Pane-Quiesce ist auf eine verifizierte dedizierte Unit beschränkt und hat einen Thaw-Watchdog (`release_guard.py:86-155`, `release_scope_guard.py:7-36`).
- Auto-Release ist ohne `--apply` ein No-op und benötigt die lebende gebundene Flash-Session (`auto-release.py:79-98`); Events werden erst nach erfolgreichem Release quittiert (`:46-57`).

Keine Tests wurden ausgeführt; keine CI-, Release-, Handoff- oder Cleanup-Aktion wurde gestartet.

## Zeugen

- **Eigene Codex-Session-Voll-ID:** `01a22e5a-eb5d-77d1-9869-3617fde73cd8` (`CODEX_SESSION_ID`, selbst aus der Laufzeitumgebung zitiert).
- **Abweichende Codeman-Session-ID:** `31a428e3-05e9-4f4c-957f-75cf0c889bf8` (`CODEMAN_SESSION_ID`); nicht als Codex-Session ausgegeben.
- **Modell:** GPT-6; exakte Deployment-Variante ist in dieser Laufzeit nicht ausgewiesen.
- **Backend:** in dieser Laufzeit nicht ausgewiesen.
- **UTC:** 2026-12-01 15:43 UTC.
- **Pins:** 11/11 SHA-256 deckend, kein Drift.
- **Wörtliches Verdikt:** REQUEST-CHANGES — siehe Verdikt oben.
