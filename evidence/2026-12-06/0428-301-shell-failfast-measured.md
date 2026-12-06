# 0428-301 · Hunt33 Shell-Failfast — gemessene Diagnose (develop)

- Karte: 0428-301 (hunt33-shell-failfast), Release v0.4.28
- Messdatum: 2026-12-06
- Messbasis: `mcpdev80/baseharbor` Branch `develop`, SHA `3d690fdd973ebfed43b21aad9385abfece371378`
  (`Merge pull request #1962 … candidate-gate-result-classifier-fixtures`)
- Methodik: rein lesend. Kein lokaler Test, keine Hosted-CI, kein Workflow-Dispatch, kein PR, kein Code-Edit.

## Ergebnis in Kurzform

Auf dem aktuellen `develop` (SHA `3d690fdd`) ist das Fehlen einer erforderlichen
Shell-Binary (**zsh** oder **fish**) für die getestete Wrapper-Pfade **bewiesenerweise
FAIL**, nicht SKIP und auch nicht „unproven". Der Grund liegt nicht in einem
laufwerksseitigen Skip, sondern in einem fail-closed Test-Sharding plus einem
`exec.LookPath`/`t.Fatalf`-Fail-Fast-Branch.

## Exakte Evidenz (File:Line)

### 1. Go-Test: Fail-Fast-Branch beim fehlenden Binary

Datei: `cmd/baha/context_terminal_test.go`

- Test-Funktion: `TestEndToEndInstalledZshAndFishWrappers` (Block „real shell
  end-to-end (blocker 1)").
- Binary-Lookup und Skip-/Fail-Branch:

  ```go
  460:  shellPath, err := exec.LookPath(shell)
  461:  if err != nil {
  ...
  467:      t.Fatalf("%s is required to run this wrapper path; install %s in the owning CI cell: %v", shell, shell, err)
  ```

- Kommentarzeilen 459–468 dokumentieren die Fail-Fast-Intention ausdrücklich:
  ein `t.Fatalf` (kein `t.Skip`) schlägt laut vor, damit der CI-Shard nicht
  bestehen kann, während weder die `zsh`- noch die `fish`-Pfade laufen.
- Kommentarzeile 464–466 (im Original):
  > „the wrapper for this shell must actually execute on the runner. A silent
  > skip here (the pre-existing behaviour) lets the CI shard pass while NEITHER
  > the zsh NOR the fish path runs … The owning CI cell installs zsh and fish so
  > both paths run."

### 2. Fail-closed Sharding, das den FAIL erzwingt

Datei: `scripts/pr-go-unit-shard.py` (dieses Skript wird für die Shards
`cli-0`/`cli-1`/`cli-2`/`cli-3` aufgerufen)

- `cli(shard)` ruft `go test ./cmd/baha -run <regex> -json` und wertet
  `Action == "pass"`/`"skip"`/`"run"` aus.
- Fail-closed-Assertion (Zeilen im `cli()`-Block):
  ```python
  missing = set(selected) - executed
  incomplete = executed - passed - skipped
  ...
  if missing or incomplete or required - passed or not passed:
      raise RuntimeError("CLI shard incomplete: ...")
  ```
  Das bedeutet: Jeder ausgewählte Test **muss** `pass` haben. Ein `t.Fatalf`
  liefert `Action == "fail"`, ist also nicht `passed`; der Shard hebt mit
  `RuntimeError` und nicht-`0`-Exit auf.
- Sharding: `selected_tests` hashet den Testnamen modulo 4 (`CLI_SHARDS = 4`).
  `TestEndToEndInstalledZshAndFishWrappers` landet auf **`cli-3`**
  (`int.from_bytes(sha256(name)[:8]) % 4 == 3` → index 3, verifiziert).

### 3. CI-Zellen-Deklarationen und Aufrufer/Auslöser

Datei: `.github/workflows/ci.yml`, Workflow `CI · Source & Quality`

- Auslöser (`on:`): `workflow_dispatch`, `push` auf
  `runtime-validation/*`-Lanes, `pull_request` auf `develop`, `main`,
  `release/v*`, `maintenance/v*`, `lane-*`, `cli2-*`, `w0*`.
- **Zelle `validate`** (Job ab Zeile 322), Zelle „Install interactive shells for
  the shell-wrapper path" ab Zeile **365**:
  ```yaml
  365:  - name: Install interactive shells for the shell-wrapper path
  366:    shell: bash
  367:    run: |
  368:      set -euo pipefail
  369:      sudo apt-get update
  370:      sudo apt-get install -y zsh fish
  371:      echo "zsh: $(command -v zsh)"
  372:      echo "fish: $(command -v fish)"
  ```
- **Zelle `pr_affected_go`** (Job ab Zeile ~1549), Zelle ab Zeile **1564**
  (keine Shard-Bindung; allgemeiner Go-Path).
- **Zelle `pr_unit_shards`** (Job ab Zeile **1580**), Shard-Bindung und Zelle ab
  Zeile **1599**:
  ```yaml
  1580:  pr_unit_shards:
  1581:    name: PR · Go unit · ${{ matrix.shard }}
  1582:    needs: pr_plan
  1583:    if: github.event_name == 'pull_request' && (github.base_ref != 'main' && !startsWith(github.base_ref, 'maintenance/v')) && github.event.pull_request.draft == false && needs.pr_plan.outputs.unit_scope != 'none'
  1584:    strategy:
  1585:      fail-fast: false
  ...
  1599:  - name: Install interactive shells for the shell-wrapper path
  1600:    if: matrix.shard == 'cli-3'
  1601:    shell: bash
  1602:    run: |
  1603:      set -euo pipefail
  1604:      sudo apt-get update
  1605:      sudo apt-get install -y zsh fish
  1606:      echo "zsh: $(command -v zsh)"
  1607:      echo "fish: $(command -v fish)"
  ```
- `strategy.fail-fast: false` stellt sicher, dass andere Shards weiterlaufen,
  der `cli-3`-Shard aber trotz fehlender Shell als `failure` gilt.
- Endpunkt (Zeile ~1846) hängt von `pr_unit_shards` (u. a.) ab;
  Zeile ~1937 koppelt `UNIT_RESULT` an den Shard-Ergebnis-Knoten.

## Kette von Auslöser zu Fail

```
pull_request/push on develop (ci.yml on:)
  └─> pr_plan Plan-Output (unit_matrix enthält cli-3, unit_scope != none)
       └─> pr_unit_shards (if: PR, base_ref != main/..., draft == false, unit_scope != none)
            ├─> cli-3 Zelle: `if: matrix.shard == 'cli-3'` → `apt-get install zsh fish` (ci.yml:1599-1607)
            └─> bash scripts/pr-unit-database.sh cli-3
                 └─> python3 scripts/pr-go-unit-shard.py --mode cli-3
                      ├─> selected_tests → cli-3 enthält TestEndToEndInstalledZshAndFishWrappers (Modulo-4-Hash)
                      ├─> go test ./cmd/baha -run <regex> -json
                      └─> TestEndToEndInstalledZshAndFishWrappers
                           └─> exec.LookPath("zsh"/"fish") == err  →  t.Fatalf (context_terminal_test.go:460,467)
                                └─> Action=="fail" → pr-go-unit-shard.py: missing/incomplete → RuntimeError (EXIT != 0)
                                     └─> job pr_unit_shards [cli-3] = FAILURE
```

## Beantwortung der Akzeptanzkriterien

- **Exakter develop-SHA:** `3d690fdd973ebfed43b21aad9385abfece371378`.
- **Job-/Zellnamen:** Jobs `pr_unit_shards` (Shard `cli-3`, `fail-fast: false`)
  und `validate`; Zelle „Install interactive shells for the shell-wrapper path".
- **Auslöser:** `pull_request` auf `develop`/`main`/`release/v*`/`maintenance/v*`/
  `lane-*`/`cli2-*`/`w0*` sowie `workflow_dispatch`/`push` auf `runtime-validation/*`.
- **File:Line:**
  - Fail-Fast-Branch: `cmd/baha/context_terminal_test.go:460-467` (LookPath → `t.Fatalf`).
  - Fail-closed-Sharding: `scripts/pr-go-unit-shard.py` (`cli()`-Block, `missing`/`incomplete`-Assertion).
  - Shard-Zuordnung `cli-3`: `scripts/pr-go-unit-shard.py` (`selected_tests`, Modulo 4).
  - CI-`if`-Gate: `.github/workflows/ci.yml:1583` (`pr_unit_shards`), Zelle
    Shell-Install `:1599-1607` (`if: matrix.shard == 'cli-3'`).
  - `validate`-Zelle: `.github/workflows/ci.yml:365-372`.

- **Fehlt zsh/fish → FAIL, SKIP oder unproven?** Für beide getesteten Wrapper-
  Pfade (**zsh** und **fish**) gilt auf `develop`: **FAIL**. Der Fail beruht auf
  zwei voneinander unabhängigen, beidesamt fail-closeden Mechanismen:
  1. Go-Level: `exec.LookPath` schlägt fehl und der Code ruft `t.Fatalf` (kein
     `t.Skip`) — `context_terminal_test.go:467`.
  2. Sharding-Level: `pr-go-unit-shard.py` verlangt `pass` für jeden ausgewählten
     Test; ein `t.Fatalf`-Ergebnis (`Action=="fail"`) wird als
     `missing`/`incomplete` erkannt und löst `RuntimeError` aus.
  Damit ist das Fehlen der Binary **bewiesen fail**, nicht „unproven". (Der
  frühere Stand `evidence/2026-12-01/0428-301-shell-failfast.md` beschrieb
  „unproven", weil der Fail-Fast-Commit auf einer unmergeden Branch stand; auf
  dem aktuellen `develop` ist der Pfad live vorhanden und messtecnlich belegt.)

## Engste Empfehlung (nur Owner-Scope, kein Implementation-Auftrag)

1. **Fail-Fast-Intention verankern, nicht ändern:** Der aktuelle
   `context_terminal_test.go:460-467` ist korrekt fail-closed (kein `t.Skip`).
   Eine Korrektur ist nicht nötig; allenfalls dokumentieren, dass `t.Skip` für
   die Shell-Binary ausdrücklich unerwünscht ist (Blocker-Kommentar sagt dies
   bereits).
2. **CI-Shell-Bereitstellung als separate, Owner-seitige `.github/**`-Änderung:**
   Die Shells werden pro Zelle per `apt-get install -y zsh fish` bereitgestellt
   (ci.yml:1605 / ci.yml:370). Sollte die Binär je fehlen (z. B. nach Image-
   Change), bleibt der CI-Error durch den Go-Fail-Fast-Pfad sichtbar. Ein
   etwaiges Robustifizierungsbedarf (z. B. `command -v zsh fish || exit` vor dem
   Test) ist **rein Owner-side in `.github/**`** zu führen; dies liegt außerhalb
   meines Mandats und wird hier nicht implementiert.

## Grenzen (eingehalten)

- Nur lesend. Kein lokaler/Hosted-Test, kein Workflow-Dispatch, kein PR, kein
  Code-, Test- oder `.github/**`-Edit. Die CI-Shell-Bereitstellung bleibt eine
  separat zu berechtigende Owner-Maßnahme.
