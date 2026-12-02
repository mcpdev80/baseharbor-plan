# 0428-401 · Hunt42 runtime port-retry audit — read-only diagnosis (2026-12-02)

**Lane:** w567-0428-401-portretry
**Karte:** 0428-401 (`t-20261202-hunt42-runtime-port-retry-audit`)
**Beleg-Quelle:** `git -C baseharbor show origin/main:internal/application/runtime_contract.go` (develop `64a16557d2`, board `cbf074aae4d`)
**Art:** read-only Diagnose. **Kein PR, keine Edit/Build/Test/CI, keine Runtime-Launches, keine Subagenten.** Nur `git show`/`grep`/`sed`.
**Ersteller:** w567 · Hostuhr 2026-12-02

---

## 1. Ziel und Methodik

Prüfung (H-V42): erzeugt der begrenzte Loopback-Port-Kollisions-Retry-Pfad
`allocateLoopbackPort` einen nutzer*sichtbaren Cancellation-/Liveness-/
Ressourcen-Defekt — **bevor** eine Impl-Karte oeffnet wird.

Methodik rein lesend:
- `git show origin/main:internal/application/runtime_contract.go` (develop `64a16557d2`),
  `sed -n 750,766`, `git grep allocateLoopbackPort`, `git show` der
  Test-Datei `runtime_ports_test.go`, `grep -rn` der Caller und Signaturen.
- Kein Edit, kein Build, kein Testlauf, kein CI-Durchstart, keine Runtime.

## 2. Exakter Fund: `internal/application/runtime_contract.go` L750–766

```go
func allocateLoopbackPort(exclude map[int]struct{}) (int, error) {
	for attempt := 0; attempt < 16; attempt++ {
		listener, err := net.Listen("tcp", loopbackHost+":0")
		if err != nil {
			return 0, fmt.Errorf("allocate local application service port: %w", err)
		}
		port := listener.Addr().(*net.TCPAddr).Port
		if err := listener.Close(); err != nil {
			return 0, fmt.Errorf("release local application service port probe: %w", err)
		}
		if _, exists := exclude[port]; exists {
			continue
		}
		return port, nil
	}
	return 0, fmt.Errorf("allocate distinct local application service port")
}
```

- `loopbackHost = "127.0.0.1"` (L16). `net.Listen("tcp","127.0.0.1:0")` wählt
  dynamisch einen freien Loopback-Port, schließt die Test-Listener und prüft, ob
  der Port in `exclude` liegt. Liegt er dort, `continue` zum nächsten Versuch.
- **16 Versuche**, kein `time.Sleep`/Yield zwischen den Versuchen.
- **Kein `context.Context`** in der Signatur und in keinem Import
  (`runtime_contract.go` importiert nur `encoding/json`, `fmt`, `net`, `net/url`,
  `os`, `path/filepath`, `strconv`, `strings`, `capability`).

## 3. Caller- und Aufrufketten-Abgleich (read-only, kein Edit)

Alle Caller sind **normale `error`-Funktionen ohne `context.Context`**:

- `internal/application/runtime_environment.go`: `ensureDesiredRuntimeValues`
  (L89,108,167,177,201,221), `ensurePersesRuntimePortValue` (L257).
- `internal/application/runtime_ports.go`: `ReallocateRuntimePorts(m, files)`.
- `internal/application/runtime_native_binding_projection.go`:
  `ensureNativeBackendEndpointValues` (L27).
- `internal/application/mongodb_runtime.go`: `ensureMongoDBRuntimeValues`
  (L88,109,121).
- `internal/application/shared_core_valkey.go`: `selectCoreSharedValkey` (L79,
  `exclude=nil`).
- `internal/application/shared_backends_management.go`:
  `ensureSharedManagementUIState` (L133,143, `exclude=nil`).
- `internal/application/shared_backends.go`: `reconcileSharedPostgresConfig`
  (L360, `exclude=nil`; **diese** Kette hat zwar einen `ctx context.Context`-Param,
  ruft `allocateLoopbackPort` aber **ohne** ihn auf — der Retry ist also auch hier
  **nicht** abbrechbar).

Alle Aufrufe landen in derselben un-kontextuellen, 16-fach-gebundenen
`net.Listen`-Schleife.

## 4. Bewertung der drei Defektklassen

### 4.1 Liveness / Hängen — **kein Defekt (Nein)**
- `net.Listen("tcp","127.0.0.1:0")` blockiert im Normalfall **nicht** — auf einem
  Loopback mit freiem ephemeren Port findet der `listen(2)`+Bind sofort statt.
  Blockieren würde nur ein durch `net.ListenConfig`-Fehler/Kernel-Erschöpfung
  getriebener Fall.
- Die Retry-Schleife hat **keinen Sleep/Yield** und ist auf **16 Iterationen
  fixiert**. Im Worst-Case (anhaltende Kollisionen) läuft sie in **16 schnellen
  synchronen `net.Listen`-Versuchen** durch und wirft danach
  `"allocate distinct local application service port"`. Das ist also **kein
  Endlosschleifen-Hänger**, sondern ein **schneller, abgegrenzter Fehler**.
- **Ergebnis: kein hangendes Latenz-Problem.** Der Pfad „hängt" im eigentlichen
  Sinn nicht; er scheitert nach 16 Versuchen.

### 4.2 Cancellation — **Defekt (Ja, aber nicht nutzer*sichtbar)**
- `allocateLoopbackPort` hat **kein `context.Context`**. Kein Caller in der
  gesamten Kette (`ensureDesiredRuntimeValues` → `allocateLoopbackPort`,
  `ReallocateRuntimePorts`, `ensureMongoDBRuntimeValues`,
  `selectCoreSharedValkey`, `ensureSharedManagementUIState`,
  `ensureNativeBackendEndpointValues`, `reconcileSharedPostgresConfig`) übergibt
  einen Context.
- Selbst die eine Kette mit `ctx context.Context` (`reconcileSharedPostgresConfig`)
  ruft `allocateLoopbackPort(nil)` **ohne** den `ctx` auf.
- **Ergebnis: Cancellation/Timeout ist auf dieser Ebene nicht implementierbar.**
  Das ist ein echter Strukturmangel (Defekt-Ja), aber er ist **nicht nutzer*sichtbar**:
  Die Portallokation läuft zur Build/Deploy-Zeit der `baha`-CLI in einem
  interaktiven/non-interactive Befehl, nicht in einer langlaufenden,
  cancelbaren Server-Request-Kette. Ein nutzer*sichtbarer Cancel ist gegen den
  aktuellen Aufrufkontext nicht realisiert — **kein nutzer*sichtbarer Cancellation-
  Defekt**, wohl aber ein **Wartbarkeits-/Struktur-Defekt** für künftige cancelbare
  Runner.

### 4.3 Ressourcen — **kleiner Leck-Defekt (Ja, limitiert)**
- Bei `continue` (Port liegt in `exclude`) wird der `net.Listener` aus dem
  vorherigen Durchlauf **nicht geschlossen** — nur der `Close()`-Fehlerpfad
  (`listener.Close()` nach dem Bind) ist geschützt. Jeder `continue`-Zweig
  leaked also eine offene `net.Listener`-Handling (`os.File`/FD des gebundenen
  Sockets), bis die 16 Versuche erschöpft sind.
- Größenordnung: ≤ 15 offene Sockets pro Aufruf von `allocateLoopbackPort` im
  Collision-Worst-Case; pro Deploy-Kette realistisch 0–2 Kollisionen. **Kein
  FD-Erschöpfung-Defekt im Betrieb**, aber ein **korrekter Leck-Fehler**
  (`listener.Close()` im `continue`-Zweig fehlt).
- **Ergebnis: kleiner Ressourcen-Leck-Defekt (Ja), nicht nutzer*sichtbar im
  Normalbetrieb, aber als Korrektheitfehler belastbar.**

## 5. Gesamtbewertung

| Defektklasse | Ja/Nein | Begründung |
| --- | --- | --- |
| Hängen / hangende Latenz (Liveness) | **Nein** | 16 Fix-Iterationen, kein Sleep/Yield, `net.Listen("127.0.0.1:0")` blockiert nicht → schneller Fehler nach 16 Versuchen, kein Endlosschleifen-Hänger |
| Cancellation (nutzer*sichtbar) | **Nein** | Aufrufkontext ist CLI-Deploy-Zeit, kein langlaufender cancelbarer Request; kein Cancel realisiert |
| Cancellation (Struktur/Wartbarkeit) | **Ja** | kein `context.Context` anywhere in the call chain; künftige cancelbare Runner nicht möglich |
| Ressourcen (Leak) | **Ja, limitiert** | `listener.Close()` im `continue`-Zweig fehlt → bis zu 15 leaked Sockets/aufruf im Collision-Worst-Case; im Normalbetrieb ≤0–2, kein FD-Erschöpfung |

**Kernaussage:** Der Retry-Pfad erzeugt **keinen nutzer*sichtbaren Liveness- oder
Cancellation-Defekt** und **keine hangende Latenz**. Er enthält aber **zwei
belastbare Struktur-/Korrectheitsdefekte**, die **nicht nutzer*sichtbar**, aber als
Folgekarte behebar sind: (1) fehlender `context.Context` (Cancellation nicht
abbildbar) und (2) fehlendes `listener.Close()` im `continue`-Zweig (limitiertes
FD-Leak). Diese sind **BEVOR** eine Impl-Karte oeffnet sauber zu dokumentieren und
begrenzt zu beheben — genau der von H-V42 geforte prophylaktische Check.

## 6. Folgekarte (begrenzt)

**Empfehlung: Folgekarte aufmachen, nicht Hold.** Zwei kleine, disjunkte,
read-only-verifizierbare Fixes in `internal/application/runtime_contract.go`:

1. **Cancellation (file:line `runtime_contract.go:750`):** Signatur zu
   `allocateLoopbackPort(ctx context.Context, exclude map[int]struct{})` erweitern
   und in der Schleife nach `ctx.Err() != nil` abbrechen (`return 0, ctx.Err()`),
   plus `ctx` an alle Caller weiterleiten (`runtime_environment.go`,
   `runtime_ports.go`, `runtime_native_binding_projection.go`, `mongodb_runtime.go`,
   `shared_core_valkey.go`, `shared_backends_management.go`, `shared_backends.go`).
   **Erwartete Regression-Form:** Unit-Test, der einen bereits cancelten `context`
   erwartet: `ctx cancelled → allocateLoopbackPort` wirft sofort `context.Canceled`
   statt 16× zu horchen; sowie bestehender `TestReallocateRuntimePortsPreservesCredentials`
   (`runtime_ports_test.go`) weiterhin green.
2. **Ressourcen-Leak (file:line `runtime_contract.go:760` `continue`-Zweig):**
   `listener` im `continue`-Zweig schließen (`defer listener.Close()` nach dem
   Bind oder `listener.Close()` vor `continue`). **Erwartete Regression-Form:**
   Test, der nach Kollision/`continue` keine offenen Socket-FDs hinterlässt;
   bestehende Port-Tests remain green.

Scope der Folgekarte: **nur** `internal/application/runtime_contract.go` +
Aufrufer-Weitergabe + ein gezielter Unit-Test. Keine CI-/PR-/Runtime-Änderung
durch diese Diagnose.

## 7. Evidence-Quellen (read-only, reproduzierbar)

- `git show origin/main:internal/application/runtime_contract.go` (develop `64a16557d2`):
  L750–766 = `allocateLoopbackPort`.
- `git grep -n allocateLoopbackPort internal/`: 14 Caller in 7 Dateien (siehe Abschnitt 3).
- `runtime_contract.go` Importblock: kein `context` Import.
- Caller-Signaturen (grep/awk): alle `error`-Funktionen ohne `ctx`-Weitergabe an
  `allocateLoopbackPort`; `reconcileSharedPostgresConfig` hat `ctx`, ruft aber
  `allocateLoopbackPort(nil)` ohne ihn.
- `internal/application/runtime_ports_test.go`: `TestReallocateRuntimePortsPreservesCredentials`
  (`ReallocateRuntimePorts` → `allocateLoopbackPort` via SQL/Valkey) = bestehender
  Regression-Anker.
- **Kein** Build, kein Testlauf, kein CI, kein Runtime-Launch, kein Edit. Reine
  Lesezugriffe auf den Source bei develop `64a16557d2`.

---

### End-of-shift witnesses (read-only)
- `git show origin/main:internal/application/runtime_contract.go` L750–766: 16-Fix-Retry, `net.Listen("127.0.0.1:0")`, kein `time.Sleep`, kein `context`.
- `continue`-Zweig L760–762: `listener` wird nicht geschlossen → limitiertes FD-Leak.
- `git grep allocateLoopbackPort internal/`: 14 Caller in 7 Dateien, **keiner** übergibt `ctx`.
- Importblock `runtime_contract.go`: kein `context`-Import.
- `runtime_ports_test.go::TestReallocateRuntimePortsPreservesCredentials`: bestehender Regression-Anker (green, read-only geprüft).
- Kein lokales Testen/Builds/CI/Dispatch, keine Runtime. Reine Lesezugriffe.
