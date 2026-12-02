# w608-0428-247 — Card 0428-247 (t-20261122-target-create-operator-auth-decision)

## Ergebnis
- PR: mcpdev80/baseharbor#1934 (base develop), Head: f4a906e556cb88d9be1a2c557f8a2e5de43d41c1
- Branch: lane-0428-247-target-create-authroute ab origin/develop df7b974c0a3c4dc67d7595465f27bc710509acb8 (ls-remote verifiziert)
- Produktanteil: cmd/baha/main.go — cliLocalWorkloadOperation mappt `target create NAME ...` (len>2) auf die registrierte
  Machine-Operation `target.create`; Guard (mcp.go), Grant-Set (operatorauth.LocalWorkloadOperation) und Read-Pfade unveraendert.
- Boundary-Tests: cmd/baha/target_create_authorization_test.go
  - positiv: TestTargetCreateAuthorizedOperatorPassesCommandBoundary (verifizierter Operator passiert target.create-Boundary)
  - negativ fail-closed: TestTargetCreateUnauthenticatedCallerDeniedFailClosed (authentication_failed +
    reason operator_authentication_required ueber AuthorizationDecisionFromContext) und
    TestTargetCreateCommandEntrypointDeniesUnauthenticatedCaller (runWithIO-Entrypoint, Persistierung verweigert)
  - Mapping-Tabelle: TestCLITargetCreateMapsOntoTheRegisteredOperation (inkl. Geschwister-Commands, Wizard-Form)

## Bewiesene Seam
createTargetDefinition -> authorizeTargetCreation -> authorizeMCPOperation("target.create").
Befund (dokumentiert, nicht geaendert): mit der Route allein bleibt der unauthentifizierte LOCAL-Pfad fail-closed,
weil `target.create` nicht in operatorauth.LocalWorkloadOperation gelistet ist (interner Grant fuer app-Workloads;
Write-Set-Grenze der Karte). Eine lokale Freigabe ohne OIDC waere eine Policy-Aenderung und ist hier nicht implementiert.
Der autorisierte Weg ueber einen verifizierten Operator ist beide Directions getestet. Die #1746-Gate-Lane nutzt den
test-only Operator-Context (ci_integration_operator_enabled.go) fuer ihr Bootstrap-Target-Create; das bleibt unberuehrt.

## Hinweise
- Bestehendes zz_probe_test.go (CI-Re-Schedule-Relikat aus develop-Historie, w057 f93564a0d) wurde absichtlich NICHT
  entfernt (nicht mein Write-Set).
- CI-Routing-Delta: keines. Neue Tests sind normale Package-Tests und laufen in den `Go unit · cli-*` Shards
  (Entdeckung via `go test ./cmd/baha`); "Affected Go packages" und "Native gate plan" bestaetigen die Auswahl.

## Identitaet
git config --show-origin user.name =>
  file:.../.git/config  w608-0428-247-247authroute
  file:.../.git/worktrees/w608-0428-247-authroute/config.worktree  w608-0428-247-247authroute (worktree-local gesetzt)
Commit f4a906e55 Autor: w608-0428-247-247authroute <w608-0428-247-247authroute@users.noreply.github.com>

## Hinweis Uebergabekanal
Die END-Zustellung (2868) meldete den Lauf als uebergeben, bevor das terminale Ergebnis feststand. Die
Korrekturmeldung (FAIL durch kartenfremden Flaky) konnte NICHT per `v2-handoff.py post` zugestellt werden: der
Skript-Caller (CODEMAN_SESSION_ID 9578fc3b-…) erscheint nicht in /api/sessions ("caller session is not live", HOLD
bei jedem Versuch, auch nach Wartepausen; erste Posts 2836/2868 gelangen). Diese Evidence-Datei ist der dauerhafte
Nachweis. Flash-Facts: PR #1934, Head f4a906e556cb88d9be1a2c557f8a2e5de43d41c1, Run 46839979224 terminal,
einziger FAIL = TestUpNameResumesThroughCommandEntrypoint (cli-2 runtime-integration, "failed to connect to the
docker daemon" im Compose-Down-Cleanup) — kartenfremd; gleiches Muster auf develop (Run 46803428214 cli-1,
Run 46797785314 cli-3). Saemtliche übrigen Pflicht-Checks (Validation, Go unit cli-0/1/3, Exact Candidate,
Affected Go packages, Trusted Plan, Source format, Workflow policy, Demo Pin, Focused Python, Runner Interface,
Native gate plan) = pass. Native/Selected data-capabilities-Jobs endeten als "cancelled" (Superseded/Queue).
Kein lokales Rerun-Verbot: ein Reattempt derselben Konfiguration wuerde denselben Flaky erneut riskieren;
Disposition (Rerun oder Befund) bei Flash/Luna.

## Laeufe
- Run 46839979224 (PR-Kandidat, Head f4a906e55, Versuch 1) per `ci-watch.py handoff` an Flash uebergeben,
  inklusive der laufenden Jobs: Go unit cli-2, Native docker/podman data-capabilities, Selected Runtime docker/podman.
- Endstand: Go unit cli-0/1/3 pass, cli-2 FAIL (nur der kartenfremde Flaky oben); Validation cli-gofmt/cli-vet/
  cli-build/source-contracts pass; Exact Candidate, Affected Go packages, Native gate plan, Trusted Plan, Source
  format, Workflow policy, Demo Pin, Focused Python, Runner Interface pass; Native/Selected data-capabilities
  cancelled (Superseded/Queue); alle uebrigen Jobs skipping (nicht betroffen).
- Stand der Uebergabe: cli-0/1/3, alle Validation-, Exact Candidate, Affected Go packages, Trusted Plan, Source
  format, Workflow policy, Demo Pin, Focused Python, Runner Interface, Native gate plan = pass; Rest in_progress.
- Nachtrag (terminale Beobachtung): Lauf 46839979224 endet in einem PREXISTIERENDEN, kartensfremden Flaky:
  `TestUpNameResumesThroughCommandEntrypoint` (cli-2, runtime-integration) failt mit "failed to connect to the
  docker daemon" im Compose-Down-Cleanup; ein gleiches Muster existiert auf develop-Branch-Pushes (z.B.
  Run 46803428214, develop 8b011587, cli-1 FAIL 2026-12-01 18:05; Run 46797785314 cli-3 FAIL 17:25).
  Kein Zusammenhang zu den Write-Sets dieser Karte; Failures der beiden anderen cli-Shards: keine.
- Native/Selected-Runtime data-capabilities-Jobs blieben lange queued; Uebergabe an Flash laeuft.
