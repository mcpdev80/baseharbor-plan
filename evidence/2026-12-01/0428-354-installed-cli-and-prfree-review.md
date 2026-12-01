# 0428-354 – installierte Handoff-Pfade geprüft (2026-12-01)

## Umfang / Prüfgrundlage

Read-only Quellprüfung der installierten `scripts/bound_spawn.py`, `scripts/release-lane.py`, `scripts/handoff-ready.py`, `scripts/auto-release.py` und des isolierten Host-Drills. Keine Dateiänderung am Produkt-/Koordinatorcode; keine Tests, CI, Aktivierung oder Sessionfreigabe.

Aktuelle SHA-256-Pins:

- `scripts/bound_spawn.py`: `dd476f23f1071228a14f91ecc25858889bd9fa50a54ee01d93b0aaac3927f522`
- `scripts/release-lane.py`: `10ed229b6a8b3dc7aa24559e5571f151a2022ac46d3fcd4b176f75e8c946dae4`
- `scripts/handoff-ready.py`: `74be6212b27e25478183f8598a50fb6f1a069cf18b9f2394d98d34f83b31c797`
- `scripts/auto-release.py`: `3e8641cec1aaecda7a1238d9f53fe807f6d9d9373e1d1eb552cb238898a1f23d`
- `.tmp/354-nonce-candidate/test_full_bound_drill.py`: `1760c013e390a12757b0ebf2a879e5180dbd648bb6d0320f87ce86086cdbfeb2`

## Befunde

1. `release-lane.py` definiert `_main(..., allow_handoff=False)` (Zeile 723); `--handoff` wird ohne `allow_handoff=True` ausdrücklich abgewiesen (Zeile 728). Der tatsächliche CLI-Einstieg `main()` ruft am Dateiende `_main(args)` ohne die Option auf. `auto-release.py` startet genau diesen CLI-Unterprozess mit `--run --handoff`. Somit bleibt der installierte echte Automatikpfad fail-closed und kann keine Hand-off-Freigabe durchführen.
2. Der Test `test_full_bound_drill.py` maskiert diesen Pfad in `run_bridge` durch Patchen von `release._main` und Aufruf von `original(args, allow_handoff=True)` (um Zeile 173). Der Drill belegt daher nicht, dass die installierte CLI den Hand-off-Pfad erreichen kann.
3. PR-freie Ergebnisse sind nicht Ende-zu-Ende unterstützt: `handoff-ready.py` fordert `--pr`; `auto-release.py` verwirft Payloads ohne nichtleeres `pr`; `release-lane.py` prüft Remote-Branch/SHA und Evidence erwartet PR-Felder. Obwohl `_parse_handoff()` isoliert `reason` akzeptiert, erstellt/verarbeitet der Gesamtpfad die PR-freie Übergabe nicht.
4. Der frühere Befund zu `chmod` nach erfolgreichem Spawn ist durch den aktualisierten `bound_spawn.py` Pin behoben: `prepare_state()` sichert/prüft die Datei vor der Create-Anfrage. Der eindeutige Lane-Index verhindert eine zweite Create-Anfrage für denselben Lane-Namen.
5. 0428-385 Read-only-Diagnose #1862 ist auf Plan-Branch `lane-0428-385-diag1862`, Commit `57c080687256c1c418f7aba3c8ce60d5b6162074`, aber noch nicht auf Plan-main. Ihre nächste Aktion ist nicht freigegeben: 0428-318 ist derzeit planned ohne konkreten Scope/Write-Set; die vorhandene Owner-Hold-Notiz weist Katalogänderungen direkt in Produkt-PRs zurück. Keine Produktänderung dispatchen.

## Entscheidung

0428-354 bleibt `blocked`, bis unabhängige technische Review die exakten aktuellen Pins geprüft, die Entry-Point-Testumgehung bewertet und einen sicheren Korrekturpfad festlegt. Die vorläufige Implementierung/Testarbeit ist durch den Owner-Auftrag autorisiert und soll bei sicherer Scope-/Ownership-Zuweisung weitergehen; kein pauschaler Stop wegen des späteren Hosted-Gates. Das Hosted Coordinator-Gate bleibt Pflicht vor Aktivierung/Abnahme. Bis dahin kein `--handoff`, kein Auto-Release, keine Rotation und keine Freigabe von Lanes.
