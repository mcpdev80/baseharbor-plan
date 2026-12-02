# 0428-414 — Mixed-Provider-Update Abbruch-Diagnose (read-only)

- **Karte:** 0428-414 · Mixed update cancel audit (review, low priority, release v0.4.28)
- **Auftrags-ID:** t-20261202-coreupdate-mixed-transaction-cancellation-audit
- **Entwickler-SHA (origin/develop):** `64a16557d2a1493a15acbb8dffb464866c2471ee` (2026-12-01)
- **Ausführung:** read-only. Keine Änderungen, kein Rerun, keine Runtime-Launches, keine Subagenten.
- **Bewerteter Code:** `internal/coreupdate/provider_mixed_transaction.go#L90-L145`

## Zielbeantwortung

1. **Koppelt `RunMixedProviderUpdates` die Mixed-Provider-Transaktion bewusst vom Caller-Abbruch ab?** — **Ja.**
2. **Wird eine 2-Minuten-Frist angelegt?** — **Ja.**
3. **Bleiben Rollback- und Journal-Zustand bei Caller-Abbruch korrekt?** — **Ja**, eingeschränkt auf die Recovery-Phase (Details unten).

## Exakter Fund (Datei:Zeile)

`internal/coreupdate/provider_mixed_transaction.go:106`:

```go
rollbackCtx, cancel := context.WithTimeout(context.Background(), 2*time.Minute)
defer cancel()
```

Direkt davor (`:101-105`) wird der Fehler aus `ExecuteJournaled(ctx, ...)` ausgewertet, dann mit `context.Background()` eine **neue, vom Caller-Context unabhängige** Context-Kette erzeugt. Der originale Caller-`ctx` wird für die Recovery nicht weitergereicht.

## Kontext- und Abbruch-Trace

**Aufer-Kette (Eingang):**
`cmd/baha/update_core_native.go:418` `reconcileNativeCoreProviders(ctx, …)` → `:572` `RunMixedProviderUpdates(ctx, …)` → `:99` `ExecuteJournaled(ctx, plan, journalPath, hooks)`.

- Der Caller-`ctx` aus `cmd/baha` erreicht `RunMixedProviderUpdates` unverändert und wird an `ExecuteJournaled` weitergeleitet.
- Innerhalb von `ExecuteJournaled` (`internal/coreupdate/execution_journal.go:30,54`) wird `ctx.Err()` in den Anwendungsschleifen geprüft — ein abgebrochener Caller-`ctx` beendet die eigentliche **Anwendung** also korrekt und sauber.
- `Execute` (`internal/coreupdate/plan.go:265`) leitet `ctx` an Preflight/RecoveryPoint/Apply/Verify weiter und bricht bei `ctx.Err()` ab.

**Der bewusste Schnittpunkt (Abkopplung):**
Sobald die Anwendung fehlschlägt (`:99-101`), wird der Caller-`ctx` **ausgetauscht**. Die Recovery (`:108-128`) läuft auf `rollbackCtx` (Background, 2-minütige Frist) und **nicht** auf dem Caller-`ctx`. Das ist die einzige Stelle, an der der Caller-Abbruch bewusst ignoriert wird.

**Warum bewusst und erforderlich:**
- Die Recovery rollt von der Anwendung betroffene Provider-Zustände (`applying`/`apply_failed`/`verify_failed`) über `hooks.Recover` + `ops.Record` + `journal.Record` in den Zustand `recovered` zurück.
- Diese Recovery greift in **lebhafte Runtime-Objekte** (OpenBao/Keycloak-Adapter, Postgres-Volumen, Compose-Projekte). Würde man den Caller-`ctx` weiterreichen, könnte ein bereits abgebrochener Parent die Recovery vorzeitig abbrechen und so einen **teilen, nicht atomaren Rollback** hinterlassen (ein Provider recoveryiert, der nächste nicht).
- Die 2-minütige, von Background abgeleitete Frist garantiert eine deterministische Obergrenze für die Recovery, ohne von äußeren Timern/Lebenszyklen abzhängen.
- Parallel existiert dasselbe Muster in `internal/coreupdate/provider_driver.go:99` (Native-Pfad, analog) — die Mixed-Implementierung (`:106`) spiegelt es konsistent wider. Das bestätigt die Intentionalität, nicht einen Vergessen-Zustand.

## Rollback-/Journal-Zustand bei Caller-Abbruch

- **Während der Anwendung:** Ein Caller-Abbruch prägt sauber via `Execute`/`ExecuteJournaled` (`ctx.Err`-Checks an `:30,54`/`:265`); fehlgeschlagene Schritte landen als `apply_failed`/`verify_failed` im Journal (`plan.go:277,281`).
- **Nach dem Abbruch → Recovery:** Die Recovery (`:108-128`) recovered **nur** Mutationen, die **während dieser einen Invocation** eingetragen wurden. Der Guard an `:116` (`previous := prior[...]; previous == "applying"/"apply_failed"/"verify_failed" → continue`) schließt das Zurückrollen bereits vor der Invocation unterbrechener Zustände aus — das erfordert eine erfolgreiche Preflight und eine ausdrückliche Recovery-Admission auf einem späteren Lauf. Das ist bewusst (`:113-118`) und durch den bestehenden Test `TestMixedUpdatePreflightFailurePreservesExistingInterruptedProvider` (`provider_mixed_transaction_test.go:11`) abgedeckt.
- **Nicht abgedeckt (Befund, kein Defekt):** Für den Edge-Fall, dass die 2-Minuten-Frist während der Recovery selbst abläuft oder die Recovery interuppiert wird, liefert `:119-127` nur einen joinenden Fehler zurück (`automatic recovery failed`/`provider recovery receipt failed`/`persist provider recovered state`), **ohne** Recovery-Wiederholung. Das Journal verbleibt jedoch im jeweiligen Fehler- (`apply_failed`/`verify_failed`) oder Zwischenzustand und ist auf dem nächsten Lauf replaybar (`execution_journal.go:34-38`). Das ist ein **enger, nicht-blockierender Implementierungsbefund**, keine Sicherheits- oder Inkonsistenzlücke.

## Maximal abgekoppelte Dauer

Die Recovery läuft höchstens **2 Minuten** (Background-derived Timeout, `:106`). Danach wird der ursprüngliche Anwendungsfehler (`:129` `return err`) mit eventuellen Recovery-Fehlern joined. Die eigentliche Anwendung bleibt weiterhin am Caller-`ctx` gekoppelt und wird nicht abgekoppelt.

## Disposition

**Kein Produkt-Fefekt. Kein Produkt-Change.**

Die Abkopplung der Mixed-Provider-Transaktion vom Caller-Abbruch während der Recovery ist **intentional, erforderlich und sicher**:
- Sie verhindert einen teilen/nicht-atomaren Rollback in lebhafte Runtime-Objekte.
- Sie hält Journal- und Recovery-Zustand über das durable Journal konsistent und replaybar.
- Sie ist konsistent zum Native-Pfad (`provider_driver.go:99`) und durch den bestehenden Test abgedeckt.

**Eine einzige, eng begrenzte Folgekarte (optional, nicht-blockierend)** würde die Recovery-Wiederholung bei Fristablauf/Unterbrechung hinzufügen:

- **Schreibmenge:** `internal/coreupdate/provider_mixed_transaction.go` — Wrap der Recovery-Schritte `:119-127` in eine kurze Wiederholungsschleife (z. B. bis zur `rollbackCtx`-Frist, mit minimaler Pause), die bei `recoverErr`/`recordErr` nicht sofort joinet, sondern erneut versucht und erst nach Ablauf der Frist den Fehler zurückgibt.
- **Regeneration:** `internal/coreupdate/provider_mixed_transaction_test.go` — neuer Test, der eine `Recover`-Hook, die zuerst fehlschlägt und dann gelingt, über eine zurückgegebene `recovered=true`/`recovered state`-Persistierung verifiziert, plus Negativfall bei vollständiger Fristüberschreitung.

Dieser Diagnoseauftrag autorisiert keine Implementierung, Akzeptanz oder Merge.

## Belege

- Vertrag: `origin/main` tasks/t-20261202-coreupdate-mixed-transaction-cancellation-audit.md (Board `72f3150`)
- Beweis `provider_mixed_transaction.go#L90-L145` (develop `64a16557d2`)
- Analoges Native-Muster: `provider_driver.go#L90-L116`, `:99`
- Kontext-Prüfpunkte: `execution_journal.go#L30,54`, `plan.go#L265`
- Aufer: `cmd/baha/update_core_native.go#L572`
- Bestehender Test: `provider_mixed_transaction_test.go#L11`

## PO disposition

No implementation follow-up is warranted. The report found no product defect: caller cancellation stops application, bounded recovery is deliberately detached, and interrupted recovery errors remain journaled and replayable. The optional retry hardening idea is not part of this disposition because no user-visible correctness failure was demonstrated.
