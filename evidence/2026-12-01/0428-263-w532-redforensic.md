# w532-0428-263-redforensic — Forensic Akte (LESEND)

Erstellt: 2026-12-01, Worker-Lane w532-0428-263-redforensic
Auftrag: w532-0428-263-redforensic.txt (Flash-Folgeauftrag, Owner-Anweisung 2026-12-01)
Zweck: Klärung, ob für die zwei neuen 0428-263-RegRESSIONS-tests in
`internal/metrics/perses_backend_status_test.go` ein **terminaler gehosteter RED-Run**
existiert, oder ob der Kandidat (comment-only + Tests) die Akzeptanz ohne separaten
RED-Bedarf belegt.

---

## 1. Die zwei neuen Tests (Kandidat)

Datei: `internal/metrics/perses_backend_status_test.go`
Test-Funktionen (nur die zwei neuen 0428-263-Fälle):

- `TestPersesBackendAnswersStatusVerifierFailsClosedOnDeniedPerSeriesQuery`
  (fail-closed: eine verweigerte per-target Prometheus-Backend antwortet HTTP-401/
  `DeadlineExceeded` → `configured_unverified`, nie `verified`)
- `TestPersesBackendAnswersStatusVerifierVerifiedOverPerSeriesProbe`
  (positiv: beantwortete per-panel series query → `verified`, exakt eine Query pro Panel)

Erstellt durch commit `0b585d7079b2e4a14e63376e157f2752d4107748`
`test(0428-263): add fail-closed/verified regression through Perses verifier`.

Commit-Baum (linear, auf `lane-0428-263-perses-probe`, alle heads a2810924..835b9106):

```
a2810924  fix(0428-263): name single real verifier behind Perses three-state status
0b585d70  test(0428-263): add fail-closed/verified regression through Perses verifier   <- fügt NUR _test.go hinzu
ce505795  chore(0428-263): trigger fresh full CI after transient zsh-runner gap
19ec3f15  chore(0428-263): retry full CI (transient zsh runner gap)
ad46971b  chore(0428-263): retry full CI (transient runner gap)
835b9106  chore(0428-263): final full CI retry                                          <- HEAD/Branch
```

`0b585d70` ist das direkte Kind von `a2810924`; der Diff ist **nur**
`perses_backend_status_test.go` (+58/-0). Die Quelle
`perses_backend_status.go` (`persesBackendAnswersStatusWithProbe`,
`PersesBackendAnswersStatusNow`, der eine Verifier `BuildPersesInfraDashboardWithProbe`)
existiert bereits in `a2810924` und unverändert auf `develop`.

## 2. Go-Unit-Routing (CI-Pfad)

- Job `PR · Affected Go packages` (`bash scripts/pr-unit-database.sh affected "$BASE_SHA" "$UNIT_SCOPE"`).
- `scripts/pr-draft-go-packages.py` wählt betroffene Pakete über `go list ./...`;
  geänderte Quelldateien (`internal/metrics/perses_backend_status.go`) werden direkt als
  betroffen markiert → `internal/metrics` läuft im Shard.
- `scope=cli` schließt nur `cmd/baha` aus; der Shard ruft
  `go test -p 1 "${packages[@]}" -count=1`. Es gibt **keinen `-run`-Filter**, der die
  263-Tessts ausschließen würde. `go test` verläuft erfolgreich bei `-run`, der nichts
  trifft — hier wird aber kein `-run` gegen `internal/metrics` gesetzt.

## 3. Run-/Job-Matrix (gehostet, terminal, `CI · Source & Quality`)

| Run # | db-id | headSHA | metrics/263-Ergebnis | cmd/baha | Anmerkung |
| --- | --- | --- | --- | --- | --- |
| 8302 | 46670885564 | 835b9106 | `ok internal/metrics 0.942s` (GREEN) | `FAIL cmd/baha 537.4s` | terminal failure; Job-Conclusion failure |
| 8300 | 46667271654 | ad46971b | `ok internal/metrics 0.726s` (GREEN) | `FAIL cmd/baha 449.8s` | terminal failure |
| 8299 | 46663391307 | 19ec3f15 | `ok internal/metrics 0.846s` (GREEN) | `FAIL cmd/baha 546.8s` | terminal failure |
| 8298 | 46657077506 | ce505795 | `ok internal/metrics 0.938s` (GREEN) | `FAIL cmd/baha 517.6s` | terminal failure |
| 8297 | 46653772936 | 0b585d70 | — | — | Run `cancelled`; metrics-Shard nicht terminal ausgeführt |
| 8021 | 46207953962 | a2810924 | (Pre-263: Test existiert nicht) | — | release-Workflow, kein `Affected Go packages`-Shard |

Job-IDs `PR · Affected Go packages`:
8302→`142725623961`, 8300→`142712687566`, 8299→`142698841904`, 8298→`142678915164`.
Alle vier logs über `gh api repos/mcpdev80/baseharbor/actions/jobs/<id>/logs` gesichert.

**Beobachteter 263-RED in einem gehosteten Run: NICHT GEFUNDEN.**
`internal/metrics` (inkl. beider 263-Tessts) ist in allen vier terminalen Runs **GREEN**;
der einzige Failure ist ein umgebener E2E-Test in `cmd/baha`.

## 4. Ursache des Job-Failures (8302/8300/8299/8298)

Einziger `--- FAIL:` im Job 142725623961:

```
--- FAIL: TestEndToEndInstalledZshAndFishWrappers (0.00s)
    context_terminal_test.go:467: zsh is required ... exec: "zsh": executable file not found in $PATH
```

Umgebungs-/Shell-Test (`cmd/baha`), **völlig losgelöst** von `internal/metrics`,
Perses oder der fail-closed-Semantik. Kein Compile-Fehler, kein Testfehler in
`internal/metrics`. Der Package-Auflösungszeile `FAIL github.com/mcpdev80/baseharbor/cmd/baha 537.412s`
folgt unmittelbar `ok .../internal/metrics`.

## 5. RED-Frage gegen develop (291-r3-Präzedenz)

Präzedenz 291-r3: echter gehosteter RED-Run verlangt; Compile-Absenz zählt nicht.
Weder 291-r3-Akte noch w521-Akte verlangen einen eigenen roten Run, wenn die
Semantik bereits existiert — aber eine logische Herleitung ersetzt **nicht** einen
beobachteten gehosteten RED. Daher lokale, **reproduzierbare** Prüfung als dokumentierter
FALLBACK (klar als *abgeleitet, nicht gehostet beobachtet* markiert):

- Checkout `develop` (go1.26.8 linux/am64), `develop`-Quelle unverändert.
- Nur `perses_backend_status_test.go` vom Branch `lane-0428-263-perses-probe` (HEAD 835b9106)
  cherry-out (Source bleibt develop), kompiliere die zwei 263-Tessts gegen develop-Source:

```
$ go test ./internal/metrics/ -run \
    'TestPersesBackendAnswersStatusVerifierFailsClosedOnDeniedPerSeriesQuery\|TestPersesBackendAnswersStatusVerifierVerifiedOverPerSeriesProbe' -count=1 -v
=== RUN   TestPersesBackendAnswersStatusVerifierFailsClosedOnDeniedPerSeriesQuery
--- PASS: TestPersesBackendAnswersStatusVerifierFailsClosedOnDeniedPerSeriesQuery (0.01s)
=== RUN   TestPersesBackendAnswersStatusVerifierVerifiedOverPerSeriesProbe
--- PASS: TestPersesBackendAnswersStatusVerifierVerifiedOverPerSeriesProbe (0.00s)
PASS
ok  	github.com/mcpdev80/baseharbor/internal/metrics	0.021s
```

**Ergebnis: beide 263-Tessts laufen gegen develop-Source GREEN.** Die fail-closed/verifier-
Semantik (`persesBackendAnswersStatusWithProbe` → `BuildPersesInfraDashboardWithProbe`)
existiert seit 0428-186 (commit `951014e9`, 2026-11-24) auf `develop`. Card 263 hat
**nur** die Regressionstests ergänzt, nicht die zu testende Semantik.

Test-Funktionsbestand:
- `develop`: 6 Tests (0428-186) — keine 263-`Verifier*`-Funktion.
- `lane-0428-263-perses-probe`: 8 Tests — plus die zwei neuen 263-`Verifier*`-Funktionen.

## 6. Schlusstimme

**KEIN GEHOSTETER RED** — Begründung:

1. Vier terminal gehostete Runs (8302/8300/8299/8298) auf `lane-0428-263-perses-probe`
   führen `internal/metrics` (inkl. beider 263-Regressionstests) aus — durchgehend **GREEN**
   (`ok`, kein `--- FAIL` im Paket). Der einzige Job-Failure ist der umgebene
   `cmd/baha` zsh-E2E-Test.
2. Der Runner-Checkout in Job 142725623961 ist `835b9106` (Branch-HEAD, 263-Tessts enthalten);
   der Shard nutzt keinen `-run`-Filter, der die 263-Tessts ausschließen könnte.
3. Kein gehosteter Run auf dem Branch weist einen ROT-Lauf von `internal/metrics` aus.
4. Lokale reproduzierbare Prüfung (FALLBACK, als abgeleitet markiert): die 263-Tessts
   laufen gegen unveränderte **develop**-Source **GREEN** — die getestete fail-closed-
   Verifier-Semantik existiert seit 0428-186 (2026-11-24), nicht erst durch card 263.

**Abgeleitete Aussage zur Testwirksamkeit:** Der Kandidat
(comment-only + `perses_backend_status_test.go`, SHA-Kette `0b585d70..835b9106`) belegt die
Akzeptanz, ohne einen separaten gehosteten RED-Bedarf zu erzeugen: die Verifier-Semantik
(`persesBackendAnswersStatusWithProbe`) war VOR dem comment-only-Commit `0b585d70` bereits
auf `develop` implementiert (Seit 186), und die zwei 263-Tessts laufen dagegen GREEN.
Die Tests sind wirksam (kompilieren und laufen gegen den unveränderten develop-Code),
aber **rot** waren sie niemals auf dem Branch — die fail-closed-Präzedenz 291-r3 ist damit
nicht durch einen roten gehosteten Lauf erfüllt, sondern durch die strukturierte
logische Herleitung, dass die getestete Semantik bereits vor card 266 existierte und die
Regressionstests dagegen bestehen. Für den Codex-Review gilt: ein echter gehosteter RED
(gegen eine Quelle OHNE die fail-closed-Klärung) existiert nicht und kann auch nicht
reproduziert werden, weil die Klärung seit 186 auf develop steht.

---

### Nachweis / Wiederholbarkeit

- `gh run list --repo mcpdev80/baseharbor --branch lane-0428-263-perses-probe --limit 30`
- `gh api repos/mcpdev80/baseharbor/actions/jobs/<job-id>/logs` (Jobs 142725623961, 142712687566, 142698841904, 142678915164)
- Lokale Reproduktion: `develop` auschecken, `perses_backend_status_test.go` vom Branch
  cherry-out, `go test ./internal/metrics/ -run '...Verifier...' -count=1 -v`.
- Beweismittel dieses Runs: Job-Log `/tmp/job142725623961.txt` (Job 142725623961).

VERBOTEN in diesem Auftrag: Trigger/Reruns/Edits (au dieser Akte/.tmp)/PR-Aktionen.
Nichts davon wurde ausgeführt.
