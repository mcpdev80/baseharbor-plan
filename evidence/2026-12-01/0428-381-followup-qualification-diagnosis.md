# 0428-381 — PR followup qualification diagnosis (read-only)

Lane: w519-0428-381-followqual · Session: ses_dce6a1fdbffeEidwwqoHO565oo (worker-flash)
Zeit: 2026-12-01T12:31:03Z … 13:4xZ UTC · Rein lesend: gh api/pr/ls-remote; KEIN Checkout, KEINE Edits, KEINE Runs/Reruns, KEINE PR-Aktionen.
Karte: t-20261201-pr-followup-qualification-diagnosis (Plan origin/main 7a4c6cab). Plan-Ablagepfad: evidence/2026-12-01/0428-381-followup-qualification-diagnosis.md (Publizierung: Luna).

Referenz-Zeugen (dieser Diagnose): develop-Tip 64a16557d2a1493a15acbb8dffb464866c2471ee (= Merge #1925, 03:36Z). Branch-Deckung via `git ls-remote` 12:31:03Z mit gh-`headRefOid` deckungsgleich. "Required-Kontext" = `PR Selected Checks` aus GitHub Actions-Integration app 15368 (Owner-Regel; Kartensprache "events that do not execute the required integration").

---

## PR #1892 — test(0428-331): pair every raw os.Setenv in test files with a restore

- **Head/State:** 3943abdc602279b2dbbd38ae517b0b943ac034e2 (ls-remote = gh deckungsgleich), base develop, OPEN, not draft, 5 Dateien (+1329/−15). Mergeable: MERGEABLE / mergeStateStatus **BEHIND** (4 ahead / 42 behind, compare 3943abdc→develop).
- **Run am exakten Head (einziger):** 46278980349 "CI · PR #1892" pull_request, completed/**failure**, 2026-11-29T15:32:26Z. Job-IDs: PR · Trusted Plan 141396597281 **failure** · PR Selected Checks 141403323121 **failure** · Workflow policy 141396596939 pass · PR · Source format 141396597175 pass · PR · Native gate plan 141396597087 pass · Native docker/podman 6 Jobs pass (coreless-lifecycle 141396648139/141396648123, data-capabilities 141396648106/141396648110, guided 141396648075/141396648151). Go-unit/Validation/Selected-Runtime-Matrix-Jobs: skipping (Planner-Fallback-Zustand, keine eigenständige Auswahl).
- **Fehlerzeilen (Logs gelesen):**
  - Trusted Plan: `ValueError: invalid trusted PR gate coverage catalog: uncataloged source change, no declared runtime gate owner: cmd/baha/shared_core_dedup_runtime_test.go; cmd/baha/test_environment_audit_test.go; internal/telemetry/otlp_test.go` + Suggestion, surfaces `source.gate.atomic.{docker,podman}.data.capabilities` preiszugeben (Log-Zeilen 558–570).
  - PR Selected Checks (Integration 15368): `REJECT: Go test selection missing or invalid` bei UNIT_SCOPE="" / UNIT_RESULT=skipped; die Kette basierte auf dem Head 0d592b0bdf375717a08016097644f0ff396641d3 = Merge von 3943abdc in **alten** develop 6944e8761af6f07b801f55e39bb9a5409226c10b (Base 29.11.).
- **Reviews/Threads:** REST reviews [] · GraphQL reviewThreads [] · comments 0 · reviewDecision "". Keine Codex-Verdikt-Signatur am Head. (App-Suiten claude/mistralai "queued" = nicht-terminal, als Zeuge wertlos — wie bei #1904/#1887.)
- **Verdikt: NICHT QUALIFIZIERT.** Der einzige Head-Run ist an zwei unabhängigen Lücken rot (Coverage-Katalog + veraltete develop-Basis); keine Review-Signatur.
- **Eine Mindestaktion:** Lane 0428-331: `git merge origin/develop` + die drei Test-Quellen mit surfaces in `scripts/pr-gate-coverage.json` im selben PR katalogisieren; ein Hosted-Run am neuen exakten Head (kein Rerun des alten).

## PR #1904 — app: reject cross-permission duplicate workload component (0428-308, H-V37-A)

- **Head/State:** 311308ac7821e03e8f6a5038e44cce6272c257c3 (ls-remote = gh deckungsgleich), base develop, OPEN, MERGEABLE / mergeStateStatus **BEHIND** (3 ahead / 19 behind; develop 64a16557d2 ist KEIN Vorfahr des Heads — Branch-Historie enthält u.a. a8e96547 #1889 und 2c689bdf "merge #1904 with affected Go shell prerequisites").
- **Run am exakten Head (einziger pull_request):** 46434776463, completed/**failure**, 2026-11-30T14:03:36Z. Grün am Head: PR Selected Checks 141928457954 **pass** (Integration 15368, 13s) · Trusted Plan 141928176884 pass · Exact Candidate 141928178672 pass · Workflow policy 141928173429 pass · Affected Go packages 141928243966 pass · Candidate gate same_pr_gate_contract 141928180497 pass · Validation 6 Jobs pass (actionlint 141928178289, executor-tests 141928178544, receipt-execution-tests 141928179320, source-contracts 141928179704, pr-planner-tests 141928179777, ci-policy 141928178764) · Focused Python 141928178425 pass · Exact-Head-Reruns der 4 Runtime-Gates: docker·data-capabilities 141928183242, docker·lifecycle 141928183112, podman·data-capabilities 141928182215, podman·lifecycle 141928181838 — alle pass.
- **Aber:** Der Workflow-Run整体 conclusion=**failure**, weil ein display-only-Restjob ("PR · Main release checks"-Fallback, job 141928461820) skippt. **Ursache laut letzter PR-Kommentar-Signatur (mcpdev80/Owner):** "PR Selected Checks bleibt rot: der verpflichtende finale Trusted-Plan aus develop (a8e96547) meldet für internal/application/manifest_validation.go und runtime_identity_workload_test.go ..." — d.h. die Owner-Zeuge beschreibt einen **früheren** Stand; am JETZIGEN Head ist Trusted Plan pass und Selected Checks pass. Kommentar-Datum nicht mehr am Head-Objekt abrufbar (API: created_at null im jq; REST-Seite zeigt den Kommentar als letzten). **UNKNOWN**, ob die Owner-Zeuge den aktuellen Head je grün gesehen bestätigt.
- **Review-Signaturen:** reviews [] · keine Threads · reviewDecision "". **KEINE Codex-Verdikt-Signatur am Head.**
- **Verdikt: NICHT QUALIFIZIERT.** Required-Kontext Selected Checks (15368) ist am exakten Head grün belegt, aber (a) Workflow-Rot durch display-only-Fallback-Job, (b) Head rückständig/BEHIND gegen develop 64a16557d2 (Regel: Integration nur via merge origin/develop), (c) fehlende Review-Signatur.
- **Eine Mindestaktion:** Lane 0428-308: `git merge origin/develop`, normaler Push, EIN Hosted-Run am neuen exakten Head (mit manifest_validation/runtime_identity-Isolation aus develop); danach unabhaengige Codex-Review-Signatur auf diesem SHA.

## PR #1887 — fix(0428-263): name single real verifier behind Perses three-state status

- **Head/State:** a2810924bf389a180a4714c620ec3aad263bb78f (ls-remote = gh deckungsgleich), base develop, OPEN, MERGEABLE / mergeStateStatus **BEHIND** (1 ahead / 42 behind vs develop 64a16557d2).
- **Run am exakten Head (einziger):** 46207953962 "CI · PR #1887" pull_request, completed/**success**, 2026-11-29T00:45:49Z (gh api runs?head_sha exakt ein Treffer; gh pr checks + check-runs bestaetigen).
- **Job-Zeugen am Head:** PR Selected Checks 141180571464 **pass** (Integration 15368) · PR · Trusted Plan 141174869795 pass · PR · Exact Candidate 141174921418 pass · Workflow policy 141174869729 pass · Source format 141174869517 pass · Native gate plan 141174869888 pass · Go unit shards (owner/packages/cli-0..3: 141174921487/…/141174921517) pass · Validation go-vet 141174921485 / go-build 141174921466 pass · Focused Python 141174921422 pass · Runner Interface 141174921420 pass · Demo Pin 141174921412 pass · Selected Runtime docker·data-capabilities 141175234395 pass; Native matrix + Core-less + Public Contracts + HA/Workstation/Pre-Release + validate = skipping (Planner-Auswahl, keine Pflichtlucke).
- **Reviews/Threads:** reviews [] · keine Threads · comments 0 · reviewDecision "". **KEINE Review-Signatur am Head.** (App-Suiten claude/mistralai "queued" = nicht-terminal, kein Zeuge.)
- **Verdikt: QUALIFIZIERT-FUER-REVIEW** (technical qualification: alle Required-Pflichtlaeufe am exakten Head terminal gruen, Run 46207953962) **mit Luecke** unabhaengiger Review-Signatur.
- **Eine Mindestaktion:** Codex-Review-Signatur (max 2 aktive Sessions) auf a2810924 anfordern; Merge erst nach develop-Aktualisierung per normalem `git merge origin/develop` + einem Hosted-Run auf dem neuen exakten Head (BEHIND-Zustand beruecksichtigen).

---

## Querschnitt / Abhaengigkeiten

- Alle drei PRs sind OPEN/MERGEABLE aber **BEHIND** develop; develop-Tip ist 64a16557d2. Integration vor Merge nur via `git merge origin/develop` + normaler Push (Owner-Regel 25.11.), kein Force/Cherry-Pick.
- Kein gueltiger gruen Required-Kontext wurde erneut ausgefuehrt (Regel 5.4): #1887 Selected Checks 141180571464 pass bleibt gueltige Evidence fuer a2810924.
- App-Suiten (claude/mistralai) haengen in allen drei PRs in "queued" — kein terminaler Zustand, als Evidence unbrauchbar; nicht als Rot/Gruen gewertet.
- Plan-/Karten-Owner-Feld: Karte 0428-381 auf origin/main "owner: unassigned / planned"; Claim-Publikation laeuft parallel ueber Luna.
