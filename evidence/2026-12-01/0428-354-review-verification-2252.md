# 0428-354 – Verifikation des unabhängigen Codex-Reviews (V2 2252)

## Prüfbasis

Unabhängige Review-Session: `codex-354review`, Session-ID `fa261c19-644d-4aa3-84f1-1373477b8922`; Bericht liegt lokal unter `coordinator/evidence/handoff-2026-12-01/354-codex-review-bound-spawn-integrity.md`. Report nennt SHA-Pins:

- `coordinator/scripts/bound_spawn.py` `dd476f23f1071228a14f91ecc25858889bd9fa50a54ee01d93b0aaac3927f522`
- `coordinator/scripts/release-lane.py` `10ed229b6a8b3dc7aa24559e5571f151a2022ac46d3fcd4b176f75e8c946dae4`
- `coordinator/scripts/handoff-ready.py` `74be6212b27e25478183f8598a50fb6f1a069cf18b9f2394d98d34f83b31c797`
- `coordinator/scripts/auto-release.py` `3e8641cec1aaecda7a1238d9f53fe807f6d9d9373e1d1eb552cb238898a1f23d`

Alle vier Pins wurden im Coordinator-Worktree erneut verifiziert. Es wurde kein Test ausgeführt.

## PO-Verifikation und Korrektur

Das unabhängige **BLOCK**-Urteil zu F2 ist bestätigt: `release-lane.py` definiert `_main(..., allow_handoff=False)` und der echte `main()`-CLI-Pfad übergibt den Parameter nie auf `True`; `auto-release.py` ruft genau den CLI-Unterprozess mit `--run --handoff` auf. Damit wird der Handoff im realen Entry-Point fail-closed abgewiesen. Die Änderung verhindert unsichere Freigabe, blockiert aber die automatische Neubesetzung.

F1 ist bestätigt: `bound_spawn.py` sichert den State nun vor Spawn und hat Recovery-Helfer, die der aktuelle `main()`-Pfad nicht aufruft; der frühere chmod-nach-Spawn-Fehler ist beseitigt, idempotente automatische Recovery bleibt unvollständig.

F3 im Reviewerbericht ist zu korrigieren. Der erwartete Drill ist vorhanden unter `coordinator/.tmp/354-nonce-candidate/test_full_bound_drill.py`, SHA-256 `1760c013e390a12757b0ebf2a879e5180dbd648bb6d0320f87ce86086cdbfeb2`, mtime 2026-12-01 21:40:40 +0100. Read-only geprüft: `run_bridge()` patcht `release._main` und ruft `original(args, allow_handoff=True)` auf. Der Test existiert; die Umgehung des echten CLI-Einstiegs ist bestätigt. Keine Tests ausgeführt.

## Disposition

0428-354 bleibt `blocked`, bis ein Korrekturpfad den echten CLI-Einstieg und die Recovery-Anbindung abdeckt, ein unabhängiger Review den korrigierten Exakt-Head bestätigt und das Hosted Coordinator-Gate bestanden ist. PR-freie Ergebnisse bleiben zusätzlich ein nicht unterstützter E2E-Pfad. Keine `--handoff`-Aktivierung, Auto-Release, Rotation oder Lane-Freigabe. Der umstrittene V2-Eintrag 2247 hat weiterhin keine Bestätigung in einer autoritativen Policy-/Task-Quelle und wird nicht angewendet.
