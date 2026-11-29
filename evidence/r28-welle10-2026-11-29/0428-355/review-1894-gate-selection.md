# Review: PR #1894 — Gate-Auswahl

## Urteil

**BLOCKIERT: kein Merge-Urteil.** Geprüfter PR-Head `1662f4a3e70d236dba1994f054bae90d2c571844` (`develop` als Basis), PR #1894 offen. Die Exakt-Head-Prüfungen sind abgeschlossen; die erforderlichen Sammelchecks sind grün. Das Urteil ist wegen Befund 1 negativ.

## Evidence

- `gh pr view 1894 --repo mcpdev80/baseharbor`: Head stimmt exakt mit `1662f4a3e7…` überein, Basis `develop`.
- Hosted CI Run [46282620242](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242), Head `1662f4a3e70d236dba1994f054bae90d2c571844`, Abschluss `success`.
- `PR Selected Checks`: `SUCCESS` (Job 141408619407); `PR · Trusted Plan`: `SUCCESS` (141408008434); `PR · Native gate plan`: `SUCCESS` (141408008050); `PR · Candidate-added checks (advisory)`: `SUCCESS` (141408066082); `PR · Focused Python`: `SUCCESS` (141408066282); `PR · Validation · pr-planner-tests`: `SUCCESS` (141408066166); außerdem `Workflow policy`, `Source format`, `ci-policy`, `ci-executor-tests`, `ci-actionlint` und `receipt-execution-tests` `SUCCESS`.
- Die Auswahl übersprang unter anderem `PR · Native · ${{ matrix.id }}` (141408044430) und native Laufzeitjobs. Die Sammelprüfung war dennoch grün, weil kein Native-Gate ausgewählt wurde. Das ist mit dem unten beschriebenen Under-selection-Pfad vereinbar und belegt keine korrekte Abdeckung beliebiger neuer Quellen.
- PR-Diff enthält ausschließlich `.github/workflows/ci.yml`, `scripts/pr-gate-plan.py` und `scripts/test_pr_ci_fallback.py`; `docs/DEVELOPMENT_GUIDELINES.md` aus dem Missionsumfang ist in diesem Kandidaten nicht geändert.

## Befund 1 — neue Quelle kann ihre Native-Abdeckung selbst unterdeklarieren

`candidate_source_additions` nimmt für einen neuen, geänderten Quellpfad die `surfaces` direkt aus dem PR-gesteuerten Kandidatenkatalog und fügt diese an die trusted coverage an (`scripts/pr-gate-plan.py:1897-1918`). Validierung prüft, dass die Oberflächen syntaktisch gültig und Gates katalogisiert sind; `resolve_covered_gates` wählt anschließend nur Gates, die zu den selbst angegebenen Oberflächen passen (`scripts/validate-pr-gate-coverage.py:213-239`, `scripts/validate-pr-gate-coverage.py:53-59`). Es gibt keine vertrauenswürdige Mindestzuordnung für einen neuen Pfad und keine Regel, die fehlende Native-Abdeckung fail-closed behandelt. Ein PR kann damit für eine Datei mit Native- und Docker/Podman-Auswirkungen nur die harmlose Oberfläche deklarieren; `candidate_source_additions` akzeptiert mindestens ein fokussiertes Gate, und `PR Selected Checks` verlangt nur die tatsächlich ausgewählten Native-Checks. Die additive Merge-Logik schützt vorhandene trusted Einträge, aber nicht die Vollständigkeit der neuen Einträge.

Die neuen Tests belegen additive Zusammenführung und den konservativen Go-Floor, testen aber nicht, dass ein Kandidat eine für den betroffenen Quellpfad erforderliche Native-Oberfläche nicht auslassen kann. Somit sind Frage (1) und die manipulationssichere Vollständigkeit aus Frage (2) nicht erfüllt. Die Hosted-CI-Aufnahme aus Frage (3) ist für die neuen Python-Fälle belegt (`PR · Focused Python` und `pr-planner-tests` liefen erfolgreich), behebt aber den Auswahlfehler nicht.

## REZEPT

Befund-1 | scripts/pr-gate-plan.py:1897-1918 | Neue Quellzeilen dürfen Native-Gate-Abdeckung nicht allein aus PR-kontrollierten surfaces ableiten; validiere gegen eine vertrauenswürdige Mindestzuordnung oder erzwinge fail-closed die vollständige Auswahl aller für die Quelle erforderlichen Native-Gates | test_pr_ci_fallback.py: Kandidat lässt erforderliche Native-Oberfläche aus und Plan muss unresolved/fehlschlagend bleiben, während vollständige Coverage Native-Gate auswählt | Stop: kein Merge, solange ein gültiger Kandidatenkatalog Native-Gates durch Weglassen erforderlicher surfaces abwählen kann
