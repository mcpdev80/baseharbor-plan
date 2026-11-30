# 0428-360 — Phase-2-Read-only-Abgrenzung (w461)

## Kandidat und zeitliche Kette

- PR #1918: Head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`, Run 46492820308, Job 142110751702 (`candidate_remote_consent_podman`).
- Der Fixture-Poll für `LiveCapabilities` läuft mit 20-s-Deadline erfolgreich durch. Der Fehler ist später im Apply-/Readiness-Pfad bei `app_remote_candidate_consent_linux_test.go:342`; `apply` endet nach 105,67 s mit `context deadline exceeded`. `services=[]` folgt als Beobachtung auf den fehlenden `ready`-Zustand.
- Im geloggten `internal/targetsession/session.go:173` gibt es eine 2-s-Frist vor `AdmitTLSNode`; das belegt den kurzen Admit-Mechanismus. Im vorhandenen Runner-/Connector-Log fehlen jedoch Admit-/LiveCapabilities-/slirp-Traces. Eine kausale Abgrenzung Race vs. NAT-Auslöser ist deshalb UNKNOWN. H3 `services=[]` als Ursache ist widerlegt.
- Cleanup der test-eigenen Quadlet-Einträge ist separat vom Readiness-Timeout.

## Scope-Entscheidung

Karte 0428-360 erlaubt ausschließlich `cmd/baha/app_remote_candidate_consent_linux_test.go` und schließt produktive Go-Dateien explizit aus. Die Diagnose zeigt, dass der Readiness-Fehler nicht in dieser Fixture-Datei behebbar ist. Kein Produktcode-GO, kein CI-Rerun und keine Cleanup-only Candidate-Runde; die frühere PO-Vorgabe verlangt einen einheitlichen Kandidaten nach geklärter Readiness-Ursache.

Daher ist die Karte bis zu einer Owner-Entscheidung über einen getrennten, exakt gescopten Transport-/Connector-Pfad blockiert. Empfehlung: Scope für eine neue Read-only/Implementierungs-Karte erst festlegen, wenn die fehlenden Admit-/Runner-Belege oder eine explizite technische Hypothese vorliegen. Consent, Authentisierung, Digest-Prüfung und refusal/no-mutation bleiben unberührt.

Quelle: `coordinator/evidence/handoff-2026-11-30/w461-360-phase2.md` und vollständiger Job-Log `coordinator/.tmp/joblog-142110751702-full.txt`.
