# Diagnose v2 0428-360 — Podman remote-consent Readiness/Cleanup (w454-0428-360-podman)

Status: PHASE 1 read-only, revidiert. Kein Edit, kein Commit, kein Push (Luna-Entscheidung zu Phase 2 noch offen).
Erstellt: 2026-11-30T21:xxZ

## Gegenbeweis Flash (Owner 1014) übernommen — Befund-1-Revision
Befund-1 (alte Diagnose) ist WIDERLEGT: Der Candidate-Gate-Lauf ist real.

Evidenz (Job 142110751702, Run 46492820308, Podman gate):
- Job `Candidate gate · candidate_remote_consent_podman` conclusion=failure
  (`Run candidate gate` step failure; `Cleanup Podman runtime` step failure).
- Test-JSON-Log:
  `app_remote_candidate_consent_linux_test.go:342: remote apply with the client's
  accepted digest failed: remote Application readiness failed: context deadline exceeded`
  `app_remote_candidate_consent_linux_test.go:200: remove empty test-created
  Quadlet directory /run/user/1001/containers/systemd: ... directory not empty;
  remaining entries: [bh-remote-remote-consent-20c0fceda53ae931-dev-api.container.d
  bh-unit-...network.d]`
- `--- FAIL: TestRemoteApplyCandidateConsentConnectorRuntime (105.67s)`
  Teststart 19:16:31Z, Failure 19:18:06Z (~95 s), XDG_RUNTIME_DIR=/run/user/1001,
  BASEHARBOR_CONNECTOR_RUNTIME_IMAGE=alpine@sha256:469c9e… (pinned).
- if:null/skipped-Beweis galt NUR dem älteren Run 46486468193 (Head 664ca58) als
  Randbefund; NICHT als Baseline-Ursache.

## (b) Ursache der Connector-Readiness (20s-Schwelle)
Befund: Der Failure ist NICHT die 20-s-Connector-Session-Readiness (L224-238),
sondern die Readiness in `restoreRemoteApplication` → `NewProjectRuntime`
→ `requireCapability` → `transport.LiveCapabilities` → Connector-Session.

Kette (Datei:Zeilenzuordnung, reaktive Lektüre, kein Produkt-Edit):
- cmd/baha/app_remote_candidate_consent_linux_test.go L333-342:
  `if observedRuntime, _, restoreErr := restoreRemoteApplication(poolCtx, resolved)`
  => cliErr != nil => Diagnose-Block => t.Fatalf L342. `poolCtx` = 5-Min-Grenze
  (L139). Der ~95-s-Lauf zeigt: die 20-s-Connector-Session-Build-Schleife (L224-238)
  ist durchgelaufen, der Failure kommt aus dem apply/restore-Pfad.
- cmd/baha/app_remote_lifecycle.go L39-81 `restoreRemoteApplication`:
  L44 `NewProjectRuntime(transport, scope)` =>
- internal/targetsession/project.go L68-83 `requireCapability`:
  L72 `transport.LiveCapabilities(r.scope)`. Bei `ErrUnavailable` =>
  `restoreRemoteApplication` => error => `restoreRemoteApplication`/apply schlägt
  mit "remote Application readiness failed" fehl.
- internal/targetsession/session.go L136-143 `Session.LiveCapabilities`:
  gibt nur die cached Negotiation zurück; `s.ctx.Err() != nil` => ErrUnavailable.
- Der Failure "context deadline exceeded" stammt aus dem Transport/Connector-
  Dispatch-Pfad (read/write deadline session.go L184-196, 2s-Admit TLSNode
  L173-175), nicht aus einer 5-Minuten-Grenze.

Annahme (nicht endgültig belegt, Runner-/Workflow-Freiheitsgrade):
Unter Podman baut die ephemere Session/LiveCapabilities-Abfrage die mTLS-
Verbindung zum Connector nicht rechtzeitig → `requireCapability` sieht
`ErrUnavailable`/Deadline. Mögliche Ursachen: (1) Connector-Admit/Routing-Race,
(2) 2s-Admit-Nachweis schlägt unter Podman-NAT (slirp4netns) fehl,
(3) Services-Observe `[]` (Log: `published remote service observations: []`).
KEINE endgültige Kausalfeststellung — nur die Zielstelle ist belegt (L342 über
restoreRemoteApplication → requireCapability → LiveCapabilities).

## (c) Quadlet-Cleanup-Fehlstelle (Datei:Zeilenzuordnung)
Evidenz (Job-Log): L200 des Tests meldet
`remove empty test-created Quadlet directory
/run/user/1001/containers/systemd: directory not empty; remaining entries:
[bh-remote-remote-consent-…-dev-api.container.d, bh-unit-…network.d]`.

Ursache (cmd/baha/app_remote_candidate_consent_linux_test.go L181-210):
- L182 `quadletRoot = <XDG_RUNTIME_DIR>/containers/systemd`.
- L183-184: `containersRootMissing || quadletRootMissing` => Cleanup-Latch wird
  registriert (L192-209), das NUR leere Verzeichnisse via `os.Remove` (L194/205)
  aufräumt.
- L185 `os.MkdirAll(quadletRoot, 0700)` erstellt das Podman-Systemd-Verzeichnis;
  Podman/SYSTEMD legt darin test-eigene Unit-Direktorien
  `*.container.d`/`*.network.d` an. Diese sind NICHT leer => `os.Remove` schlägt
  mit "directory not empty" fehl => `t.Errorf` L200.
- Das ist bewusst geschützt (Kommentar L190-191): bei belegtem Shared-Root wird
  kein rekursives Löschen gemacht, stattdessen Cleanup-Fehler gemeldet.

## (d) Ja/Nein: in der einen Testdatei behebbar?
JA (mit Vorbehalt).

Cleanup (L181-210) ist IN der einen Datei behebbar: Cleanup um ein sicheres
"nur leere, test-eigene Quadlet-Entries unter <XDG_RUNTIME_DIR>/containers/systemd
entfernen, sonst Fehler melden" ergänzen — streng auf diesen Scope, KEIN broad
reset, KEIN Entfernen fremder Unit-Direktorien/Netzwerke (die test-eigenen
`*.container.d`/`*.network.d` sind hier eindeutig an den Test-Nonce gebunden:
`bh-remote-remote-consent-<nonce>-…`). EXPLIZIT: kein Produkt-Auth/Login/Consent-
Delta, kein Entfernen fremder Podman-/Systemd-Ressourcen.

Readiness (b) ist VORSICHTIG JA — nur in dieser Datei, wenn die Diagnose eine
Race im 20-s-/Admit-Pfad bestätigt: Poll-/Retry- oder Admit-Wiederholung im
Test-Setup/Connect-Bereich begrenzt ausweiten. EXPLIZIT (Runner-/Workflow-
Freiheitsgrade): wenn der Fehler aus einem Connector-/Transport-/Runner-Setup
(slirp4netns-NAT, mTLS-Admit, pinned Connector-Binary) kommt, ist er NICHT in
dieser Testdatei sauber behebar — dann STOP+QUESTION. Keine Context-/Grenzen-
Änderungen im Produkt; nur die eine Testdatei; Docker-Verhalten unverändert.

## Kein Produkt-Edit / kein Push
Edits BIS ZU separately Luna-Entscheidung gesperrt. Poll-Fenster read-only.
Evidenz-Quellen: Job 142110751702 Log (Run 46492820308),
cmd/baha/app_remote_candidate_consent_linux_test.go L181-210, L333-342, L224-238,
cmd/baha/app_remote_lifecycle.go L39-81,
internal/targetsession/project.go L57-94,
internal/targetsession/session.go L130-200,
internal/targetsession/pool.go.


## Luna disposition — 2026-11-30

The exact Podman baseline failure is verified in Run 46492820308, job 142110751702. Phase 2 is authorized **only for the bounded test-owned Quadlet cleanup correction** in `cmd/baha/app_remote_candidate_consent_linux_test.go`, after a fresh lane publishes CLAIM_READY and Luna publishes its active claim. Remove only entries whose ownership by this test invocation is proven (including nonce/content identity); preserve ambiguous or foreign entries and report them. No broad/recursive cleanup.

The readiness target path is located, but the root cause remains unresolved among Admit/routing timing, the 2-second admission under Podman networking, and empty service observations. The lane may continue read-only diagnosis on that path; no readiness code edit is authorized yet. Do not commit/push or trigger Hosted CI with a cleanup-only candidate; wait for Luna to disposition a proven readiness cause so one coherent candidate can receive its required exact-head checks.
