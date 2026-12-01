# Handoff 298 — Action-Pins-Inventar (read-only refresh)

- Lane: w497-0428-298-actionpins
- Karte: 0428-298 — t-20261125-hunt33-action-pins-audit (H-V33)
- Plan-Commit (GO): 20a657de60938a5ac8769e5b88232922e5e25d3a · 0428-298 active/owner=w497-0428-298-actionpins
- Disposition: Worker w497 · read-only Refresh-Messung auf live develop
- Modus: read-only, KEIN Write-Set, KEIN Checkout/Worktree-Wechsel am Produkt-Klon. Nur `gh api` + `git ls-remote` + `git --no-pager show 96f18baafd:<pfad>` (Blob-Zugriff) aus dem Plan-Klon.
- Zeit (UTC): 2026-12-01 ~03:40

## 1. Messener develop-SHA (Invariante-Zuge)

`96f18baafd6cf25705a6c6c13324ca5de06324a9` (live develop, via `gh api repos/mcpdev80/baseharbor/branches/develop`)
Plan main-Zeuge: `20a657de60938a5ac8769e5b88232922e5e25d3a`.
Produkt-Remote: https://github.com/mcpdev80/baseharbor.git

## 2. Grundlage

20 getrackte Workflows unter `.github/workflows/` (flach, keine Unterordner).
Alle `uses:` (beide Formen `- uses:` und `uses:`) über `git --no-pager show 96f18baafd:.github/workflows/<wf>.yml` line-exakt extrahiert: **265 Referenzen total**.

| Typ | Anzahl |
| --- | --- |
| external full-SHA (immutable) | 248 |
| external tag/version (mutable) | 7 |
| external Branch | 0 |
| external unknown-ref-type | 0 |
| intern `./.github/workflows/*` | 10 |
| **Gesamt** | **265** |

Alle 248 external refs sind 40-stellige full-SHA → immutable. **KEINE Branch-Refs, KEINE unknown-refs.**

## 3. Mutabel-Referenzen — Audit-Kern (7)

Alle 7 sind **mutable Version-Tags** (Tag-Ref, keine 40-char-SHA, verschiebbar). Keine Branches, keine UNKNOWN.

| Datei | Zeile | Action | Ref | API-Nachweis |
| --- | --- | --- | --- | --- |
| artifact-gc.yml | 25 | actions/checkout | **v4** | Tag, verschiebbar |
| artifact-gc.yml | 28 | actions/setup-python | **v5** | Tag, verschiebbar |
| pre-release.yml | 1613 | actions/setup-node | **v6** | Tag, verschiebbar |
| pre-release.yml | 1830 | actions/setup-node | **v6** | Tag, verschiebbar |
| pre-release.yml | 2047 | actions/setup-node | **v6** | Tag, verschiebbar |
| targeted-integration.yml | 178 | actions/checkout | **v7.0.1** | `gh api tags/v7.0.1` → 200, resolves to commit SHA |
| targeted-integration.yml | 182 | actions/setup-go | **v7** | `gh api tags/v7` → 200 (kein Branch), resolves to commit SHA |

### Korrektion ggü. Vorlauf (w462)

Der Vorlauf (2026-11-30, develop `59205b274…`) klassifizierte die zwei `targeted-integration.yml`-Refs (`v7.0.1`/`v7`) als **namespaced Tags** `checkout-actions/v7`/`setup-go-actions/v7` (API-`git/ref/tags/...`). Diese Namenskennung ist mit diesem Refresh **widerlegt**: die Tags existieren hier als **Top-Level-Tags** `v7.0.1` und `v7` (via `gh api …/tags?per_page=100` sichtbar), z. B.:

- `actions/checkout` → `v7.0.1`, `v7.0.0`, `v7` (Top-Level)
- `actions/setup-go` → `v7.1.0`, `v7.0.0`, `v7` (Top-Level)
- `gh api repos/actions/checkout/git/ref/tags/v7.0.1` → 200, `object.sha = 3d3c42e5aac5ba805825da76410c181273ba90b1`
- `gh api repos/actions/checkout/git/ref/tags/v7` → 200, `object.sha = 3d3c42e5aac5ba805825da76410c181273ba90b1`, `object.type = commit`
- `gh api repos/actions/checkout/refs/heads/v7` → kein Branch (404) → also Tag.

Befund: Die `# v7.0.1`/`# v7`-Kommentare in `ci.yml`/`targeted-integration.yml` sind reine Annotationen; der eigentliche `@`-Ref ist durchgehend ein 40-char-SHA. Nur die 7 Zeilen oben tragen einen echten Tag-Ref.

### Wichtig: aktueller Auflösungs-Wert

Die Tags `v7`/`v7.0.1` zeigen **aktuell** auf dieselbe SHA `3d3c42e5…`, die auch als immutable Pin `actions/checkout@3d3c42e5…` überall sonst verwendet wird. Das ändert **nichts** an der Klassifikation: `@v7.0.1`/`@v7` sind trotz gleichem Zielwert **mutable Tags** (können umgepint werden), `@3d3c42e5…` ist eine immutable SHA. Kein Policy-Update — nur Bestand + Klassifikation.

## 4. Eigene Workflows (intern, 10)

`.github/workflows/` untereinander — keine Fremd-Pins, kein Audit-Bedarf:
- ci.yml:653 → pre-release.yml, ci.yml:1687 → pre-release-runtime-suite.yml, ci.yml:1707 → targeted-integration.yml
- pre-release.yml:781/810/840/890/920 → pre-release-runtime-suite.yml
- targeted-demo-acceptance.yml:192 → pre-release-runtime-suite.yml, :204 → pre-release.yml

## 5. Owner-/Referrer-Analyse

- Owner `actions` (SHA + 5 Version-Tags), `docker` (SHA: setup-qemu/build-push/login/metadata/setup-buildx), `goreleaser`, `renovatebot`, `attest` — alles Standard-Owner, keine fremden/unkannten.
- Alle non-`actions` Pins (`docker/*`, `goreleaser/goreleaser-action`, `renovatebot/github-action`, `actions/attest`) als full-SHA → immutable.

## 6. Zusammenfassung

- Total `uses:` 265 · immutable full-SHA 248 · mutable 7 (alle Version-Tags, Owner `actions`) · intern 10 · Branch/unknown 0.
- Mutationen: 5 `vX`-Tags (`checkout@v4`, `setup-python@v5`, 3× `setup-node@v6`) + 2 in `targeted-integration.yml` (`checkout@v7.0.1`, `setup-go@v7`).
- **KEINE Bewertung/Aenderung der Policy** — only Bestand + Klassifikation.
- Gegen Vorlauf: 265/248/7/10 stabil (identische Zahlen auf neuem develop), aber die `v7`/`v7.0.1`-Klassifikation korrigiert von „namespaced" auf „Top-Level-Version-Tags" belegt.

## 7. Priorisierte Empfehlung (NUR Empfehlung — keine Implementierung)

1. **`targeted-integration.yml:178/182`** (`checkout@v7.0.1`, `setup-go@v7`): höchste Priorität. Die `#`-Kommentare suggerieren Labels, tatsächlich sind es mutable Top-Level-Tags — irreführend für Reviewende. Umstellen auf die full-SHA-Pin `3d3c42e5…` (checkout) bzw. `setup-go` full-SHA. Owner-Scope (Workflow-Edit).
2. **`pre-release.yml:1613/1830/2047`** (`setup-node@v6`): 3 Instanzen, taggebunden. Pin auf full-SHA. Owner-Scope.
3. **`artifact-gc.yml:25/28`** (`checkout@v4`, `setup-python@v5`): taggebunden. Pin auf full-SHA. Owner-Scope.

Empfehlung nur als Bestand/Hartungs-Reihenfolge; KEINE Änderung an Workflow-/CI-Dateien durch diese Lane.

## 8. Invariante-/Prokoll-Zeugen

- develop-SHA: `96f18baafd6cf25705a6c6c13324ca5de06324a9` (gh api, read-only)
- Plan main: `20a657de60938a5ac8769e5b88232922e5e25d3a`
- Extrahiert: `git --no-pager show 96f18baafd:.github/workflows/*` (Blob-Zugriff aus Plan-Klon)
- Klassifikation: /tmp/classify.py
- TSV: /tmp/inventory.tsv (265 Zeilen + Header)
- API-Nachweis Tags: `gh api repos/{owner}/{action}/tags` und `…/git/ref/tags/{tag}` (read-only, 200/404)
- Handoff-Key: `w497-298-diagnose`

## 9. Scope

Read-only. Keine Workflow-/Action-Edits, keine Tests, keine CI-Reruns/Trigger, keine PR-Aktionen, kein Review/Merge, keine Plan-Änderung.
