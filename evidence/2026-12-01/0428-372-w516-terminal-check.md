# Evidence w516-0428-372-1922check — 0428-372 Nacharbeit: Exakte-Head-Qualifikation PR #1922 (read-only review-Karte)

- **Lane:** w516-0428-372-1922check · **Karte:** t-20261201-pr1922-develop-requalification (0428-372, Status review)
- **Charakter:** Review-/Qualifikationsnachweis, read-only. Kein Checkout, kein Trigger/Rerun/Comment, keine Produkt-/CI-Änderung, keine Plan-Änderung.
- **Zeit UTC:** gemessen 2026-12-01T12:04–12:10Z

## 1. PR-/Remote-Status (ls-remote-Deckung bestätigt)

| Feld | Wert |
|---|---|
| PR #1922 | OPEN, base `develop`, head `55afd4ed42adf6791d5d1284bc428bf727d5bbae` |
| `refs/heads/lane-0428-322-exitdoc-w482` | `55afd4ed42adf6791d5d1284bc428bf727d5bbae` (= PR-Head, Deckung exakt) |
| `refs/heads/develop` | `64a16557d2a1493a15acbb8dffb464866c2471ee` (unverändert gegen Vorakte w500) |
| mergeable / mergeStateStatus | `MERGEABLE` / **`BLOCKED`** (GraphQL-Enum: BLOCKED = blockiert durch fehlende/rot bewertete Required Status Check bei Ruleset/Branch-Protection; nicht DIRTY/BEHIND) |
| Ancestry | `64a16557d2` ist direkter Merge-Parent #2 von `55afd4ed42` (`git merge-base --is-ancestor` OK; compare develop…PR = ahead 2, behind 0) |

Der Kandidaten-Head ist unverändert identisch zum w500-Endstand der Vorakte (`coordinator/evidence/handoff-2026-12-01/w500-372-1922requal.md`, END-C); develop ist seitdem nicht weitergerückt. Damit gelten alle Vorakten-Befunde fort, wurden aber hier erneut am Live-Remote gemessen.

## 2. Terminale Runs am exakten Head `55afd4ed42` (Workflow `CI · Source & Quality`, id 352609139)

| Run ID | # | Event | Terminal | Bewertung |
|---|---|---|---|---|
| **46609893380** | 8269 | `pull_request` | COMPLETED / **FAILURE** | Required-Check-Träger (Kontext `PR Selected Checks`) |
| **46626470004** | 8292 | `workflow_dispatch` | COMPLETED / **SUCCESS** | Perses-company-dev-Qualifikation |
| 46626465392 / 46626419226 / 46621278670 / 46621274291 / 46621249128 / 46621224464 / 46621202510 / 46618303137 / 46618241108 | 8291/8290/8283–8276 | workflow_dispatch | CANCELLED | Concurrency-/Infra-Probes, keine Pflichtsignaturen |
| 46612056421 | 8273 | workflow_dispatch | FAILURE | validate: HTTP-618-ORAS-Infra-Fehler (5× `TestRepository*…InCI`), in 8292 behoben erledigt (Rerun SUCCESS) |
| 46611887650 / 46610804024 / 46610786790 | 8272/8271/8270 | workflow_dispatch | CANCELLED | Infra-Probes |

### Run 46609893380 (pull_request) — Fehlersignaturen im Detail
- `PR · Affected Go packages` (job 142512336956) FAILED — Step `Test affected packages`: einziger Testfehlschlag `TestEndToEndInstalledZshAndFishWrappers` — `exec: "zsh": executable file not found in $PATH` (context_terminal_test.go:467).
- `PR · Selected Runtime (atomic/docker/data-capabilities, docker, data-capabilities) / Executed docker · data-capabilities` (job 142513077803) FAILED — Step `Install verified ORAS for Core bootstrap`: `curl: (22) The requested URL returned error: 618` (Runner-Exit 22). **Neuer Befund gegenüber Vorakte w500 END-C: diese Signatur war dort nicht separat aufgeführt.**
- `PR Selected Checks` (job 142517955928) FAILED — aggregierende Gate-Step `Require additive candidate checks and affected Go tests` mit Env `GO_REQUIRED: true / GO_RESULT: failure` → propagiert ausschließlich den Affected-Go/zsh-Fehlschlag.
- Übrige 16 Jobs SUCCESS (u. a. Workflow policy, Trusted Plan, Source format, Demo Pin, Native gate plan, Exact Candidate, Runner Interface, Focused Python, alle Validation·-Matrix-Jobs); 19 SKIPPED (relevante Non-Affected-Matrixen).

### Run 46626470004 (workflow_dispatch) — SUCCESS
- `validate` (job 142569448362) SUCCESS; enthaltener Step `Install interactive shells for the shell-wrapper path` SUCCESS (dispatch-Pfad installiert zsh; `Run unit and package tests` SUCCESS ⇒ Perses-Tests `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases` und `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed` bestanden, company-dev-Fix aus PR #1925 wirksam).
- Kehrseite: dieses Dispatch-Ereignis trägt den Kontext `PR Selected Checks` NICHT (`PR Selected Checks` = skipped, jobs 142569681715 / 142569436483 / 142541388652 über die Runs am Head).

## 3. Required-Status-Prüfung (`gh pr checks 1922` Rollup am Head)

Genau **drei** terminale Fehlsignaturen am Required-Kontext-Träger pull_request-Run:
1. `PR Selected Checks` — fail (Required-Kontext, Integration 15368 gemäß GITHUB_AUTHORITY; Blockierungsgrund für `mergeStateStatus=BLOCKED`)
2. `PR · Affected Go packages` — fail (zsh; Wurzel von 1)
3. `PR · Selected Runtime (…) / Executed docker · data-capabilities` — fail (ORAS HTTP 618 transient)

Kein Required-Kontext fehlt/steht aus (pending = 0); alles übrige ist green oder regulär skipped. Der SUCCESS-Dispatch-Run 46626470004 ersetzt den pull_request-Kontext `PR Selected Checks` nicht.

## 4. develop-Ancestry

`64a16557d2a1493a15acbb8dffb464866c2471ee` ∈ parents(`55afd4ed42…`) → ANCESTOR_OK. Kandidat ist fully up-to-date mit develop; kein Rebase/Merge-Nacharbeit nötig.

## 5. VERDICHT

**NICHT QUALIFIZIERT — eine echte Review-Lücke, keine fehlenden Runs.** Alle Pflicht-Signaturen sind terminal/belegt; der Required-Kontext ist rot, nicht fehlend.

Lückenliste mit Begründung je Signatur:
- `PR Selected Checks` / `PR · Affected Go packages` → **PRE-EXISTING 0428-327**: Runner-Zelle ohne `zsh` im pull_request-Pfad. Kein Kandidatendefekt (Kandidatendateien unverändert gegenüber w500-Befund; identisches Muster w482/w484). Wird ausschließlich durch die 0428-327-Runner-Zellenbehebung grün.
- `PR · Selected Runtime … / Executed docker · data-capabilities` → **TRANSIENT (0428-327-Klasse / Infra)**: ORAS-Registry-Download HTTP 618 im Step `Install verified ORAS for Core bootstrap`; dieselbe Bootstrap-Infra war in Dispatch-Run 46612056421 identisch betroffen und in 46626470004 behoben (dort SUCCESS). Kein Kandidatendefekt; erneuter pull_request-Durchlauf (oder 0428-327-Fix) nötig für grüne Signatur.
- Perses/company-dev-Strang → **ERLEDIGT / belegt grün** (workflow_dispatch 46626470004 SUCCESS, beide Perses-Tests im validate-Job).

**EINE nächste Mindestaktion (Empfehlung an Luna/Owner, kein Auftragstext):**
Den existierenden pull_request-Kontext `PR Selected Checks` am unveränderten Head `55afd4ed42` einmal neu ausführen lassen (Check-Rerun), **nachdem** 0428-327 `zsh` in die pull_request-Runner-Zelle bringt — damit fallen beide Fehlsignaturen (zsh permanent + ORAS transient) in einem sauberen Durchlauf weg; ein grüner Required-Kontext ist ohne dieses Runner-Fix nicht erreichbar.

## VERDIKT (Stand END — STOP 2026-12-01: w516-Mission kein freigegebener Ready-Auftrag, Luna-Disponierung 1819; Arbeit eingestellt, nichts nachgeliefert)

**NICHT QUALIFIZIERT.** Required-Kontext `PR Selected Checks` (Integration 15368) ist am exakten Head `55afd4ed42` terminal ROT, nicht fehlend: zsh pre-existing (0428-327, `PR · Affected Go packages`) + ORAS HTTP 618 transient (`PR · Selected Runtime … / Executed docker · data-capabilities`, Job 142513077803). workflow_dispatch `46626470004` = SUCCESS (Perses company-dev belegt grün). develop-Ancestry OK (`64a16557d2` ∈ parents). Der Stand dieser Akte ist final; keine weiteren Reads/gh-Aufrufe.

## Scope-Compliance

- Read-only: ausschließlich `gh` list/get (API, pr checks, run/job-logs), `git ls-remote`, lokale Ancestry-Prüfung.
- Kein Checkout, kein Worktree, keine Edits, kein Test-/CI-Trigger, keine PR-Aktion (kein Comment/Review/Merge/Accept), keine Plan-Änderung, keine Subagenten.
- Evidence-Ablage: `coordinator/.tmp/w516-oras-job.log` (Job-Logauszug). Übergabe an Flash per `v2-handoff.py post --to flash --key w516-372-check`; CI-Übergaben: pull_request-Run 46609893380 + dispatch-Run 46626470004 (beide terminal, zur Nachbeobachtung).
