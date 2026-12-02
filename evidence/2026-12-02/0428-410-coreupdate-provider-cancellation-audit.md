# 0428-410 · Core update provider cancellation diagnosis

- Card: `t-20261202-coreupdate-provider-cancellation-audit` (0428-410) — read-only Diagnose (Hunt42/Core), Luna-Disposition
- Develop SHA (baseharbor): `64a16557d2a1493a15acbb8dffb464866c2471ee` (origin/develop)
- Plan board: `dffd11c7`
- Scope: read-only. No source/test/PR/CI edits, no runtime launch, no subagents.

## Ziel

Bestimmen, ob der Core-Update-Provider-Pfad bei Caller-/Kontext-Abbruch einen
nutzer*sichtbaren Cancellation-/Liveness-/Hänge-Defekt oder einen verlorenen
Cleanup erzeugt.

## Trace: caller context → provider operation

1. **CLI-Einstieg** — `cmd/baha/main.go:50`
   `ctx, stop := interruptibleProcessContext()`. Der Kontext wird aus
   `context.Background()` per `context.WithCancel` erzeugt; `os.Interrupt` und
   `syscall.SIGTERM` rufen `cancel()` (`.go:73-108`). Erster Signalweg führt
   nur `cancel()` aus und startet einen 2-Sekunden-Zwangsexit (`os.Exit`).
   Der Kontext ist also ein echter, abortierbarer Kontext, der bis zur
   Kommandoebene durchfließt.

2. **Self-Update-Arm** — `cmd/baha/update_mutation.go:97`
   `reconcileNativeCoreProviders(ctx, check.Target)` wird mit dem
   prozessweiten `ctx` aufgerufen, aber **nur**, wenn `controlPlaneExists`
   (`baha update --check` / Self-Update mit Steuerungsebene). Das ist der
   einzige Produktionsaufruf der Native-Update-Kette.

3. **Reaktion** — `cmd/baha/update_core_native.go:418` (`reconcileNativeCoreProviders`)
   Threadet `ctx` durch `executeNativeCorePlan`, `buildBoundProviderTransaction`
   und `ResolveOwnedServiceVolume` (`:549-569`). Alle Aufrufe erhalten den
   Caller-Kontext.

4. **Transaktion** — `internal/coreupdate/provider_mixed_transaction.go:99`
   `RunMixedProviderUpdates(ctx, …)` ruft `ExecuteJournaled(ctx, …)`. Der
   `ctx` wird an alle Hooks weitergegeben.

5. **Journaled-Execute** — `internal/coreupdate/execution_journal.go` und
   `internal/coreupdate/plan.go:251` (`Execute`)
   `Execute` prüft **vor jedem Delta** `if err := ctx.Err(); err != nil { return err }`
   (`.go:264`, `.go:295`). Bei Abbruch wird die Transaktion sauber unterbrochen,
   der letzte Schritt als `apply_failed`/`verify_failed` im Journal markiert und
   der Fehler an den Caller zurückgegeben. Jederzeit abbrechbar.

6. **Recovery-Zweig** — `internal/coreupdate/provider_driver.go:99`
   ```go
   rollbackCtx, cancel := context.WithTimeout(context.Background(), 2*time.Minute)
   defer cancel()
   ```
   Nach einem Fehler in `ExecuteJournaled` wird ein **neuer** Kontext aus
   `context.Background()` mit einer 2-Minuten-Begrenzung erzeugt. Dieser
   `rollbackCtx` hängt **nicht** am Caller-Kontext.

## Bewertung: Cancellation / Timeout / Cleanup

### Liveness / Hänge (Caller-Abbruch während des Updates)
**Kein Defekt.** Der eigentliche Update-Vorgang (`ExecuteJournaled` → `Execute`)
ist vollständig an den Caller-Kontext gebunden und bricht bei
`os.Interrupt`/`SIGTERM` sauber und sofort ab (Journal-Status `*_failed`).
Es gibt keinen „Hängenbleiben-nach-Abbruch". Die 2-Minuten-Recovery ist
ausdrücklich als **selbständige Recovery-Sicherung** konzipiert: sie läuft
nach Abbruch des Clients weiter, um einen unterbrochenen Provider über das
durable Journal zurückzusetzen (`a.Recover` → `ops.Record(_, "recovered")` →
`journal.Record(_, "recovered")`). Das ist beabsichtigt (durable recovery),
kein Hängenbleiben.

### Verlogener Cleanup
**Kein verlogener Cleanup.** Bei einem fehlerhaften Provider-Apply/Verify wird
die Recovery-Kette (`RecoveryPoint`/`a.Recover`/`Compose.Restore`/
`ReconcileOriginal`/`VerifySemantics`) im `rollbackCtx` erzwungen und der
`"recovered"`-Zustand dauerhaft im Journal persistiert. Das Recovery-Ergebnis
wird in bestehenden Tests belegt:
`TestNativeProviderReplayRestoresOriginalDataBeforeRetry`
(`internal/coreupdate/provider_driver_test.go:80`) prüft `restores==1`,
`original==1` und den `"recovered"`-Journalzustand nach einem `failPinned`.

### Kontext-Detach (Beobachtung, kein Defekt)
`rollbackCtx` (`.go:99`) entkoppelt die Recovery vom Caller-Kontext und begrenzt
sie auf 2 Minuten. Praktische Folge: Läuft die Recovery im Intervall
`[caller-canceled … caller+2min]` weiter, kann ein bereits beendeter Parent
(`baha update`) sterben, bevor die Recovery abgeschlossen ist; das Ergebnis
bleibt aber über das Journal durabel und wird beim nächsten Lauf über den
`applying`/`apply_failed`/`verify_failed`-Replay-Pfad wiederaufgenommen
(`execution_journal.go:36-44`, `:71-80`). **Kein Datenverlust**, da die
Volume-/Compose-Recovery im Journal verankert ist. Dies ist eine robuste
Wiederherstellung, keine unbeabsichtigte Kontext-Entkopplung.

## Maximal abgekoppelter Zeitraum
Recovery-Prozess: bis zu **2 Minuten** (`provider_driver.go:99`), unabhängig
vom Caller-Kontext.

## Disposition
**Kein Produkt-Fehler.** Der Update-Pfad ist bei Caller-/Kontext-Abbruch
liveness-sicher (sofortiger, journaledter Abbruch) und erzeugt keinen
verlogener Cleanup (durable Recovery über Journal). Die `context.Background`-
Begrenzung in `provider_driver.go:99` ist eine beabsichtigte Recovery-Sicherung,
kein Defekt. Kein PR, keine Implementation.

**Folgekarte / Hold (optional, nicht blockierend):** Für konsistente
Beobachtbarkeit könnte die Recovery die Caller-ID/Einstiegsfunktion im Journal
oder Recovery-Zeichen protokollieren, damit ein vor Recovery-Abschluss sterbender
Parent den Wiederherstellungsstatus external projezierbar macht. Das ist eine
Verbesserung der Observierbarkeit, kein korrekturer Zwang.

## Erwartete Regression-Form (falls der optional Folgekarte gewählt wird)
- Unit-Test in `internal/coreupdate/provider_driver_test.go`, der nach
  `ExecuteJournaled`-Fehler bestätigt, dass der Recovery-Zweig den
  einsetzten (nicht `Background`) Kontext an `ops.Recover`/`ops.Record`
  durchreicht (Mock-`NativeProviderOps`, die den abgebrochenen Kontext
  verifiziert).
- Bestätigung, dass ein vor Recovery-Abschluss beendeter Parent den
  `"recovered"`-Journalzustand nicht verliert (bereits durch
  `TestNativeProviderReplayRestoresOriginalDataBeforeRetry` gedeckt).

## Belege (datei:zeile)
- `cmd/baha/main.go:50`, `:73-108` — `interruptibleProcessContext()` (cancel on interrupt/term).
- `cmd/baha/update_mutation.go:97` — einziger Produktionsaufruf von `reconcileNativeCoreProviders`.
- `cmd/baha/update_core_native.go:418`, `:549-569` — Kontext-Durchreichung zur Transaktion.
- `internal/coreupdate/provider_mixed_transaction.go:99` — `ExecuteJournaled(ctx, …)`.
- `internal/coreupdate/execution_journal.go:36-44,71-80`, `plan.go:251-318` — `Execute` prüft `ctx.Err()` pro Delta.
- `internal/coreupdate/provider_driver.go:91,99-116` — Recovery-Start + `context.WithTimeout(context.Background(), 2*time.Minute)`.
- `internal/coreupdate/provider_driver_test.go:80` — Recovery-Ergebnis (restores/original/recovered) belegt.

Diesse Diagnose autorisiert keine Implementation, Akzeptanz oder Merge.
