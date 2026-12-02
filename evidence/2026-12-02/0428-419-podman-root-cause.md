# Podman-Gate-Fehler — Trennung der drei Hypothesen (H1/H2/H3)

Lane: `w629-0428-419-419readonly` — strikt **read-only** (kein Edit, Build, Test, Commit, Push, CI, PR, kein Subagent).
Karte: 0428-419 (t-20261202-0428-360-podman-root-cause-review), Luna-Disposition 3255.
Basis-Evidenz: Vorgänger-Lane `w623-0428-360-360consentslice` (30-root-cause.md + 201–278).

## Exakter Snapshot (frisch gemessen)

- **PR #1918** Head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`, Branch `codex/m2-consent-on-m1`.
- **develop** (Remote-Head): `df7b974c0a3c4dc67d7595465f27bc710509acb8`.
- Referenzierte Gate-Outcomes (Hosted CI, aus `201-final-execution-scan.txt`):
  - `candidate_remote_consent_podman` **job 142110751702 — FAILURE**, Run **46492820308**.
  - `candidate_remote_consent_docker` **job 142110751609 — SUCCESS**, Run **46492820308**.
- Branch unverändert auf `bb65fbb4c` (kein eigener Push nötig; Lane read-only).

## Grundtatbestand (reproduzierbar, bytegleich)

Der Test `TestRemoteApplyCandidateConsentConnectorRuntime` (cmd/baha) scheitert auf
Podman mit `remote Application readiness failed: context deadline exceeded`
(internal/application/remote_application_lifecycle.go:97, `waitRemoteApplication` 90s-Budget),
nach ~105s (4f84e0a69: :328 nach 94.75s; bb65fbb4c: :342 nach 95.04s). Docker bb65fbb4c
**PASSES in 13.28s** (13.27s-Step: `113-docker-4f84-job.log`, Step5 raw).

Der gemeinsame Pfad Stage→Publish→Apply/Readiness ist identisch (app_remote_lifecycle.go,
Connector-Pin 365094890). Docker-Pass beweist: Stage, Publish, Compose-Apply und Readiness
funktionieren. Der Podman-Unterschied liegt damit nach `Publish`/`Apply`, konkret in der
Quadlet-Aktivierung (`enable=true`).

Drei trennbare Hypothesen:
- **H1** Container-Request (Invoke) fehlgeschlagen.
- **H2** Quadlet-Aktivierung fehlgeschlagen oder nie ausgelöst.
- **H3** Container wurde wieder erzeugt und sofort entfernt (Cleanup/Race).

---

## Trennung H1 vs. H2/H3 — belegt (Invoke liefert keinen Fehler)

**Zitat + Beleg:** Im bb65fbb4-Podman-Volloutput (`234-bb65-full-output.txt`) steht am
Fatal-Punkt:

```
published remote service observations: []
connector log:          (0 Byte — Normalzustand)
```

```
app_remote_candidate_consent_linux_test.go:342: remote apply with the client's accepted
  digest failed: remote Application readiness failed: context deadline exceeded
```

**Quellcode, belegt:**
- `internal/targetsession/project.go:85-110` (`invoke`): Ein Invoke-Fehler der Kette wird
  **sichtbar** weitergegeben — `response.Success == false` → `errors.New("admitted remote
  project operation failed; reconcile before retrying")`, `transport.Dispatch`-Fehler →
  `ErrUnavailable`, Response-Identitäts-Mismatch → `remote project response identity differs`.
  Es gäbe also keine *Stille*, wenn `runtime.quadlet.apply` oder `runtime.compose.apply`
  einen Invoke-Fehler zurückwürfe.
- Die Quadlet-Aktivierung geht über `runtime.quadlet.apply` mit `Enable: true`
  (`internal/targetsession/project.go:305-321`; `applyQuadletFile` :66-73 Payload
  `{file, content, enable=true, project_directory}`, `ApplyQuadletGraph` :39-74).

**Schluss:** Die Kette Stage→Publish→`runtime.quadlet.apply`**(enable=true)** gibt
`Success=true` zurück (sonst „admitted … failed", nicht „readiness failed"), **aber der
Container ist nicht live** (`published remote service observations: []`,
`resource.list` leer). Damit ist **H1 (Invoke-Erfolg der Kette) ausgeschlossen als
Ursache** — der Invoke war erfolgreich; der Fehler taucht erst in der 90s-Readiness-Abfrage
auf. H1 kann also nicht die Ursache sein; die Trennung ist durch den Erfolg der Kette vs.
die leese Remote-Beobachtung gegeben.

---

## Trennung H2 vs. H3 — die eigentliche Beweisücke

**Beobachtung, die H2 vs. H3 trennt:** Es reicht **nicht**, zu sehen, dass am Fatal-Zeitpunkt
kein Container da war (beide machen das!). Entscheidend ist, **ob je ein Container existierte**
→ dafür sind zwingend **schreib Zugriffe / nicht im Artefakt-Korpus** nötig:

- **Systemd-/Journal-Log des Connectors:** `podman inspect`/`systemctl --user status` über die
  ganze 90s-Periode (Startzeit, Exit-Code, Exit-`MainStatus`). Der Artefakt-Korpus enthält
  **kein** Connector-/systemd-seitiges Laufzeit-Log: das exec-Fenster `19:16:31.5→19:18:06.5`
  enthält **null Diagnose-Zeilen** (`271-podman-midraw.txt`, JSONL `output`-Events nur
  `ObserveProject`/`resource.list`; `276-4f84-exec-window.txt`: count 0).
- **Connector-stderr:** der gepinnte Connector schreibt **nur bei Fatalität** auf stderr
  (`main.go:55`, belegt durch 0-Byte-Log). Kein Zeugnis für/gegen Start/Exit des Containers.

**Zwei gegenläufige Podman-Reset-Signaturen (allein trennbarn, aber nicht H2/H3-zuschreiben):**
- Podman bb65fbb/4f84e0a (`258-cleanup-step-podman.txt`, step7): `containers: none` **und**
  `networks: removing 1 target(s)`. Das Test-eigene Podman-Netzwerk ist real vorhanden; die
  Quadlet-Unit-Verzeichnisse `.container.d`/`.network.d` existieren (`234`, Test-Fehler
  `:200 … remaining entries: [bh-remote-…-api.container.d bh-unit-….network.d]`).
- Podman 495cd (`267-495cd-cat-stream.txt`, step7): `containers: none` **und**
  `networks: no BaseHarbor-owned targets` — der Pre-Publish-Fail (Projektionsvalidierung,
  `cmd/baha app_remote_candidate_consent_linux_test.go:328` →
  `internal/application/remote_application_projection.go:120`, compose.yaml ohne Healthcheck).

→ `networks: removing 1 target(s)` belegt nur, dass ein **Netzwerk** publiziert wurde; es
sagt **nichts** darüber, ob je ein **Container** lief (H2 „niemals gestartet" vs. H3
`up→exited→removed`). Beides passt zu „containers: none" am Reset-Zeitpunkt.

**Beleg für „Container nie" (stark, aber nicht H2-vs-H3-entscheidend):** Der `resource.list`
um `19:18:06.548` (innerhalb des 90s-Budgets, also nach mehreren Poll-Schleifen) ist leer —
bei H3 müsste ein Container irgendwann zwischen `Apply` und `19:18:06.5` sichtbar geworden sein;
ein Start-/Exit-Ereignis im systemd-Journal wäre das Zeugnis, das fehlt.

**Ergänzend zur Timing-Widerspruchslage (H3-Wahrscheinlichkeit):** `internal/targetsession/
project.go:106-107` (`invoke`): `deadline := now.Add(2 * time.Minute)`,
`if bound, ok := ctx.Deadline(); ok && bound.Before(deadline) { deadline = bound }`. Der
90s-Budget von `waitRemoteApplication` ist also **kürzer** als ein möglicher 2-min-Invoke.
Bei H1 (blockierte Requests) wäre eine Blockade mit 495cds identischem Stage/Publish-Code
(2,81s-Fail **vor** Stage/Publish, kein 90s-Hängen) unwahrscheinlich; bei H3 wäre ein
`up→exited`-Container ohne Journal-Beugnis nicht belegbar.

### Was nötig wäre, um H2/H3 abschließend zu trennen
1. **systemd --user Journal** des Connectors während `19:16:31→19:18:17` (Container-Startzeit,
   `MainExitStatus`, `MainExitCode`). H2 = keine aktive Unit; H3 = Unit `active→activating→
   failed` mit Exit-Code. → **schreibzugriffsbedürftig / außerhalb des Artefakt-Korpus.**
2. **`podman ps -a --filter …`-Historie** pro Nonce/`com.docker.compose.project`-Filter über
   die 90s (Existenz/Exit von `bh-remote-remote-consent-<nonce>-dev`). H3 = Eintrag
   `created/exited`; H2 = kein Eintrag je. → **schreibzugriffsbedürftig.**
3. Bei `Enable:true` zusätzlich `daemon-reload`/`restart`-Rückgabe des Connectors (`manager.go`
   `applyOwnedActivation` → `systemctl --user daemon-reload` + `restart`; in 278 captured):
   liefert `restart` **keinen** Fehler (`return err` erst nach `restart`), also schlägt ein
   stiller Neustart-Fehler **unsichtbar** durch → das ist genau die H2-Mechanik.

→ Für (1)/(2) ist ein **schreib Zugriff auf Produktcode oder die Laufumgebung nötig**
(Journal/ps-Historie, ggf. gezielter `podman logs`/`systemctl`-Aufzeichnung im Gate). Das
übersteigt die read-only Lane und die Zwei-Dateien-Scope-Grenze der Vorgänger-Karte.
Begründeter Vorschlag für eine Folgekarte siehe unten.

---

## Ergebnis der Trennung

- **H1 (Invoke-Erfolg der Kette als Ursache):** durch `project.go:85-110` (sichtbare Invoke-
  Fehler) **ausgeschlossen** — die Kette gab `Success=true` (sonst „admitted … failed").
- **H2 (Quadlet-Aktivierung still fehlgeschlagen, `enable=true` → `systemctl restart` ohne
  Fehler durchgedrungen):** mit den Artefakten am wahrscheinlichsten; aber **nicht bewiesen**.
- **H3 (Container gestartet und sofort entfernt):** durch `resource.list` leer +
  `containers: none` am Reset unwahrscheinlich, aber **ohne Journal/ps-Historie nicht
  endgültig auszuschließen**.
- **Trennung H2 vs. H3 erfordert schreibzugriffsbedürftige Laufzeit-Diagnose** (systemd-Journal,
  `podman ps -a`-Historie), die außerhalb des Artefakt-Korpus und dieser read-only Lane liegt.

## Begründeter Folgekarten-Vorschlag (Schreibzugriff nötig)

Karte „Podman-Quadlet-Aktivierung: stiller `systemctl --user restart`-Ausfall bei `enable=true`".
Nicht hier implementieren (read-only, Owner-Regel Mission). Ziel: (a) Laufzeit-Diagnose im
Podman-Gate erzwingen (Connector-stderr bei Non-Fatalität freigeben, Journal/`ps -a`-Historie
pro Nonce protokollieren), (b) bei `Enable:true` den `restart`-Fehler von `applyOwnedActivation`
(`manager.go`) **sichtbar** zurückgeben statt still zu durchdringen, (c) optional Diagnose-
Shortening im read-only 90s-Budget (`waitRemoteApplication`, separate Qualität, nicht Ursache).
Reiner Diagnose-Fund (ohne Produkt-Änderung) bleibt read-only machbar.

## Grenzen / Compliance

- **Read-only eingehalten:** nur `read`/`cat`/`grep`/`sed`/`git show`/`git ls-remote`; kein
  Edit, Build, Test, Commit, Push, CI/`workflow_dispatch`/Rerun, kein PR.
- **Fremde Arbeitsbäume nicht berührt:** baseharbor-Repo steht auf `_w624-catalogfix` mit
  uncommitted `scripts/pr-gate-plan.py`/`test_pr_gate_plan.py` + untracked lane-/worktrees/
  — nur lesend referenziert.证据 nur aus dem published PR-Head + öffentlichem develop.
- **Keine Subagenten** (AGENTS 4.8); keine Plan-Publikation; kein Write-Set auf Produkt/CICD.
