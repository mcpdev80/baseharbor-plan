# 0428-295 — Docker, Compose and Podman prerequisites

- Task: `t-20261125-hunt33-runtime-pin-guards`
- Source: `mcpdev80/baseharbor` `develop` at `59205b274d004dc7c71bd6e114660e9c73440267`
- Method: read-only inspection of the workflow tree and directly referenced scripts; no checkout, edit, test or CI run.
- Original detailed report: coordinator handoff `evidence/handoff-2026-11-30/w468-295-rtmpins.md`.

## Findings

1. **Docker rootless path:** `scripts/ci-core-rootless-runtime.sh:26-60` checks for the rootless setup tool and installs Docker CE rootless extras if absent. The extras version is matched to the engine already available; there is no fixed engine version pin.
2. **Podman path:** `scripts/ci-core-rootless-runtime.sh:62-118` installs Podman with `apt-get install -y podman`, without a version pin. The installed version comes from the Ubuntu runner's apt sources. Quadlet is explicitly checked in `.github/workflows/podman-acceptance.yml:232-264` and `.github/workflows/pre-release-runtime-suite.yml:148-168`.
3. **Compose and image-build paths:** `.github/workflows/ci.yml:473-476`, `ci.yml:1167`, `runtime-image.yml:85`, `runtime-broker.yml:60`, and `nextjs-greenfield-e2e.yml:48-57` invoke Docker/Compose without an explicit binary preflight. Missing commands fail when invoked, but the prerequisite is not separately diagnosed or version-pinned.
4. **Compose packaging:** the Compose CLI is supplied implicitly by Docker rootless extras (`scripts/ci-core-rootless-runtime.sh:37`); it has no separate version pin.

## PO disposition

This is a diagnostic finding for Owner-controlled `.github/workflows/**` scope. Recommendation: add clear prerequisite reporting/guards and document or pin the intended runner/runtime baseline through the authorized workflow owner. This card authorizes no workflow edit, product-side change, or CI run. The report does not claim that missing binaries are silently tolerated; the unguarded invocations fail at first use.
