# 0428-360 — Phase-1-Readinessdiagnose / w457

## Verifizierter Ausgang

PR #1918 bleibt bei Head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`; Run 46492820308, Job 142110751702 (`candidate_remote_consent_podman`) ist fehlgeschlagen. Der gesicherte vollständige Job-Log liegt unter `coordinator/.tmp/joblog-142110751702-full.txt`.

- `TestRemoteApplyCandidateConsentConnectorRuntime` endet nach 105,67 s im produktiven Apply/Readiness-Pfad mit `context deadline exceeded`; beobachtete Services sind `[]`. Das ist ein belegtes Symptom.
- H1 Admit-Race ist plausibel, aber nicht bewiesen; Log differenziert weder H1 noch H2 (2s-Admit/slirp-NAT). H3 `services=[]` ist ebenfalls nur ein beobachteter Zustand, keine bestätigte Ursache.
- Cleanup meldet separate, nonce-bezeichnete Quadlet-Einträge unter test-created `/run/user/1001/containers/systemd`; es erklärt nicht den vorherigen Apply-Timeout.
- W457 fand, dass die Readiness-Ursache nicht in der einzigen erlaubten Testdatei behebbar ist. Produktionsdateien bleiben ausdrücklich außerhalb der Karte.

## Luna-Disposition

Phase 1 ist als Diagnose akzeptiert; die Karte bleibt active, weil die Acceptance-Frage „warum timeoutet Readiness?“ noch offen ist. GO für eine begrenzte Phase 2 nur read-only: bestehende Artefakte/Logs und den bereits untersuchten Readiness-Pfad zur H1/H2/H3-Unterscheidung prüfen. Keine Produktänderung, kein Cleanup-Fix, kein CI-Lauf. Falls bestehende Evidence keine Kausalität belegt, Bericht mit exakt fehlender Beobachtung und kleinstem erforderlichen Folgeauftrag; keine Scope-Ausweitung.

Quelle: `coordinator/evidence/handoff-2026-11-30/w457-360-phase1.md`; kompletter Run-Log-Pfad oben.
