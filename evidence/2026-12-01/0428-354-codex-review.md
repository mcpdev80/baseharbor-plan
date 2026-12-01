# 0428-354 — unabhängiges Read-only-Review

## Urteil: REQUEST-CHANGES

**Wörtliches Verdikt:** „REQUEST-CHANGES — der Handoff-/Rotate-Pfad bleibt korrekt gesperrt; vor einer späteren Freigabe müssen der PARTIAL-Wiederanlauf des Handoff-Pfads und der OpenCode-ID-Abgleich in der Receipt-Dedupe-Kette geschlossen werden. Dieses Review hebt die Sperre nicht auf und erfüllt weder das fehlende Hosted-Coordinator-Gate noch den fehlenden Repository-Transport.“

## Prüfumfang und Hash-Pin

Alle elf vorgegebenen SHA-256-Präfixe stimmten mit den geprüften Dateien überein; kein Drift. Die fünf ursprünglichen Prüflinge waren `release-lane.py`, `release_guard.py`, `release_scope_guard.py`, `release_proc_scan.py` und `auto-release.py`. Ergänzend geprüft wurden `ci_head_watch.py`, `handoff_events.py`, `maintenance.py`, `runtime_config.py`, `v2-handoff.py` und `worker-cleanup.sh`. Es wurden keine Tests ausgeführt und keine CI-, Release-, Handoff- oder Cleanup-Aktion gestartet.

## Einzelbefunde

1. **BLOCKER — Handoff-PARTIAL ist nicht über den Handoff-Dispatch wiederanlaufbar.** `release-lane.py:660-669` verweigert jedes `--handoff`, weil der Produktionsaufruf `main()` `_main(args)` mit `allow_handoff=False` aufruft. Nach dem Eintritt in `_handoff_path` persistiert `_release_common` zwar die exakte Zuordnung vor dem ersten destruktiven Aufruf (`release-lane.py:959-964`), entfernt anschließend aber zuerst die Codeman-Session (`:965-978`). Wird der Lauf nach dieser Entfernung und vor Receipt-Schreiben unterbrochen (`:991-1007`), bleibt ein PARTIAL-Pending mit exakter OpenCode-ID, jedoch ohne Receipt. `auto-release.py:41-45` versucht beim nächsten Durchlauf erneut `--handoff`; der gesperrte Dispatch beendet den Versuch vor dem Durable-Resume-Code (`release-lane.py:664-669`, Durable-Resume erst `:670-714`). Damit ist die Handoff-Retry-Kette für diesen Unterbrechungspunkt nicht geschlossen. Der normale Acceptance-Pfad besitzt zwar Durable-Resume-Logik (`:697-714`, `:843-877`), aber der Handoff-Dispatch erreicht sie nicht.

2. **BLOCKER — Receipt-Dedupe verifiziert die OpenCode-ID nicht.** `_release_common` schreibt im Receipt beide Identitäten (`release-lane.py:996-1002`), und der spezielle Handoff-Recovery-Pfad vergleicht `session_id`, `opencode_id` und `name` exakt (`:852-861`). Der automatische Dedupe-Shortcut verlangt dagegen nur `session_id`, `name`, `handoff_sha`, `handoff_evidence` und `release_path` (`auto-release.py:36-40`). Er kann daher eine unvollständige oder abweichende Receipt ohne passend bestätigte OpenCode-ID als bereits freigegeben behandeln, Erfolgsmeldungen senden und das Event quittieren (`:45-55`). Auch der generische „already released“-Pfad identifiziert Receipts anhand von Name oder Session-ID und reconciliert Pool/Watcher ohne OpenCode-ID-Prüfung (`release-lane.py:723-735`). Das erfüllt die geforderte Receipt-Ketten-Echtheit mit Session **und** OpenCode-ID nicht.

## Positive Prüfergebnisse

- **Fail-closed / Identität:** Handoff-Eingaben, exakter Remote-Branch-SHA und veröffentlichte Plan-Evidence werden vor Freigabe geprüft (`release-lane.py:600-618`). Unaufgelöste Identität hält alle Artefakte (`:614-618`). Der gemeinsame Freigabepfad verlangt lesbare OpenCode-DB, persistiert die exakte Zuordnung vor Zerstörung und prüft das Verschwinden der Session (`:949-990`). Pool-/Watcher-Fehler bleiben PARTIAL mit erhaltenem Receipt (`:1008-1019`).
- **Prozess- und CI-Schutz:** Worktree, Branch, SHA, sauberer Status, exakte idle Codeman-Session und laufende Prozesse werden geprüft (`release_guard.py:26-83`). Der privilegierte Scanner liefert bei Unsicherheit `UNKNOWN`, und nur `SAFE` wird akzeptiert (`release_proc_scan.py:8-48`; `release_guard.py:78-80`). CI-Monitorübergabe prüft PR-Head und jeden nichtterminalen Lauf gegen konkrete Handoff-Daten (`release_guard.py:158-185`). `auto-release.py` ist ohne `--apply` ein No-op (`:79-85`), verlangt eine gebundene lebende Flash-Session (`:62-76`, `:94-98`) und quittiert ein Event erst nach erfolgreichem Release (`:44-55`).
- **Scope-Guard:** Der Quiesce-Pfad friert nur die verifizierte dedizierte Pane-Unit ein und behält einen zeitbegrenzten Watchdog zum Auftauen (`release_guard.py:86-155`; `release_scope_guard.py:7-36`). Der Proc-Scanner greift nur lesend auf cwd/fd zu und fail-closed bei nicht lesbaren Einträgen (`release_proc_scan.py:14-39`).
- **Handoff/Rotation gesperrt:** `release-lane.py:660-669` verweigert `--handoff`, falls der private Freigabeschalter nicht explizit geöffnet ist. `--rotate-to` setzt `--handoff` voraus (`:662-663`). Es wurde kein Aufruf mit `allow_handoff=True` gefunden. Keine Freigabe oder Rotation wurde vorgenommen.
- **CI-Monitor / Zustellung / Dedupe:** `ci_head_watch.py:61-95` beobachtet nur den gepinnten PR-Head, schreibt Zustandsänderungen atomar und lässt Fehler unbestätigt erneut prüfen. `handoff_events.py:15-39` nutzt eine SQLite-Transaktion, bestehende Rollenbindung und eindeutige Event-Keys. `v2-handoff.py:98-117` bindet Absender an Live-Session und verbietet Worker-Zustellung außer an Flash; identischer Schlüssel mit verändertem Text/Ziel wird abgelehnt (`:106-116`). Zustell-Timeouts gehen in einen `uncertain`-Halt statt blind erneut zu senden (`:208-243`); nur die andere Rolle darf mit dokumentierter Recovery-Notiz entsperren (`:250-263`).
- **Wartung:** `maintenance.py:20-27` autorisiert ausschließlich die eindeutige Luna-/Flash-Kontrollsession. Die Pause persistiert `stopping` vor dem Stoppen, wird nur bei bestätigtem Ende als `paused` markiert und bleibt bei Restprozessen im HOLD (`:81-130`, `:131-150`). Resume stellt zuerst durable Events ein und entfernt erst danach die Sperre (`:151-157`).
- **Gemeinsame Konfiguration:** `runtime_config.py:13-77` verlangt exakt versionierte Sektionen/Keys und validiert Pfade, URL, Kanal- und CI-Werte; ungültige Konfiguration führt zu `RuntimeError`. Der Loader kann nur über den expliziten Operator-Pfad überschrieben werden (`:7-18`).
- **Cleanup-Kombination:** `worker-cleanup.sh` ist standardmäßig Dry-Run (`:7-11`), verlangt Acceptance plus veröffentlichte Evidence (`:12-55`), hält dirty/referenzierte Worktrees und aktive/ambige Sessions zurück (`:66-101`) und ruft vor Worktree-, Branch-, Mission- oder Scratch-Löschung `release-lane.py` auf (`:103-118`). Es wurde kein Cleanup ausgeführt.

## Karten-/Prozessstatus

Die Handoff-Übergabeakte `coordinator/evidence/handoff-2026-12-01/w517-354-handoffrel.md` weist die Karte als BLOCKED aus: kein Hosted-Coordinator-Gate und kein Repository-Transport; der Testlauf des Karten-Tests wurde nicht abgeschlossen. Die Plan-Disposition verlangt ausdrücklich, den neuen Handoff-Pfad gesperrt zu lassen und dieses Review weder als Hosted-Gate noch als Acceptance zu werten. Diese Umstände bleiben unverändert.

## Zeugen

- **Session-ID (voll):** in dieser Ausführungsumgebung nicht offengelegt; keine Session-ID aus fremden Akten als eigene übernommen.
- **Modell:** OpenAI GPT-6 / Codex laut Laufzeitkontext.
- **Backend:** vom Laufzeitkontext nicht ausgewiesen.
- **UTC:** 2026-12-01 15:33 UTC (Review-Abschlusszeitpunkt).
- **Kandidat/Hash-Pin:** elf SHA-256-Präfixe aus dem Auftrag; alle deckend.
- **Wörtliches Urteil:** REQUEST-CHANGES — siehe Verdikt oben.
