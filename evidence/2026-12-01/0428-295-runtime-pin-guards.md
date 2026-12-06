# Runtime Pin Guards Diagnose

**Karte:** MCP-225 / 0428-295  
**Repository:** mcpdev80/baseharbor  
**Branch:** develop  
**Source SHA:** `5e792d18ff8740057a1c92dca169177f593799ed`  
**Diagnose:** Read-only, 2026-12-01

---

## Zusammenfassung

Die aktuellen CI/runtime-Workflows machen ihre Docker-, Compose- und Podman-Voraussetzungen **nicht explizit** und scheitern **nicht klar**, wenn ein Binary fehlt. Alle relevanten Binaries werden als vorkonfiguriert in den Runner-Images angenommen oder implizit durch Helper-Skripte installiert, ohne explizite Präsenz- oder Versionsprüfungen vor der ersten Verwendung.

**Hauptbefund:** Docker Compose wird in mehreren Workflows ohne explizite Präsenzprüfung oder Versions-Pinning verwendet. Die Installation erfolgt implizit über die Runner-Images oder Helper-Skripte.

---

## 1. Runner-Image-Usage

### 1.1 Runner-Image-Verteilung

| Runner-Image | Verwendungen | Annahme |
|--------------|--------------|---------|
| `ubuntu-latest` | 79 Jobs | Docker Engine + CLI + Compose vorkonfiguriert |
| `ubuntu-26.04` | 12 Jobs | Podman vorkonfiguriert (Image-Standard) |
| `ubuntu-24.04` | 3 Jobs | Spezialisiert für Docker Runtime Acceptance |

**Evidence:**
- `.github/workflows/*.yml` - 126 `runs-on:` Deklarationen insgesamt
- `ubuntu-latest`: 79 Verwendungen (GitHub-hosted, Docker pre-installed)
- `ubuntu-26.04`: 12 Verwendungen (Podman-basiert, explizit für Quadlet-Acceptance)
- `ubuntu-24.04`: 3 Verwendungen in `docker-runtime-acceptance.yml` und `host-trust-owned-e2e.yml`

---

## 2. Docker-Binary-Verwendung

### 2.1 Workflows mit direkter Docker-CLI-Nutzung

**Betroffene Dateien:**
- `.github/workflows/ci.yml`
- `.github/workflows/docker-runtime-acceptance.yml`
- `.github/workflows/mcp-lifecycle-acceptance.yml`
- `.github/workflows/nextjs-greenfield-e2e.yml`
- `.github/workflows/observability-acceptance.yml`
- `.github/workflows/podman-acceptance.yml`
- `.github/workflows/pre-release-runtime-suite.yml`
- `.github/workflows/pre-release.yml`
- `.github/workflows/release.yml`
- `.github/workflows/runtime-broker.yml`
- `.github/workflows/runtime-image.yml`
- `.github/workflows/runtime-s3-acceptance.yml`
- `.github/workflows/targeted-demo-acceptance.yml`
- `.github/workflows/targeted-integration.yml`

### 2.2 Installations-Guards für Docker

**Gefundene Präsenzprüfung:**

```bash
# scripts/ci-core-rootless-runtime.sh:25
if ! command -v dockerd-rootless-setuptool.sh >/dev/null; then
  # Installation nur, wenn Rootless-Setup-Tool fehlt
  docker_engine_version="$(docker version --format '{{.Server.Version}}')"
  # ... Docker Rootless Extras Installation ...
fi
```

**Bewertung:**
- **Docker Engine/CLI:** Keine explizite Präsenzprüfung. Annahme: `ubuntu-latest` enthält Docker.
- **Docker Rootless Extras:** Bedingte Installation in `scripts/ci-core-rootless-runtime.sh` (Zeile 25-39), aber nur wenn `dockerd-rootless-setuptool.sh` fehlt.
- **Versions-Pinning:** Keine explizite Version. Verlässt sich auf Image-Standard oder Repository-Installation ohne Pinning.

---

## 3. Docker Compose Verwendungen

### 3.1 Direkte `docker compose` Aufrufe

| Workflow | Zeile | Verwendung | Guard |
|----------|-------|------------|-------|
| `ci.yml` | 476 | `docker compose --file ... config --quiet` | **KEINER** |
| `nextjs-greenfield-e2e.yml` | 48, 51, 56, 57 | `docker compose down/up/ps` | **KEINER** |
| `runtime-broker.yml` | 317, 442 | `docker compose --file ... down -v` | **KEINER** |
| `runtime-s3-acceptance.yml` | 196 | `docker compose --file ... exec` | **KEINER** |

**Evidence:**
```bash
# .github/workflows/ci.yml:476
docker compose --file internal/runtime/assets/compose.yaml --env-file /tmp/baseharbor-runtime.env config --quiet
```

### 3.2 Explizite Compose-Versionsprüfung

**Einziges Vorkommen:**
```bash
# scripts/validate-v048-live.sh:17
docker compose version >/dev/null
```

**Bewertung:**
- **Docker Compose Präsenzprüfung:** **FEHLT** in allen Workflows.
- **Docker Compose Versions-Pinning:** **FEHLT**.
- **Installation:** Implizit durch `ubuntu-latest` Image (Compose v2 als `docker compose` Plugin).
- **Fail-Mode:** Unklar. Bei fehlendem Binary: `command not found` ohne kontextuelle Diagnose.

---

## 4. Podman-Binary-Verwendung

### 4.1 Workflows mit Podman-Nutzung

**Betroffene Dateien:**
- `.github/workflows/ci.yml` (Podman HA-Jobs)
- `.github/workflows/mcp-lifecycle-acceptance.yml`
- `.github/workflows/nextjs-greenfield-e2e.yml`
- `.github/workflows/observability-acceptance.yml`
- `.github/workflows/podman-acceptance.yml`
- `.github/workflows/pre-release-runtime-suite.yml`
- `.github/workflows/pre-release.yml`
- `.github/workflows/runtime-broker.yml`
- `.github/workflows/targeted-demo-acceptance.yml`
- `.github/workflows/targeted-integration.yml`

### 4.2 Podman-Installation

**Explizite Installation in Helper-Skript:**
```bash
# scripts/ci-core-rootless-runtime.sh:64
podman)
  sudo apt-get install -y podman
  # ...
```

**Bewertung:**
- **Podman Präsenzprüfung:** **KEINE** vor der Installation in `scripts/ci-core-rootless-runtime.sh`.
- **Installation:** Explizit in Helper-Skript für Rootless-Runtime (Zeile 64).
- **Versions-Pinning:** **FEHLT**. Verwendet Repository-Standard-Version.
- **Runner-Image-Annahme:** `ubuntu-26.04` enthält Podman vorinstalliert, aber Helper-Skript installiert es erneut explizit.
- **Fail-Mode:** Bei fehlgeschlagener Installation: `apt-get` Fehler ohne kontextuelle Diagnose.

---

## 5. Helper-Skript-Analyse: `scripts/ci-core-rootless-runtime.sh`

### 5.1 Skript-Übersicht

Das Skript wird von allen Haupt-Workflows referenziert:
- `ci.yml` (validate Job, targeted_ha_docker/podman)
- `podman-acceptance.yml` (alle Jobs)
- `docker-runtime-acceptance.yml`
- `pre-release-runtime-suite.yml`
- `pre-release.yml`

### 5.2 Docker-Installation (Zeilen 25-39)

```bash
if ! command -v dockerd-rootless-setuptool.sh >/dev/null; then
  docker_engine_version="$(docker version --format '{{.Server.Version}}')"
  # ... Repository-Setup und Installation von docker-ce-rootless-extras ...
  sudo apt-get install -y "docker-ce-rootless-extras=$extras_version"
fi
```

**Bewertung:**
- **Prüfung:** Auf `dockerd-rootless-setuptool.sh` (Rootless-spezifisches Tool), NICHT auf Docker-CLI selbst.
- **Installation:** Rootless Extras nur, wenn Setup-Tool fehlt.
- **Versions-Pinning:** Verwendet `$extras_version` aus `apt-cache madison`, aber keine explizite Versionsanforderung.

### 5.3 Podman-Installation (Zeile 64)

```bash
podman)
  sudo apt-get install -y podman
  # ...
```

**Bewertung:**
- **Prüfung:** **KEINE** vor der Installation.
- **Installation:** Unbedingte Installation ohne Präsenzprüfung.
- **Versions-Pinning:** **FEHLT**.

---

## 6. Gefehlerte Präsenzprüfungen

### 6.1 Fehlende explizite Präsenzprüfungen

| Runtime | Präsenzprüfung | Versionsprüfung | Fehlermeldung |
|---------|----------------|-----------------|---------------|
| **Docker CLI** | ❌ FEHLT | ❌ FEHLT | ❌ Generisch |
| **Docker Engine** | ❌ FEHLT | ⚠️ Implizit (Server.Version) | ❌ Generisch |
| **Docker Compose** | ❌ FEHLT | ❌ FEHLT | ❌ Generisch |
| **Podman** | ❌ FEHLT | ❌ FEHLT | ❌ Generisch |
| **Docker Rootless Setup** | ✅ `command -v dockerd-rootless-setuptool.sh` | ❌ Implizit | ⚠️ Teilweise |

### 6.2 Konkrete Beispiele ohne Guard

**Beispiel 1: CI Compose Model Validation**
```yaml
# .github/workflows/ci.yml:466-476
- name: Validate Compose model
  id: compose_model
  shell: bash
  run: |
    cat > /tmp/baseharbor-runtime.env <<'EOF'
    # ... env vars ...
    EOF
    docker compose --file internal/runtime/assets/compose.yaml --env-file /tmp/baseharbor-runtime.env config --quiet
```
**Problem:** Keine Prüfung, ob `docker compose` verfügbar ist.

**Beispiel 2: Podman Installation ohne Guard**
```bash
# scripts/ci-core-rootless-runtime.sh:64
sudo apt-get install -y podman
```
**Problem:** Keine Prüfung, ob Podman bereits installiert ist oder ob apt-get verfügbar ist.

---

## 7. Owner-facing Empfehlung

### Minimal-Inkorporierung: Explizite Präsenz-Guards

**Empfehlung:** Eine zentrale Präsenzprüfung für alle drei Binaries (docker, docker compose, podman) in `scripts/ci-core-rootless-runtime.sh` am Anfang des Skripts, bevor Irrelevantes passiert.

**Vorschlag:**
```bash
# scripts/ci-core-rootless-runtime.sh (nach Zeile 2, vor Zeile 3)
# Runtime prerequisite check - fail fast with clear diagnostic
for cmd in docker podman; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    echo "ERROR: Required runtime binary '$cmd' not found in PATH" >&2
    echo "Runtime: $runtime" >&2
    echo "Runner: $(uname -a)" >&2
    echo "Please ensure the runner image provides $cmd or install it manually." >&2
    exit 1
  fi
done

# Docker Compose Plugin check (only if Docker is present and runtime is docker)
if [[ "$runtime" == "docker" ]] && ! docker compose version >/dev/null 2>&1; then
  echo "ERROR: Docker Compose plugin not available" >&2
  echo "Ensure Docker Compose v2 is installed as a Docker CLI plugin." >&2
  exit 1
fi
```

**Begründung:**
1. **Fail-Fast:** Bricht ab, bevor Zeit in aufwendige Installation oder Konfiguration investiert wird.
2. **Klare Diagnose:** Explizite Fehlermeldung mit Kontext (Runtime, Runner-Info).
3. **Zentrale Stelle:** Eine Prüfung für alle Workflows, die das Helper-Skript verwenden.
4. **Minimaler Aufwand:** ~15 Zeilen Code, keine Abhängigkeiten.

**Alternative (falls Owner keine Workflow-Änderungen autorisiert):**
- Dokumentation in `docs/` oder `README.md`: "Runner-Anforderungen: Docker/Compose/Podman müssen im Runner-Image verfügbar sein."
- Aber: Keine technische Absicherung, nur Doku.

---

## 8. Scope-Grenzen

### 8.1 Was diese Diagnose NICHT abdeckt

- **Keine CI-Ausführung:** Nur statische Code-Analyse.
- **Keine Implementierung:** Keine Workflow- oder Skript-Änderungen.
- **Keine Tests:** Nur Diagnose, keine Verifikation.
- **Keine Produkt-Code-Änderungen:** Nur `.github/**` und `scripts/**` analysiert.

### 8.2 Was der Owner entscheiden muss

1. **Sollen explizite Präsenz-Guards eingeführt werden?** (Owner-Scope: `.github/**` und `scripts/**`)
2. **Soll Versions-Pinning für Docker/Compose/Podman erfolgen?** (Komplexität: hoch, Wartbarkeit: mittel)
3. **Soll die Runner-Image-Dokumentation erweitert werden?** (Doku-Scope: `docs/`, `README.md`)

---

## 9. Evidence-Zusammenfassung

| Kategorie | Datei | Zeile | Befund |
|-----------|-------|-------|--------|
| Docker Compose ohne Guard | `.github/workflows/ci.yml` | 476 | Direkte Verwendung ohne Präsenzprüfung |
| Podman Installation ohne Guard | `scripts/ci-core-rootless-runtime.sh` | 64 | Unbedingte Installation ohne Prüfung |
| Docker Rootless Setup | `scripts/ci-core-rootless-runtime.sh` | 25 | Präsenzprüfung nur für Rootless-Tool |
| Runner-Image-Annahme | `.github/workflows/*.yml` | divers | 79 Jobs mit `ubuntu-latest` (Docker angenommen) |
| Explizite Versionsprüfung | `scripts/validate-v048-live.sh` | 17 | Einzelnes Vorkommen, nicht in CI-Workflows |

---

## 10. Referenzen

- **Plankarte:** `tasks/t-20261125-hunt33-runtime-pin-guards.md`
- **Frühere Evidence:** `evidence/2026-11-30/0428-295-runtime-prerequisites.md`
- **Workflow-Dateien:** `.github/workflows/*.yml`
- **Helper-Skripte:** `scripts/ci-core-rootless-runtime.sh`, `scripts/ci-runtime-reset.sh`

---

**Diagnose erstellt:** 2026-12-01  
**Source SHA:** `5e792d18ff8740057a1c92dca169177f593799ed`  
**Status:** Read-only Diagnose abgeschlossen. Keine Implementierung autorisiert.