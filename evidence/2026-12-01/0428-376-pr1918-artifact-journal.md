# w509-0428-376-artifact · END_DONE 2026-12-01 (read-only artifact journal extraction)

Lane `w509-0428-376-artifact` / read-only. No edits, no worktree, no CI trigger, no PR action, no runtime.
This card re-opens the 0428-374 finding (prior art `w504-374-1918podman.md`) with one added capability:
the exact-head artifact **was** downloaded and inspected. Outcome: still **UNKNOWN** — the artifact does
not contain the per-unit journal, and the decisive witness is therefore confirmed absent, not merely
unfetchable.

## Witnesses (fresh, 2026-12-01T10:46–10:59 UTC)

- PR #1918 head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199` (ref `codex/m2-consent-on-m1`) — `gh api …/pulls/1918`.
- develop: see prior art `w504-374-1918podman.md` (`64a16557d2…` at the time it was measured).
- Run `46492820308` — conclusion `failure`, status `completed`, createdAt `2026-11-30T19:13:18Z`,
  updatedAt `2026-11-30T19:20:43Z`, headSha `bb65fbb4c9…` (confirmed current).
- Podman candidate gate job `142110751702` (`Candidate gate · candidate_remote_consent_podman`, `failure`).
- Docker candidate gate job `142110751609` (`Candidate gate · candidate_remote_consent_docker`, `success`, PASS `TestRemoteApplyCandidateConsentConnectorRuntime` in `13.27s`).
- Artifact `15412109037` (`pr-exact-candidate-bb65fbb4c9ecf19d5561731fa82107b7ac3a7199`),
  `expired:false`, download Content-Length `87624383` bytes (~83 MiB / ~59 MiB as labelled),
  archive_download_url reachable.

## (1) What the artifact actually is (new, definitive)

The artifact is **not** a dump of runner logs/journals. It is a single OCI image tarball:

- `baseharbor-runtime-pre-release.tar` (verified: `sha256sum -c checksums.sha256` → all three OK).
- OCI index → single platform manifest (`amd64/linux`) → 4 gzipped tar layers.
  Layer digests verified against their sha256 in the tar.
- Image config: entrypoint `/usr/local/bin/baha`, cmd `serve`; base image `trixie`
  (debuerreotype 0.17); `created: 2026-11-30T19:14:54.256231338Z` — i.e. this is the
  `baseharbor-runtime:pre-release` image built ~40 s after the run started.
- The three runtime dirs `/var/lib/baseharbor/{runtime-operations,runtime-resources,runtime-metrics}`
  are **empty** in the image (fresh build). Only log files present are apt/dpkg install logs
  (`/var/log/apt/*`, `/var/log/dpkg.log`).

**No systemd journal, no Quadlet `.container.d`/`.unit` material, no connector log file and no
`bh-remote-remote-consent-*` unit state exists anywhere in the image.** A filesystem-wide
`-iname '*consent*' -o -iname '*journal*' -o -iname '*quadlet*' -o -iname '*.container'`
search across all four layers returned nothing.

## (2) The per-unit journal is NOT in the artifact — confirmed, not merely unfetchable

The decisive per-unit witness (`quadletServiceDiagnostic` for
`bh-remote-remote-consent-…-dev-api`) is **absent** from artifact 15412109037. This is now a
positive "does not contain it" determination (the image is an application runtime image, not a
diagnostic dump), reinforcing — not contradicting — the prior art: the run never captured that
witness, and it cannot be recovered from this artifact.

## (3) The podman job log (fresh download, 57 KB) — refines but does not change 374

Relevant extracted lines (verbatim, `go test -json`, run 46492820308 / job 142110751702):

- `app_remote_candidate_consent_linux_test.go:342: remote apply with the client's accepted digest failed: remote Application readiness failed: context deadline exceeded`
- `context deadline exceeded`
- `published remote service observations: []`
- `connector log:`  ← printed, then **immediately** followed by the line-200 cleanup error, i.e. an **empty** connector log body.
- `app_remote_candidate_consent_linux_test.go:200: remove empty test-created Quadlet directory /run/user/1001/containers/systemd: … directory not empty; remaining entries: [bh-remote-remote-consent-20c0fceda53ae931-dev-api.container.d bh-unit-9768e59fa12c2784f6422c648cb6267bc8db1781002e6e45.network.d]`
- `--- FAIL: TestRemoteApplyCandidateConsentConnectorRuntime (105.67s)` (elapsed `105.682s`)
- cleanup: `rmdir: failed to remove '/run/user/1001/containers/systemd': Directory not empty` → `##[error]Process completed with exit code 1.`

Environment (from the job): `XDG_RUNTIME_DIR=/run/user/1001`, `BASEHARBOR_SYSTEMD_JOURNAL_GID=999`,
`BASEHARBOR_CONNECTOR_RUNTIME_KIND=podman`, connector runtime image `alpine@sha256:469c9ea4…`.

This confirms 374: the `connector log:` block is empty (no journal reason surfaced for the unit),
and the `.d`-directory leftover (`bh-remote-remote-consent-20c0fceda53ae931-dev-api.container.d`)
is a test-side per-unit cleanup cascade, not a readable journal. It does not discriminate A from B.

## (4) These A vs These B — conclusion: UNKNOWN, corroborated

Still **not distinguishable** from existing evidence. The observable signature is identical under
both hypotheses (single production observation boundary `ObserveProject` returning zero
containers → `services=[]` → 60 s deadline → `context deadline exceeded`, 105.67 s):

- **These A (fixture/Quadlet timing):** podman 5.7.0 rootless, the workload did not reach
  systemd `active`+healthy before the 60 s deadline, so `resource.list`/`resource.inspect` see nothing.
- **These B (observation-path defect):** container present but transport label/inspection contract
  rejects it, again zero observations.

The deciding witness for A — the connector journal for this exact run's podman unit
(`quadletServiceDiagnostic`) — is empty in the job log and absent from the artifact. **UNKNOWN holds.**
The Docker sibling gate passing (13.27 s) proves the test can observe the workload, but only shows the
podman path is runtime-sensitive — not A-vs-B.

## (5) Smallest next evidence step (bounded, test-only, Owner-free, no CI trigger)

Reproduce the podman run at head `bb65fbb4c9…` in an environment that captures the per-unit journal,
then read one witness — why `bh-remote-remote-consent-…-dev-api` did not become systemd-active within
the 60 s deadline:

1. Run `TestRemoteApplyCandidateConsentConnectorRuntime` under `podman` with `XDG_RUNTIME_DIR=/run/user/1001`
   rootless.
2. On `context deadline exceeded`, dump `podman system generator` / `systemctl --user is-active` for the
   `bh-remote-remote-consent-*` unit **and** capture the connector log (`BASEHARBOR_SYSTEMD_JOURNAL_GID`)
   to a durable artifact.
3. Classify A (journal shows not-yet-active / quadlet-rendered-but-stalled → timing) vs B (unit
   active/healthy but `ObserveProject` returned zero → observation-path defect).

Stop condition: if the connector log/journal cannot be produced for this exact head, return UNKNOWN and
hold. Do not trigger CI to manufacture the witness. Any fix touching `ObserveProject`/transport label
handling or the podman readiness/observation path is a product change (Owner hold).

## Evidence files (all read-only, saved outside /tmp due to /tmp disk quota)
- Artifact: `/home/marcel/art376/art376.zip` (87624383 bytes, OCI image tarball) + extracted layers
  under `/home/marcel/art376/`.
- Podman job log: `/home/marcel/joblog/j.txt` (57543 bytes).
- Docker job log: `/home/marcel/dj.txt`.

## repo-rule compliance
Strictly within card 0428-376 read-only scope: `gh` API reads, `curl` of the signed CDN artifact URL,
`sha256sum -c` of the tar, tar extraction of the downloaded artifact, `git ls-remote`/`show`. No edits,
no worktree, no test/CI/runtime/PR action, no Plan change, no 0428-360 scope. No credentials exposed
(git/connector tokens only used as bearer auth, never logged).
