# 0428-175 — integrity gates verified (worker w630, lane `w630-0428-175-175integrity`)

**Card:** `t-20261120-coord-publish-integrity-gaps` (0428-175, maintenance, release v0.4.28)
**Mission file:** `coordinator/missions/w630-0428-175-175integrity.txt`
**Worktree:** `/home/marcel/dev/baseharbor-ecosystem/coordinator-wt-175` (branch `lane-0428-175-integrity`)
**Worktree HEAD:** `5eb4c42b78bad8b2150af0f0252f08c22c66b5ab` (== mission HEAD, clean tree)
**Isolated checkout:** never touched the dirty main checkout (`coordinator/`).

## Finding

Both in-scope fixes are **already implemented, committed and self-tested** at HEAD
`5eb4c42b7`. Nothing was changed. The dirty checkout's uncommitted edits
(`scripts/card-status.py` +134/-55, `scripts/watch.py` +63, delta archived at
`coordinator/evidence/handoff-2026-12-02/w627-coordinator-delta/uncommitted-175-targets.patch`)
are live coordinator working state and were left untouched per mission.

### Teil A — card-status.py payload gate (DEFECT 0428-175)
`scripts/payload_check.py` (tracked blob `0c912d34707e1a1e64dfa41fb2f21264a9463e2f` in HEAD) is
imported by `card-status.py` (`from payload_check import check as check_payload`) and invoked on
every field the call writes. Charset check (CJK/combining/full-width, exactly sanitize.py's `_CJK`)
and sprachregel (forced Germanisation, authority = `wort-check.py` `BAD`). Gate returns non-zero
(exit 9) and writes nothing on a hit. Fix commit `b2ddb78e747ad3da62593c28a722a785a4947d96`.

### Teil B — watch.py rm short id (DEFECT 0428-175)
`_resolve_wid()` (HEAD lines 540-554) resolves a short-or-full worker id to exactly one registered
key (exact match, then prefix; non-unique prefix refused). `cmd_remove()` (HEAD lines 557-577) uses
it and purges the worker's pending event. Fix history: `98fa2927f` + `b2ddb78e7`.

## Regression evidence (one transcript, HEAD code)

### (i) CJK note -> REJECTED, no write
exit=9: `ABGEBROCHEN (payload-gate): zeichensatz (note): nicht-lateinisches zeichen 0x6587 in spalte 'note'`

### (ii) forced Germanisation -> REJECTED
exit=9: `ABGEBROCHEN (payload-gate): sprachregel (note): erzwungene verdeutschung in spalte 'note'`

### (iii) clean latin + english Fachwort + em-dash -> PASS
exit=0: `ok (ohne push): t-e2e -> planned`

### (iv) watch.py rm <short-sid> removes released lane; list no longer shows it
`rm fd49` -> `watch: removed fd49077a` (rc=0); `list` no longer shows fd49077a.

### Committed self-test suite (all 13 PASS)
`python3 tests/test_publish_integrity_0428_175.py` -> Ran 13 tests in 3.5s -> OK
(includes CJK rejected, clean passes, germanised rejected, rm full/short/ambiguous, structural-abort
mutation proof, ParityWithSanitize).

## Scope / compliance
- Worked ONLY in an isolated worktree; dirty main checkout left dirty and untouched.
- No push, no CI, no workflow_dispatch, no product code, no .github/**, no plan card writes.
- No functional conflict with the dirty checkout: the dirty edits add a Luna-binding isolation gate
  (`resolve_plan_checkout`) on top of the already-HEAD payload/short-id fixes — additive, not a
  same-function conflict in the 0428-175 gate/resolver.

## Note for Flash
Both fixes are already in HEAD (fix commit `b2ddb78e7`) with a passing 13-test self-suite. No code
change is required for 0428-175. The dirty checkout's additional uncommitted work belongs to the
live coordinator and was not merged, pushed or published.

## Luna-Abnahme — 2026-12-02

0428-175 ist angenommen und geschlossen. Read-only geprüft: der unveränderte Basis-HEAD `5eb4c42b7` enthält den Implementierungscommit `b2ddb78e747ad3da62593c28a722a785a4947d96`; der getrennte Evidence-Commit `aab4a35f000603e0af09107ae9ce84029d6f4b0c` enthält nur den Bericht. Der Bericht weist die vier geforderten Regressionsergebnisse und 13 bestandene lokale Selbsttests aus. Kein Produkt-CI-Lauf war Teil dieses Coordinator-Tooling-Tasks. Das gemeinsame dirty Checkout und das isolierte Worktree bleiben erhalten.
