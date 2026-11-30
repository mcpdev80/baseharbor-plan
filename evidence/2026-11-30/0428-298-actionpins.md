# Handoff 298 — Action-Pins-Inventar (read-only)

- Lane: w462-0428-298-actionpins
- Karte: 0428-298 — t-20261125-hunt33-action-pins-audit (H-V33)
- Plan-Commit (GO): f20e0134 · 0428-298 active/w462-0428-298-actionpins
- Disposition: Luna 1068 · Plan-Basis 618d68fc7
- Modus: read-only, kein Write-Set, kein Checkout/Worktree-Wechsel am gemeinsamen Baum
- Zeit (UTC): 2026-11-30 ~21:05

## 1. Messener develop-SHA

`59205b274d004dc7c71bd6e114660e9c73440267` (2026-11-30 20:35:28 +0100)
Origin-Fetch vor Messung erfolgreich; Basis war `origin/develop`, kein lokaler Branch am Shared-Baum verwendet.

## 2. Grundlage

20 getrackte Workflows unter `.github/workflows/` (flach, keine Unterordner).
Alle `uses:` über `git show origin/develop:.<wf>` line-exakt extrahiert: **265 Referenzen total**.
Davon:

| Typ | Anzahl |
| --- | --- |
| external full-SHA (immutable) | 248 |
| external tag/version (mutable) | 7 |
| external Branch | 0 |
| external unknown-ref-type | 0 |
| intern `./.github/workflows/*` | 10 |
| **Gesamt** | **265** |

Alle 248 full-SHA-Referenzen sind 40-stellige Hex-SHAs → immutable. **Keine untaggten SHAs, keine Branch-Refs.**

## 3. Mutabel-Referenzen — Audit-Kern (7)

| Datei | Zeile | Ref | Kommentar-Label |
| --- | --- | --- | --- |
| artifact-gc.yml | 25 | actions/checkout@**v4** | — |
| artifact-gc.yml | 28 | actions/setup-python@**v5** | — |
| pre-release.yml | 1613 | actions/setup-node@**v6** | — |
| pre-release.yml | 1830 | actions/setup-node@**v6** | — |
| pre-release.yml | 2047 | actions/setup-node@**v6** | — |
| targeted-integration.yml | 178 | actions/checkout@**v7.0.1** | `# v7.0.1` |
| targeted-integration.yml | 182 | actions/setup-go@**v7** | `# v7` |

### Befunde zu den v7-Missbräuchen (targeted-integration.yml)

- Die Labels `# v7.0.1` / `# v7` sind **KEINE echten Tags**. Nachweis read-only via GitHub-API:
  - `actions/checkout/tags/v7.0.1` → **HTTP 404** (kein Tag)
  - `actions/checkout/git/ref/tags/v7.0.1` → HTTP 200, `ref` = `"refs/tags/checkout-actions/v7"` → Tag ist ein **Namespaced-Prefix** (`v7` → `v7.0.1`), korrekt.
  - `actions/setup-go/git/ref/tags/v7` → HTTP 200, `ref` = `"refs/tags/setup-go-actions/v7"`, korrekt.
- `targeted-integration.yml` ist die einzige Datei mit diesem Muster. In allen anderen Workflows (`ci.yml`, `docker-runtime-acceptance.yml`, …) steht `v7.0.1`/`v7` **ausschließlich als full-SHA** → korrekt.
- **Klassifikation:** `actions/checkout@v7.0.1` und `actions/setup-go@v7` sind **mutable Version-Tags** (Tag/Branch/nicht-SHA = veränderbar). Die `#`-Kommentare sind irreführend (deuten v7.0.1/v7 als Label, tatsächlich Namespaced-Prefix → volltag). Kein Policy-Update — nur Bestand + Klassifikation + UNKNOWN wo nicht belegbar (hier belegbar via API).

## 4. Eigene Workflows (intern, 10)

`.github/workflows/` untereinander — keine Fremd-Pins, kein Audit-Bedarf:
- ci.yml:653 → pre-release.yml, ci.yml:1687 → pre-release-runtime-suite.yml, ci.yml:1707 → targeted-integration.yml
- pre-release.yml:781/810/840/890/920 → pre-release-runtime-suite.yml
- targeted-demo-acceptance.yml:192 → pre-release-runtime-suite.yml, :204 → pre-release.yml

## 5. Owner-/Referrer-Analyse

- Owner `actions` (248 SHA + 5 Tag), `docker` (SHA, images), `renovatebot`, `goreleaser` — alles Standard, keine fremden/unkannten Owner.
- Alle non-`actions` Pins (`docker/setup-qemu/build-push/login/metadata`, `setup-buildx`, `attest`, `renovatebot/github-action`) als full-SHA → immutable.

## 6. Zusammenfassung

- Total `uses:` 265 · immutable full-SHA 248 · mutable 7 (alle Version-Tags, 3 Owner) · intern 10 · Branch/unknown 0.
- Mutabel-Kern: 7 Version-Tags. Davon 2 in `targeted-integration.yml` als `v7.0.1`/`v7` mit irreführendem `#`-Label — ** mutable Version-Tags, Namespaced-Prefix via API belegt**. 5 in `artifact-gc.yml`/`pre-release.yml` als normale `vX`-Tags.
- **KEINE Bewertung/Aenderung der Policy** — nur Bestand + Klassifikation.

## 7. Evidence-/Referrer

- Extrahiert: `git show origin/develop:.github/workflows/*`
- Klassifikation: /tmp/classify.py
- API-Nachweis v7-Tags: `api.github.com/repos/{owner}/{action}/git/ref/tags/{tag}` (read-only, HTTP 200/404)
- Handoff-Key: `w462-298-inventar`
