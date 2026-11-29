# 0428-297 Owner-scope finding: pin setup-node references

## Disposition

The evidence-only task is complete. The three tag-based `actions/setup-node@v6` references in the release workflow were independently confirmed against the current `origin/develop` commit. No product or workflow files were changed. The workflow edit remains Owner-owned.

## Source census

- Verified `origin/develop`: `6944e8761af6f07b801f55e39bb9a5409226c10b`.
- `git grep -n 'actions/setup-node' origin/develop -- '.github/workflows'` returns exactly three matches, all in `.github/workflows/pre-release.yml`:
  - line 1503, `integration_remote_target_docker`
  - line 1720, `integration_remote_target_podman`
  - line 1937, `integration_live_console`
- Each currently uses `actions/setup-node@v6` with `node-version: 24.14.0`.

## Verified pin recommendation

Recommend replacing those three references with full commit SHA `249970729cb0ef3589644e2896645e5dc5ba9c38` and an optional `v6.5.0` comment. `git ls-remote` and GitHub API both confirm that refs `v6` and `v6.5.0` resolve to that commit.

## Scope and checks

This card requested an Owner-scope finding only. The lane made no `.github/**` or product changes, and no product Hosted-CI run was required. Hosted Plan validation for the closeout PR is the applicable publication check.

## Provenance

Worker evidence: `workers/evidence/w416-0428-297-shapinfinding/akte.md`.
SHA-256: `1c238ed167b3439e6df91cdfcb9da36d69c4c2c9f0dcc61ba8316022fbfa371a`.
