# 0428-361 — Ergebnis zur Test-Ausführungsevidence

## Kandidat und Hosted Run

- PR #1906 exakter Head: `c34ecc1ddc38569b513d3a95952b225930c3bb87`.
- Run [46321310200](https://github.com/mcpdev80/baseharbor/actions/runs/46321310200), Job [141529884347](https://github.com/mcpdev80/baseharbor/actions/runs/46321310200/job/141529884347), `PR · Go unit · cli-2`, abgeschlossen success. Run-Checkout merge SHA `7421c999aca883bfce610587fada228c9547cb54`; base SHA `5d7386ffed4531afe264a4195271cd19f9c5cb73`.
- Der Job-Log enthält nur Summary `483 passed / 24 intentionally skipped / 507 discovered`, ohne individuelle `TestGuidedExecExit2Passthrough`-Zeile. Vorhandene Artifacts enthalten laut Worker-Prüfung keinen benannten Test-Report.

## Befund: direkte Evidence fehlt

Kein vorhandener Artifact oder Log nennt den Test zusammen mit seinem konkreten executed/pass/skip-Ergebnis. Es gibt eine starke, aber indirekte Inferenz: Die Testfunktion liegt im exakten Checkout; der fail-closed Shard ordnet sie deterministisch `cli-2` zu, verlangt für jeden selektierten Test ein Run-Event und der erfolgreiche Summary zählt ausschließlich `run`+`pass` Events. Das belegt keine direkte Named-Test-Ausgabe und wird hier nicht als solche bezeichnet.

Die Lane-Aussage „direkte prüfbare Evidence vorhanden“ ist daher korrigiert: Das Ergebnis ist **keine direkte Test-Record-Evidence; nur Inferenz**. Die eng begrenzte Parent-Nacharbeit zur Ausgabe deterministischer per-Test-Statuswerte bleibt erforderlich. Sie ist bereits für `scripts/pr-go-unit-shard.py` und `scripts/test_pr_go_unit_shard.py` autorisiert; kein `.github/**`, keine Änderung an Selektion/Routing, kein lokaler Testlauf und kein unveränderter CI-Rerun.

## Disposition

Die Read-only Diagnosekarte wird angenommen und geschlossen. Das Parent-Task 0428-322 bleibt review/offen bis zur gesondert geclaimten Evidence-Ausgabe-Nacharbeit, neuem Hosted Lauf am geänderten exakten Head und unabhängiger Prüfung.
