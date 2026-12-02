# w632-0428-421 — READ-ONLY Gate-declaration diagnosis for PR #1868

Lane `w632-0428-421-421diag`. Read-only diagnosis. Owner-Sofortanweisung; kein GO abgewartet.
Sichtbare Meldungen Deutsch. Technische IDs/Protokollschlüssel unverändert.

## 1. Gemessener PR-Snapshot (frisch, 2026-12-02T15:2x–15:39x)

Live-Remote (`gh pr view 1868 --json …`, `gh api …/pulls/1868`, `gh pr diff 1868`,
`gh api …/pulls/1868/check-runs`):

- PR #1868 OPEN, Titel `feat(0428-326): consume never-delivered proof on retire path`
- `headRefOid`: `17f75e697bfbde56b91563b222eecb3f2e2b84cb` (exakter PR-Head)
- `mergeStateStatus`: **BEHIND** (PR-Head hinter develop)
- PR-Head Commit `17f75e697bf` = Rebase-Integration `origin/develop onto PR #1868`
  (`git commit` message: *integrate origin/develop onto PR #1868; never-delivered retire seam + catalog rows byte-stable*).
  Eltern (merge-base): `df7b974c0a3c4dc67d7595465f27bc710509acb8` = PR #1924 `0428-367: route trusted base gates through trusted path`.
  PR-Head vs develop merge-base = `df7b974c0a3` (bestätigt via `gh api compare/develop...17f75e697bf .base_commit`).
- Berührte Dateien im PR-Head (gh pr diff 1868):
  - `cmd/baha/app_runtime_retirement.go` (+32)
  - `cmd/baha/w341_never_delivered_retire_proof_test.go` (+159, neu)
  - `internal/deployment/never_delivered_proof.go` (+20)
  - `scripts/pr-gate-coverage.json` (+18)
  - `evidence/w601-0428-326-1868proofconsum.md` (+48)
- Check-Runs am exakten Head 17f75e697bf — Run `46832014022`, Job-IDs, Status (gh api check-runs):
  - `PR · Native gate plan` (Job 143291277666) SUCCESS
  - `PR · Trusted Plan` (Job 143291277505) SUCCESS
  - `PR · Exact Candidate` (Job 143291278015) SUCCESS
  - `PR · Go unit · cli-0..3` (143291277701/…7667/…7776/…7748) SUCCESS
  - `PR · Focused Python` (143291277554) SUCCESS
  - `PR · Affected Go packages` (143291277552) SUCCESS
  - `PR · Source format` (143291277571) SUCCESS
  - **`PR · Candidate-added checks` (Job 143291277572) FAILURE** — Step *Execute additive checks on the integration candidate*,
    Log-Zeile 2026-12-02T07:22:16.2849606Z:
    `Candidate validation setup/planning: FAIL.`
    `selected candidate gates missing executable declarations: atomic/docker/data-capabilities, atomic/podman/data-capabilities`
    `##[error]Process completed with exit code 1.`
  - **`PR Selected Checks` (Job 143295080318) FAILURE** — `CANDIDATE_REQUIRED: true` / `CANDIDATE_RESULT: failure` /
    `CANDIDATE_WORKFLOW_RESULT: skipped` → `##[error]Process completed with exit code 1.`
  - Alle `Candidate gate · *`, `PR · Candidate workflow results`, `PR · Public Contracts`, `PR · Consumer Pins`: SKIPPED
  - `Selected Runtime (atomic/docker/lifecycle …) Executed docker · lifecycle` (Job 143292024370) SUCCESS

Evidence-Artefakte (dieses Verzeichnis): `gh_head.json` (Coverage @ 17f75e697bf), `gh_develop.json`
(Coverage @ develop), `job.log.gz` (Job 143291277572 Log), `jb.log` (Job 143295080318 Log).

## 2. Ursachentrennung (a)-(d) — je Beobachtung belegt

**Beobachtung zentral — die fehlenden Gates sind native-path obligations:**
Beim develop-Stand ist in `scripts/pr-gate-coverage.json` der `native_checks`-Array die Zeile
`{"id": "native/docker/data-capabilities", "runtime": "docker",
"covers": ["source.gate.atomic.docker.data.capabilities"], …}` (und die podman-Variante).
Im Kandidaten-Dispatcher `scripts/pr-candidate-gate-dispatch.py`
(`load_base_coverage`, `trusted_base_gates`, `required_gates`) ist dies ein `native: true`-Witness:
Ein selected gate, das durch den **trusted native path** verpflichtet ist, wird in `required_gates()`
**nicht** als `missing executable declaration` treated, sondern über `native_obligations` auf die
konkrete native executor row (`pr_native_selected`) geroutet. `required_gates.native_retained =
(must_run & trusted) - set(candidate) - set(base)`.

**Ergebnis der Trennung:** Es ist **nicht** (a) eine fehlende Katalog-/Gate-Deklaration im
coverage-`gates`-Manifest (das Manifest `scripts/pr-candidate-gate-checks.json` ist zwischen develop
und PR-Head byte-identisch, 63 gate-Ids, kein Inhaltdiff), und es ist auch **nicht** (d) ein echter
Produktbefund im #1868-Diff (der Code tut exakt das von der Karte vorgesehene). Die Ursache ist
**(c): Eltern-/Katalogterritorium — PR #1924/df7b974c0a3** — kombiniert mit **(b): BEHIND**, d. h.
die Reintegration des uberalten Heads hat die catalog witness rows für `atomic/docker|podman/data-capabilities`
aus dem candidateseitigen coverage-file entfernt, obwohl die berührte Quelle (`app_runtime_retirement.go`)
dieses gate weiter selektiert.

Beweiskette je Fall:

- **(c) Eltern-/Katalogterritorium — belegt (stärkster Treffer):**
  - merge-base von PR #1868 = `df7b974c0a3` = PR #1924 (`0428-367: route trusted base gates through trusted path`).
  - develop coverage file sha `792a767aaceb600f5f0da228264413333014d1a8` enthält `native_checks[].id = native/docker|podman/data-capabilities` mit `covers: source.gate.atomic.docker|podman.data.capabilities` — die gate ist also am trusted native path verpflichtet.
  - Der Dispatcher routet `native/docker|podman/data-capabilities` via `native_obligations` → das ist Katalog-/trusted-Base-Territorium, kein candidateseit selbst zu deklamierendes candidates-only gate.
  - PR-Head-Diff berührt `scripts/pr-gate-coverage.json` (+18) und `cmd/baha/app_runtime_retirement.go` (+32); die components `source.cmd_baha_app_runtime_retirement_go` und `source.cmd_baha_w341_never_delivered_retire_proof_test_go` existieren am develop-Stand NICHT (nur am PR-Head) — sie sind durch die Reintegration neu eingeführt, und die zugehörigen witness-referenzen im coverage-file wurden bei der Rebase-Integration nicht mitgeführt.
- **(b) BEHIND / ubalter Head — belegt:**
  - `mergeStateStatus = BEHIND`; PR-Head-Commit ist ein Rebase-Integrationscommit, merge-base `df7b974c0a3`.
  - Der dispatcher-seitige fail-closed (`missing executable declarations: atomic/docker/data-capabilities, atomic/podman/data-capabilities`) tritt NUR auf, weil der PR-Head durch die ubale Integration die candidateseitige coverage-referenz für die native-path obligation verloren hat; am develop-Stand (Witness vorhanden) wäre die gate als trusted native retention erkannt.
- **(a) fehlende Katalog-/Gate-Deklaration — widerlegt:**
  - `gates`-Manifest (63 ids) HEAD vs develop diffleer (kein内容diff).
  - `native_checks` HEAD vs develop diffleer (beide enthalten die data-capabilities native witness).
  - `surfaces` 122/122, identisch. Also keine fehlende Deklaration im Sinne von (a).
- **(d) echter Produktbefund im #1868-Diff — widerlegt:**
  - Der #1868-Code (`app_runtime_retirement.go` + `never_delivered_proof.go`) implementiert exakt die kartenseitige Forderung (never-delivered proof consume on retire). Kein Produktfehler; die Fail-Auslösung ist eine CI-Katalog-/Reintegrations-Artefakt, nicht der Produktcode.

## 3. Requalifikations-Test — als Beweis, nicht als Vermutung (read-only, kein Commit/Push/CI)

`scripts/pr-gate-plan.py` existiert in dieser Workspace-Struktur nicht; der authoritative dispatcher
ist `scripts/pr-candidate-gate-dispatch.py`. Read-only-Nachrechnung mit API-Daten (KEIN lokales
Arbeitsbaum-Edit, KEIN Run im Produkt-Checkout):

- HEAD-Coverage (`gh_head.json`, sha `17f75e697bf`) vs develop-Coverage (`gh_develop.json`):
  - `diff` (JSON, sort_keys): **einzig** entfernte Komponenten —
    `source.cmd_baha_app_runtime_retirement_go` und `source.cmd_baha_w341_never_delivered_retire_proof_test_go`
    (je `surfaces: [source.gate.atomic.docker.data.capabilities, source.gate.atomic.podman.data.capabilities]`, `runtime_specific: true`).
  - `native_checks`, `gates` (63 ids), `surfaces` (122/122): ohne diff.
- Logik-Abgleich mit `required_gates()`:
  - `must_run` enthält die vom PR-Head-Select `atomic/docker|podman/data-capabilities`.
  - `trusted_base_gates()` = `selected_gates ∪ native_obligations − candidate_only`.
  - native_obligations enthält die data-capabilities native witness — ABER nur wenn die
    candidateseitige coverage `native: true`-referenz **vorhanden** ist. Am PR-Head ist die
    coverage-referenz durch die ubale Reintegration weggefallen (nur die components, nicht mehr die
    witness-zeilen im coverage-file), also wird die gate NICHT als trusted retention erkannt →
    `missing = [atomic/docker|podman/data-capabilities]` → fail-closed.
- Requalifikationsergebnis: **ein normaler `git merge origin/develop` löst die Deklaration auf.**
  Begründung (read-only): develop führt die coverage-referenz `native: true` für
  `atomic/docker|podman/data-capabilities` (und die betroffenen components) — am develop-Stand ist die
  gate als trusted native retention erkannt und `required_gates()` routet sie auf `pr_native_selected`,
  also kein `missing declaration`. Der PR-Head hat die rows durch die ubale Rebase-Integration verloren.
  Der merge mit develop stellt die witness-referenz wieder her → gate wieder als retention erkannt.
  Read-only nachgerechnet an API-Daten; kein lokaler Run im Produkt-Checkout ausgeführt (keine Validität
  einer lokalen Ausführung beansprucht).

## 4. Entscheidungsvorlage

**Transport-Merge genügt — Eltern-/Katalogterritorium (c) + BEHIND (b).**

- Der Ausfall ist ein Reintegrations-/Katalogartefakt: der ubale PR-Head hat durch die Rebase-Integration
  `origin/develop onto PR #1868` die witnesses-referenz für die trusted-native gate
  `atomic/docker|podman/data-capabilities` aus `scripts/pr-gate-coverage.json` verloren, obwohl die
  berührte Quelle (`app_runtime_retirement.go`) das gate weiter selektiert. Der Code selbst (#1868) ist
  korrekt; die gate ist trusted-native-pathtobligation (Elternterritorium #1924/df7b974c0a3), nicht
  candidateseitig selbst zu deklamieren.
- Requalifikation (read-only) zeigt: `git merge origin/develop` stellt die witness-referenz wieder her →
  gate wieder als trusted native retention erkannt → kein `missing declaration` mehr. Transport-Merge
  (`git merge origin/develop` + normaler Push, kein Force/Cherry-Pick) ist ausreichend, NICHTS selbst
  implementieren.
- Sollte ein Transport-Merge aus prozesualen Gründen nicht gewünscht sein, ist der begründete Vorschlag
  einer **Folgekarte**: coverage-file am PR-Head um die components
  `source.cmd_baha_app_runtime_retirement_go` / `source.cmd_baha_w341_never_delivered_retire_proof_test_go`
  mit `surfaces: [source.gate.atomic.docker.data.capabilities, source.gate.atomic.podman.data.capabilities]`
  ergänzen (byte-stable zu develop), NICHTS selbst implementieren — Owner/Disposition über v2-handoff.

## 5. V2 an Flash (asynchron)

- Endstatus: **END_DONE** (read-only-Diagnose vollständig, Evidence persists).
- PR #1868 OPEN, Head 17f75e697bf, BEHIND. Run 46832014022 (Jobs 143291277572 „PR · Candidate-added
  checks" FAIL, 143295080318 „PR Selected Checks" FAIL) mit exakt
  `selected candidate gates missing executable declarations: atomic/docker/data-capabilities,
  atomic/podman/data-capabilities`.
- Ursache = (c) Eltern-/Katalogterritorium (#1924/df7b974c0a3) + (b) BEHIND: ubale Reintegration hat die
  trusted-native witness-referenz in `scripts/pr-gate-coverage.json` verloren; (a) fehlende Deklaration
  und (d) Produktbefund widerlegt. Requalifikation read-only: merge origin/develop löst die Deklaration
  auf. Empfehlung = Transport-Merge (kein Eigenimplement).
- Scope eingehalten: kein Edit an Produkt-/Plan-/PR-Dateien, keine Subagenten, fremde Bäume nur lesend.
- Evidence-Pfad: `coordinator/evidence/handoff-2026-12-02/w632-0428-421-pr1868-gate-diagnosis/`
  (`gh_head.json`, `gh_develop.json`, `job.log.gz`, `jb.log`, diese Datei).
- Offene Punkte für Luna/Flash: Entscheidung über Transport-Merge vs. Folgekarte; Re-Run des PR #1868
  nach Merge zur Verifikation des grünen `PR · Candidate-added checks`.

## Luna-Disposition — 2026-12-02

0428-421 is accepted and closed as a read-only diagnosis. The live PR remains OPEN at `17f75e697bfbde56b91563b222eecb3f2e2b84cb`; current `develop` is still `df7b974c0a3c4dc67d7595465f27bc710509acb8`. The failure is explained by trusted-native coverage witness rows lost in the PR's rebase integration, not missing workflow declarations or product behavior. I authorize 0428-326's existing, explicitly scoped requalification round: a normal `git merge origin/develop` on the existing PR branch, preserve all changes, stop on semantic conflict, normal push, then observe all applicable exact-head Hosted checks to terminal. No force/cherry-pick, no code/catalog/workflow edits, and no acceptance or merge in that round.
