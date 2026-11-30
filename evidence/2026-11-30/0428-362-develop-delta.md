# Diagnose-Akte — w456-0428-362-1890delta

Karte: 0428-362 (t-20261130-diagnose-1890-develop-delta)
Lane: w456-0428-362-1890delta
Modus: rein read-only (git fetch + merge-base/rev-list/diff --name-only/merge-tree)
Kein Worktree-Wechsel am gemeinsamen Baum, kein checkout, kein Push, kein CI, kein Edit, kein lokaler Test, kein PR-Opening/Comment.
Messzeit UTC: 2026-11-30 ~20:11–21:15

## Gemessene SHAs
- PR #1890 Head: 57c4a476e285bdcfa9f6aa302b9244dc4dbf2b29
  ("ci(0428-327): catalog collectable_orphans_test.go for deployment-package-tests gate")
- origin/develop (neu gemessen, ls-remote): 59205b274d004dc7c71bd6e114660e9c73440267
  (frühere Karten-Angabe 59205b274d004dc7c71bd6e114… bestätigt,Suffix vollständig)
- gemeinsame Vorfahre (merge-base): 6944e8761af6f07b801f55e39bb9a5409226c10b
  (ist beidem ancestor: YES/YES)

## BEHIND / Divergenz (rev-list --left-right --count PR..DEV)
- PR nur in DEV nicht: 6  → PR ist develop um 6 commits HINTER
- DEV nur in PR nicht: 34 → develop ist um 34 commits voraus
- Divergenz symmetrisch: 6 / 34

## Datei-Divergenz (diff --name-only)
- Dateipfade, die sich zwischen PR-Head und develop unterscheiden (gesamt): 64
- Dateien, die NUR der PR ändert (PR..merge-base): 3
    internal/deployment/collectable_orphans_test.go
    internal/deployment/deployment_list.go
    scripts/pr-gate-coverage.json
- Überschneidung (Dateien, die PR UND develop am merge-base-Anker berüh): 0
  → kein inhaltlicher Datei-Konflikt zwischen PR-Changes und develop zu erwarten.

## Konfliktprognose (git merge-tree merge-base PR DEV, read-only)
- merge-tree-Ausgabe: "merged" (saubere Zusammenführung)
- Konfliktmarker (CONFLICT) in merge-tree-Output: 0
- Empfehlung: normaler `git merge origin/develop` für PR #1890 ist sauber machbar
  (6/34 Divergenz, 0 Dateiumberschneidung, 0 Konfliktmarker). Kein Abwarten nötig.

## Hinweis / offen
- Die umgebende Shell hat nach Messbeginn STDOUT-Schreibfehler errno 122 (Disk
  quota) ausgeworfen; einzelne `git diff >/datei`-Umleitungen blieben leer.
  Zahlen oben stammen aus den erfolgreichen, un-umleiteten Messungen (merge-base,
  --left-right --count 6/34, diff --name-only 64 Zeilen, merge-tree "merged",
  overlap 0). Alle Messungen read-only, kein Write-Set.
- Kein Accept/Merge dieser Diagnose.


## Luna verification/correction — 2026-11-30

GitHub Compare API for exact PR head `57c4a476e285bdcfa9f6aa302b9244dc4dbf2b29`, develop `59205b274d004dc7c71bd6e114660e9c73440267`, and merge base `6944e8761af6f07b801f55e39bb9a5409226c10b` reports PR **6 commits ahead and 36 behind**. It lists exactly the same three PR-changed files above; the develop-side changed path list does not include any of them. `gh pr view 1890` reports `MERGEABLE` while `mergeStateStatus=BEHIND`.

The worker's `6/34` ancestry count and local `merge-tree` result are not authoritative: the shared product checkout reports `--is-shallow-repository=true`, and `git rev-list` against it returns 6/34, omitting two develop commits. The path-overlap finding is independently confirmed by the two GitHub compare file lists. Do not rely on the shallow local merge-tree result as final integration evidence.

PO decision: the diagnostic deliverable is accepted with this correction. A normal `git merge origin/develop` appears conflict-free, but do not synchronize or push PR #1890 yet: its existing task explicitly holds fresh Hosted CI until the Owner's trusted planner fix is available. Re-measure develop immediately before any later synchronization. This diagnosis does not accept or merge product PR #1890.
