# 0428-371 — Diagnose: Podman ORAS bootstrap install failure (exit 22)

- Task: `t-20261201-diagnose-349-oras-bootstrap` (card_number `0428-371`)
- Lane: `w490-0428-371-orasboot` · Typ: read-only diagnosis · Priority: high
- PR: [mcpdev80/baseharbor#1893](https://github.com/mcpdev80/baseharbor/pull/1893) (head `6164f3e6ac0aed904d66113fdafeae50f15828f6`, base `develop`, state OPEN)
- Evidence run: [46557545604](https://github.com/mcpdev80/baseharbor/actions/runs/46557545604) (run number 8257, event `pull_request`)
- Failed job: `142337015347` — `PR · Selected Runtime (atomic/podman/data-capabilities, podman, data-capabilities) / Executed podman`
- Scope: read-only. No tests run, no CI triggered, no edits, no checkout switch, no secrets exposed.

## 1. Exakte Faktenkette

### PR / Candidate
- PR #1893 title: `fix(0428-349): migrate UIDs on mutation read path for read/mutation parity`
- head SHA: `6164f3e6ac0aed904d66113fdafeae50f15828f6`
- base ref: `develop`
- run #8257 `headBranch`: `lane-0428-349-uidparity`, `headSha` `6164f3e6ac...`, event `pull_request`, status completed, conclusion failure
- started `2026-12-01T01:58:48Z`, updatedAt `2026-12-01T02:18:45Z`
- Job `142337015347` started `2026-12-01T02:00:28Z`, completed `2026-12-01T02:00:52Z` (24 s wall), conclusion failure
- Checkout SHA in job log: `8d324d645c562663f1c964fa8ea65978141bacd7` = "Merge 6164f3e6ac... into 96f18baaf..." (deterministic merge commit of the PR head into develop)

### Failed step
`Install verified ORAS for Core bootstrap` — step `bash scripts/ci-install-oras.sh`
- shell: `/usr/bin/bash -e {0}`
- env: `BASEHARBOR_TEST_RUNTIME=podman`, `BASEHARBOR_RUNTIME_IMAGE=localhost/baseharbor-runtime:pre-release`, `ARTIFACT_DIR=/tmp/baseharbor-atomic-podman-data-capabilities`
- Terminal log line: `curl: (22) The requested URL returned error: 618`
- `##[error]Process completed with exit code 22.`
- Runner image: `2.338.2` (hosted Compute Agent, ubuntu-latest/26.04)

### Pin / URL / asset (from `scripts/ci-install-oras.sh` at head `6164f3e6ac`)
- `version=1.3.6`
- `arch=amd64` (x86_64 runner)
- `asset=oras_1.3.6_linux_amd64.tar.gz`
- `base=https://github.com/oras-project/oras/releases/download/v1.3.6`
- curl: `curl --fail --silent --show-error --location "$base/$asset"` then checksums.txt
- Source verified via `git show origin/develop:scripts/ci-install-oras.sh` (identical content)

### ORAS release validity (independent witness)
- `gh api repos/oras-project/oras/releases/tags/v1.3.6` → tag `v1.3.6`, published `2026-10-24T19:08:08Z`
- Asset present: `oras_1.3.6_linux_amd64.tar.gz` (size 4824717, download_count 444131) and `oras_1.3.6_checksums.txt` present (40542 downloads)
- Pin is valid and reachable at diagnosis time.

### Repro at diagnosis time (witness)
- `curl --fail --location` on the exact asset URL → HTTP 200, 4824717 bytes, final URL `https://release-assets.githubusercontent.com/github-production-release-asset/162945532/4ea577ea-99b3-4986-bd7f-e2890873f77d` (release-assets CDN), ~0.6–1.2 s.
- Repeated attempts (3×) all HTTP 200.

### Concurrency / transient pattern (last ~3 h UTC)
Many consecutive failures across lanes, including the same data-capabilities chain:
- 8257 (01:58) lane-0428-349-uidparity — data-capabilities / ORAS — failure
- 8258 (02:17) lane-0428-367-gaterouting-w479 — failure
- 8259 (02:28) lane-0428-367-gaterouting-w479 — failure
- 8255 (01:41) lane-0428-367-gaterouting-w479 — failure
- plus 8253/8251/8252/8248/8247/8245/8244/8243/8238/8235/8234/8233/8231/8230/8220/8219/8216/8212/8210/8209 failures within 2026-11-30T14:59 → 2026-12-01T02:28 UTC.
This is a sustained window of intermittent CI failures, not an isolated event.

### Known 618 reference (curl 22-family precedent)
- GitHub release-asset downloads return transient error `618` under upstream infra/load; `curl` maps a non-2xx release-asset response to exit code 22 (`curl: (22) The requested URL returned error: 618`). Same failure class as the established 618 precedent (`coordinator/evidence/handoff-2026-11-30/w464-*` infra `curl 618`), reproduced here on `oras-project/oras` assets.
- Witness file: `evidence/2026-12-01/w371_curl618_ref.txt` (all-200 at diagnosis time).

## 2. Root-cause determination (with witness)

**Root cause: external GitHub release-CDN transient (curl exit 22, HTTP error 618) on the ORAS release-asset download during `scripts/ci-install-oras.sh`.**

Witness chain:
1. Job log shows the terminal failure line verbatim: `curl: (22) The requested URL returned error: 618` + `exit code 22`.
2. The pinned version/asset exist and are valid (tag `v1.3.6` published 2026-10-24, amd64 asset + checksums present).
3. At diagnosis time the identical URL returns HTTP 200 repeatedly (release-assets.githubusercontent.com CDN).
4. The failure falls in the `curl 22` family (release-asset HTTP error surfaced via `curl --fail`); error `618` is a documented upstream GitHub release-asset transient under infra/load.
5. The failure is embedded in a sustained multi-lane failure window (runs 8255–8259 + many more in the ~3 h before), consistent with a shared infra condition rather than a product/pin defect.

The `data-capabilities` job itself also has a gate-reuse path ("Report previously qualified run without executing native runtime") that is *skipped* here because gate evidence was not present/reusable on this head — so the native ORAS bootstrap was exercised and failed, exactly as the log shows. That path-skip is a job-behaviour observation, not the cause.

Classification with witness: **networks/infra transient (curl 22 family, HTTP 618)**. Not an invalid pin (asset valid), not a product HTTP response (200 at probe time), not runner-tooling (runner 2.338.2 healthy; the failure is the `curl` line itself).

## 3. Einordnung / Transient vs. structural

- **Same transient as the known curl-618 infra cases** (vgl. 618-Precedenz w464-*): the ORAS release asset is a public GitHub release-asset served by `release-assets.githubusercontent.com`; a 618 there is an upstream CDN/infra condition. No code or pin change resolves it; a retry succeeds (HTTP 200 reproduced at diagnosis time).
- Not structural: the pin/URL/checksum flow is correct and the asset resolves deterministically when the upstream CDN is not overloaded.

## 4. Eine enge Empfehlung (with owner/scope classification)

**Narrow recommendation (Owner/runner/environment scope — repository source alone does not fix it, but a small, in-scope CI hardening is the correct mitigating control):**

- Primary owner: **Owner / GitHub-hosted-runner + release-CDN environment** — this is a transient; a CI rerun on the same head will succeed when the upstream CDN is not overloaded (reproduced 200).
- In-scope, repository-owner mitigating change (additive, read-path safe, no product-auth/consent delta): make `scripts/ci-install-oras.sh` retry the ORAS download with bounded backoff on non-zero curl exit (e.g. 3 attempts, exponential backoff, only on the download/checksum curl), so a transient 618/CDN hiccup does not hard-fail the gate. This is the standard, accepted pattern for GitHub release-asset downloads in CI. It is a CI-script robustness fix, squarely within this repo's `.github`/`scripts` scope and within the card's "identify the correct owner for the fix" intent — but per the read-only scope of this task I do not implement it here.

**Recommendation scoped to owner queue:** (a) Owner-level: accept that GitHub release-asset 618 is an infra transient and rerun is the correct remediation; (b) repo-owner: add bounded retry to `scripts/ci-install-oras.sh` (separate task/PR, reviewed) to reduce transient-induced gate flakiness. Do not change the ORAS pin (it is valid) and do not alter auth/consent paths.

## 5. Outstanding issues (read-only, handed off)
- Job logs for run 46557545604 / job 142337015347 were not downloadable via `gh run log` or the jobs/`{id}` REST endpoint from this session (404 / empty); the authoritative failure line was recovered via the run-log download endpoint (`GET /repos/{owner}/{repo}/actions/jobs/{id}/logs`) — witness `/tmp/w371_log_clean.log`.
- No product code change, no CI rerun, no PR action performed (read-only as scoped).

## Evidence / witnesses
- `coordinator/evidence/handoff-2026-12-01/w490-371-orasboot.md` (delivery handoff)
- `/tmp/w371_job.json` (job metadata, steps, started/completed)
- `/tmp/w371_log_clean.log` (full job raw log, HTTP 200 via run-log download)
- `evidence/2026-12-01/w371_curl618_ref.txt` (repeated HTTP 200 at diagnosis time)
- `origin/develop:scripts/ci-install-oras.sh` (pin/version/asset/URL)
- `gh api repos/oras-project/oras/releases/tags/v1.3.6` (release + asset presence)
- `gh run list` failure history (transient window)
