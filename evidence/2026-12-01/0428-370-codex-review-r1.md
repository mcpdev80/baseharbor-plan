# PR #1925 — unabhängiges Review

**Urteil: APPROVE**

**Kandidat:** `mcpdev80/baseharbor` PR #1925, Head `a775ac601a6b98658299af1c7358a5722fc2ef10`, Branch `lane-0428-370-persesiso-w489`, Base `develop` (`96f18baafd6cf25705a6c6c13324ca5de06324a9`).

**Begründung (wörtlich):** „Der Diff ist exakt `cmd/baha/app_perses_cli_test.go` mit sechs Ergänzungen und null Löschungen. In `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases` werden `BASEHARBOR_TARGET` und `BASEHARBOR_STATE_DIR` an den Zeilen 505–506 geleert und `configureTestTarget(t)` an Zeile 507 vor der Target-Auflösung (Zeile 509) aufgerufen. `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed` macht dasselbe an den Zeilen 548–550 vor `resolveApplication` an Zeile 567. `configureTestTarget` setzt isolierte XDG-Verzeichnisse und schreibt seine `docker-dev`-Konfiguration in den temporären Testbereich; die beiden Pfade lesen daher nicht die ambient `$HOME/.config/baseharbor/config.yaml`.

Die Test-IDs bleiben unverändert und die Hosted-CLI-Shards entdecken Tests über `go test ./cmd/baha -list .`, bauen daraus die ausgewählten Namen und fordern für jeden ausgewählten Namen ein `run`- sowie `pass`- oder `skip`-Ereignis. Die beiden Namen fallen deterministisch in `cli-0` beziehungsweise `cli-3`; Run 46561544081 meldet beide Shards erfolgreich (cli-0: 496 passed / 13 intentionally skipped / 509 discovered; cli-3: 459 passed / 17 intentionally skipped / 476 discovered; CLI inventory total jeweils 1962). Run 46562987687 führt zusätzlich `go test ./...` aus und endet erfolgreich. Die PR-Affected-Go-Packages- und PR-Selected-Checks-Jobs sind erfolgreich. Damit ist die Test-Discoverability und Hosted-Ausführung für den exakten Head belegt.

Der Diff enthält keine Produktions-, CI-, Workflow- oder Runner-Änderung. Er verändert keine Consent-, Auth- oder Preflight-Pfade; es gibt keinen Befund außerhalb der beauftragten Testdatei.“

**Zeugen:** PR Run [46561544081](https://github.com/mcpdev80/baseharbor/actions/runs/46561544081) und Workflow-Dispatch [46562987687](https://github.com/mcpdev80/baseharbor/actions/runs/46562987687), beide `completed/success` auf exakt dem genannten Head. PR Affected Go packages Job `142350088061` und PR Selected Checks Job `142354023046` erfolgreich. Die im Auftrag genannten Testfunktionen stehen im Kandidatenblob bei `cmd/baha/app_perses_cli_test.go:504` und `:547`.

**Session-/Zeit-/Modellzeuge:** unabhängige Codex-Review-Session; eine externe Session-ID wird dieser Laufzeit nicht bereitgestellt. Prüfzeit `2026-12-01 03:17 UTC`. Modellzeuge: Codex, GPT-6-Familie (genaue Deployment-Unterversion nicht offengelegt).
