# w493-0428-295-pinguards — read-only runtime prerequisite diagnosis

**Card:** 0428-295 · `t-20261125-hunt33-runtime-pin-guards` (H-V33)
**Lane:** `w493-0428-295-pinguards` (owner on published plan: `w493-0428-295-pinguards`, status `active`)
**Scope:** read-only. No edits, no tests, no Hosted CI, no workflow dispatch, no PR actions.
**Candidate (current develop head, read-only):** `96f18baafd6cf25705a6c6c13324ca5de06324a9`
**Plan main head:** `ee9ab224965cc1b67c7b47c09ad8f39019b67b06`
**Evidence UTC:** 2026-12-01T03:1x UTC

## Method (read-only)

`git ls-remote baseharbor origin/develop`, `git show baseharbor/main:<path>` and
`git grep` against the immutable `baseharbor/main` tree only. No checkout, no write-set.
The card path `tasks/t-20261125-hunt33-runtime-pin-guards.md` lives in the **plan** repo
(`origin/main`), not in `baseharbor`; the product workflows live in `baseharbor/main`.

## Runtime prerequisites and exact source

### 1. docker + docker-compose (Docker engine path)

- **Runner:** all Docker gates run on `ubuntu-latest` (GitHub-hosted, **Docker is preinstalled**).
  - `docker-runtime-acceptance.yml` job `Native single-default · Docker` / `Native Keycloak+SQL` → `runs-on: ubuntu-latest` (see file head, `runs-on: ubuntu-latest`).
  - `pre-release.yml` static/runtime matrix → `ubuntu-latest`.
- **Guard on missing binary:** **installed (not pinned), and the rootless install IS a guard.**
  The shared helper `scripts/ci-core-rootless-runtime.sh` installs Docker **conditionally**:
  ```
  if ! command -v dockerd-rootless-setuptool.sh >/dev/null; then
      ...sudo apt-get update; sudo apt-get install -y "docker-ce-rootless-extras=$extras_version"
  fi
  command -v dockerd-rootless-setuptool.sh
  ```
  (install line inside the `docker)` case). The bare `command -v` check after install gives a
  non-zero exit under `set -euo pipefail` if Docker is still missing → the step fails loudly.
  **This is the only hard Docker presence guard.** It runs from `ci-core-rootless-runtime.sh`,
  which is invoked by every Docker gate:
  - `docker-runtime-acceptance.yml` lines `Prepare verified rootless Docker` → `bash scripts/ci-core-rootless-runtime.sh`
  - `runtime-broker.yml` → `Prepare verified rootless runtime`
  - `runtime-s3-acceptance.yml` → `Prepare verified rootless runtime`
  - `pre-release-runtime-suite.yml` → `Prepare verified rootless runtime` (the `static` runtime is excluded via `inputs.runtime != 'static'`)
- **Version pin:** **NOT pinned.** `docker-ce-rootless-extras` is resolved via `apt-cache madison`
  to the version matching the currently-running `docker version --format '{{.Server.Version}}'`
  — i.e. repository-derived / runner-version-derived, not a fixed version. `docker` CLI itself is
  the Ubuntu/preinstalled package.
- **Compose:** **image/repository-derived (compose plugin).** No `docker compose` version pin.
  Compose is invoked implicitly by the acceptance scripts (e.g. the acceptance entry point) and
  by `ci-runtime-reset.sh` label selectors; there is **no explicit `docker compose` prerequisite
  guard** — compose is assumed present with the Docker engine on `ubuntu-latest`.
- **Fail-clearly when absent:** **partially.** The `command -v dockerd-rootless-setuptool.sh` check
  makes a fully-missing engine fail fast; a present-but-too-old engine is only caught later at
  build/inspect time (no explicit minimum-version gate).

### 2. podman (Podman/Quadlet path)

- **Runner:** `ubuntu-26.04` (pinned runner label via `runs-on: ubuntu-26.04` in the Podman jobs of
  `podman-acceptance.yml` and in `pre-release.yml` Podman matrix, `ci.yml` podman matrix,
  `runtime-broker.yml` Podman job, `targeted-integration.yml` podman matrix, etc.).
- **Guard on missing binary:** **installed by shared helper.** `scripts/ci-core-rootless-runtime.sh`
  podman case:
  ```
  podman)
    sudo apt-get install -y podman
    ...
  ```
  (install line = `sudo apt-get install -y podman`). This is a **hard guard**: on a runner without
  podman the `apt-get install -y podman` step fails loudly under `set -euo pipefail`.
  Invoked by: `podman-acceptance.yml`, `pre-release.yml` (Podman matrix), `ci.yml` podman matrix,
  `mcp-lifecycle-acceptance.yml`, `observability-acceptance.yml`, `nextjs-greenfield-e2e.yml`,
  `targeted-demo-acceptance.yml`, `targeted-integration.yml`, `runtime-broker.yml` (podman gate).
- **Version pin:** **NOT pinned.** `apt-get install -y podman` pulls whatever `ubuntu-26.04` ships.
- **Quadlet presence guard:** the strongest podman-specific guard. `pre-release.yml` (Podman matrix)
  step `Verify Quadlet runtime` runs:
  ```
  for candidate in "$(command -v podman-system-generator)" "/usr/lib/systemd/system-generators/podman-system-generator" "/usr/libexec/podman/quadlet"; do
      if [ -n "$candidate" ] && [ -x "$candidate" ]; then generator="$candidate"; break; fi
  done
  test -n "$generator"
  ```
  and then renders a quadlet unit dry-run with `generator --user --dryrun`. `test -n "$generator"`
  fails loudly if **neither** the systemd generator **nor** `quadlet` exists → this is the explicit
  Quadlet prerequisite guard for the Podman atomic gates.
- **Compose:** **forbidden by design, not guarded as a prerequisite.**
  `pre-release.yml` step `No podman-compose` writes a stub
  `$RUNNER_TEMP/baseharbor-no-compose` and exports `PODMAN_COMPOSE_PROVIDER=…`, so any
  `podman compose` call exits `97` → the design explicitly rejects compose in Podman acceptance.
- **Fail-clearly when absent:** **yes, well.** Missing binary → apt install fails; missing Quadlet
  generator/`quadlet` binary → `test -n "$generator"` fails; missing `podman-system-generator`
  alone → the loop falls back and still fails at render time.

### 3. shared helpers (both paths)

- `scripts/ci-core-rootless-runtime.sh` — single source of truth for engine presence. docker case
  = conditional install + `command -v` guard; podman case = `sudo apt-get install -y podman`.
- `scripts/ci-runtime-reset.sh` — selects resources by label; no engine presence guard, but it is
  defensive: `if ! command -v "$engine" >/dev/null 2>&1; then log "engine not installed; nothing to reset"; exit 0; fi`. It does **not** fail on a missing engine — it no-ops. So a missing engine in a reset step is silent (the failure happens earlier, in `ci-core-rootless-runtime.sh`).
- `scripts/ci-install-oras.sh` — pins a **specific `oras` release** (downloaded, checksummed,
  `install -D -m 0755 … "$HOME/.local/bin/oras"`; `oras version` verifies). This is the one pinned
  prerequisite (ORAS), not the container engine.

## Classification summary

| Prerequisite | Runner / install | Guard on absence | Pinned? | Verdict |
|---|---|---|---|---|
| docker engine | `ubuntu-latest` (preinstalled) + conditional `apt-get install docker-ce-rootless-extras` | `command -v dockerd-rootless-setuptool.sh` (hard fail) | no (version engine-derived) | **installed / guarded; version image-derived** |
| docker compose | assumed with engine on `ubuntu-latest` | none explicit (compose plugin assumed) | no | **image-assumed / guarded only via engine** |
| podman | `ubuntu-26.04` + `sudo apt-get install -y podman` | hard (apt under `set -e`) | no (apt-derived) | **installed / guarded; not pinned** |
| podman quadlet | shipped on `ubuntu-26.04` | `test -n "$generator"` + dry-run render | n/a | **guarded (Quadlet presence explicit)** |
| podman compose | forbidden via `PODMAN_COMPOSE_PROVIDER` stub | exit 97 on use | n/a | **forbidden by design** |
| ORAS | pinned specific release | `oras version` | **yes** | **installed / pinned** |

## Finding

- **docker + compose are preinstalled on `ubuntu-latest` and only loosely guarded.** Docker engine
  presence is checked (fail-fast via `command -v dockerd-rootless-setuptool.sh`), but there is no
  minimum-version gate and **no explicit `docker compose` prerequisite** — compose is assumed
  present with the engine on `ubuntu-latest`. Versions are repository/runner-derived, not pinned.
- **podman is the better-guarded path.** Engine install is a hard `apt-get` guard, and the
  **Quadlet generator/`quadlet` presence is explicitly verified** in the Podman atomic gates
  (`test -n "$generator"`), which is the closest thing to an explicit runtime-prerequisite guard
  in the whole matrix. Compose is intentionally forbidden.
- **Overall:** podman prerequisites are made explicit (Quadlet guard present); **docker/compose
  prerequisites are image/repository-derived, not pinned and not explicitly guarded as compose**.
  Both engines are otherwise present because the install helper is called by every gate, so a
  fully-missing binary fails loudly — only the *version* and the *compose* assumption are unguarded.

## One minimal Owner-facing recommendation (workflow scope; no product change, no CI run)

Make the prerequisites **explicit and fail-fast** in the Docker gate's `Prepare verified rootless
Docker` step (or `ci-core-rootless-runtime.sh` docker case) by adding, right after the existing
`command -v dockerd-rootless-setuptool.sh` check, an explicit compose presence check:

```bash
command -v docker-compose-plugin >/dev/null 2>&1 || { echo "::error::docker compose plugin not installed" >&2; exit 1; }
docker compose version | grep -Eq '^docker compose version v?[0-9]' || { echo "::error::docker compose version unrecognised" >&2; exit 1; }
```

and, symmetrically for the podman path, pin neither version (keep as-is) but keep the Quadlet
guard. Document the runner-image prerequisites (Docker/compose plugin on `ubuntu-latest`,
podman+quadlet on `ubuntu-26.04`) as a comment in `ci-core-rootless-runtime.sh`. This is a
read-only diagnosis; the edit stays in Owner-controlled `.github/**` scope and is **not** executed.

## Handoff

Read-only current-source runner-prerequisite audit for Docker, Compose and Podman across the
runtime CI matrix. No workflow edits, no tests, no Hosted CI, no PR actions. Candidate (read-only
develop head): `96f18baafd6cf25705a6c6c13324ca5de06324a9`. Outstanding: the explicit docker/compose
presence guard above is a finding for Owner workflow scope (no implementation).
