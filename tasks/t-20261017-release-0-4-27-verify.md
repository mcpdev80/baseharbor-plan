# 0427-010 — verify publication, artifacts,

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.4.27 · **Iteration:** Unassigned

## Goal

Prove the published release is usable and close the release cycle.

## Requirements and scope

**Original title:** v0.4.27 · Release: verify publication, artifacts, Pages and closeout

## Dependencies

### Original published links

- **State:** wait
- **Release:** [v0.4.27](../releases/v0.4.27.md) (v0.4.27)
- **Depends on:** [t-20261017-release-0-4-27-publish](t-20261017-release-0-4-27-publish.md)
- **Owner:** unassigned
- **Priority:** normal
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#verify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — Require authorized tag/publish completion, not merely a prepared command. Confirm tag immutability, main ancestry and exact release SHA; GitHub Release, archives, checksums and baha version metadata agree.
- [ ] AC-002 — Verify required architecture/OS artifacts, build/runtime provenance/attestations and matching GHCR version/compatible/latest channels against the current release contract; unsupported future platform artifacts are not invented.
- [ ] AC-003 — Verify the actual post-promotion Pages workflow and published EN/DE release notes, navigation, roadmap and changed references. A candidate build is not published-site verification. Review release-mode Demo/consumer dispatch when required.
- [ ] AC-004 — Reconcile audit/evidence and task acceptance, release status/evidence, roadmap/current-version messaging and next-release handoff. Tag push alone is never release completion.
- [ ] AC-005 — Close superseded PRs, remove incorporated temporary branches and preserve historical records and required build artifacts. Record actual verification results and explicit remaining blockers.
- [ ] AC-006 — Keep this verification open until the versioned correction evidence defined in [0428-005](t-20261017-release-0-4-28-qualify.md) is accepted. Complete the other v0.4.27 closeout criteria before closing this card and preserve the published v0.4.27 tag at `6c40fab4de9a611bc8da2e834417427a83c01ca5`.

## Tests and verification

### Required checks

Canonical audit sections 10–13 and existing release-only/artifact/checksum/provenance/Pages checks. Reuse approved source/runtime evidence; no redundant full matrix.

## Implementation and evidence

### Handoff

- 2026-11-14 (mission-closeout27, review-pending act): no v0.4.27 tag or GitHub Release exists (latest: v0.4.26), so publication verification is impossible and honestly unclaimed; CHANGELOG 0.4.27 section and docs/releases/v0.4.27.md already exist on develop/release branch as future witnesses. Full dossier with remote-truth witnesses: [round-1](../evidence/r27-closeout-2026-11-14/round-1.md). Review state deferred: schema requires a card PR (plan.py:417); no admissible product PR exists for this acceptance card.

### Release-state reconciliation — 2026-11-21

- The tag and GitHub Release are live, contrary to the original handoff: `v0.4.27` tag commit `6c40fab4de9a611bc8da2e834417427a83c01ca5`; release run 43991839986 and Pages run 43991826173 succeeded. Downloaded amd64/arm64 archives both passed `sha256sum -c checksums.txt`; the amd64 binary reports `version=0.4.27` and `commit=6c40fab4de9a611bc8da2e834417427a83c01ca5`.
- `gh attestation verify` successfully verifies the amd64 archive under the release workflow identity, but its SLSA statement source digest/ref are `c000c5db2560c471fe84842136e03d6e54d96779` / `refs/heads/main` (workflow dispatch), not the source commit embedded in the released binary. I will not describe this as a tag-bound provenance proof.
- Superseded initial package check: the anonymous lookup used the incorrect `ghcr.io/mcpdev80/baseharbor` name and cannot establish the status of the actual `baseharbor-runtime` package. See the authenticated, correct-name verification below.

### Correct runtime-image verification — 2026-11-21

- Audited `.github/workflows/release.yml` and `.github/workflows/runtime-image.yml` at workflow SHA `c000c5db2560c471fe84842136e03d6e54d96779`. The actual package is `ghcr.io/mcpdev80/baseharbor-runtime`; the release calls the reusable workflow with its resolved tag and version tag. The runtime-image workflow emits version, minor, latest and commit-short tags.
- Authenticated GHCR inspection found `0.4.27`, `0.4`, `latest`, and `sha-6c40fab` all at index digest `sha256:5ea2febbab28933588bb87e7b6a0c4edb5a61375c828de0b695952eb7a9c480b`. The index includes Linux amd64 manifest `sha256:a0d2fd23b365268d3848ba305376c9ded9c7ab11ca19a2e1c99feb1ce21c7021` and arm64 manifest `sha256:dd9e1c06cc1b271ecfc0335dd6a0e7df1ce531db6d6d11bf836e07c98c1d896d`.
- Pulled and ran the amd64 image by digest; `baha version --json` reports `version=0.4.27`, `commit=6c40fab4de9a611bc8da2e834417427a83c01ca5`. The temporary Docker auth config was logged out and removed; the one-shot container used `--rm`.
- `gh attestation verify` succeeds for the OCI index under signer `mcpdev80/baseharbor/.github/workflows/runtime-image.yml`; signed subject digest matches the published index. The signed SLSA statement still binds source to main `c000c5db...` / `refs/heads/main` and workflow_dispatch, not to tag commit `6c40fab4...`. The release workflow's code resolves and passes the tag to the reusable build, and the image metadata matches, but the signed provenance does not directly encode that selected source. The original source-binding concern is now reconciled by round-2 BuildKit evidence. Keep verification open because `org.opencontainers.image.revision` is an actual mismatch against the packaged source commit (OCI defines it as that revision). The 0427-189 prerequisite was later accepted when PR #1585 merged as `d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3`; it is not an outstanding blocker. Keep the published version tag at its recorded commit.

### Superseding status correction — 2026-12-03

`evidence/r27-closeout-2026-11-21/runtime-image-provenance-round-2.md` remains valid for its artifact digest, attestation, BuildKit provenance, and OCI-label observations. Its statements that 0427-189 is still active and blocks release-stage acceptance (including the decision paragraph) are stale and superseded: PR [#1585](https://github.com/mcpdev80/baseharbor/pull/1585) merged as [`d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3`](https://github.com/mcpdev80/baseharbor/commit/d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3), and 0427-189 is accepted. Keep that evidence file unchanged; it is outside this card’s scope. The accepted card is not a current release blocker.

### Live two-platform label reconciliation — 2026-12-03

- Re-fetched `ghcr.io/mcpdev80/baseharbor-runtime:0.4.27`. The version tag currently resolves to index `sha256:5ea2febbab28933588bb87e7b6a0c4edb5a61375c828de0b695952eb7a9c480b`, with Linux amd64 manifest `sha256:a0d2fd23b365268d3848ba305376c9ded9c7ab11ca19a2e1c99feb1ce21c7021` and arm64 manifest `sha256:dd9e1c06cc1b271ecfc0335dd6a0e7df1ce531db6d6d11bf836e07c98c1d896d`.
- Read each platform config directly from the registry. Both report version `0.4.27` and `org.opencontainers.image.revision=c000c5db2560c471fe84842136e03d6e54d96779`; the released binary/source commit is `6c40fab4de9a611bc8da2e834417427a83c01ca5`. The signed SLSA statement's resolved source is `c000c5db...` on `refs/heads/main`, while existing BuildKit evidence records the platform source/build-arg as the tag commit. These are separate provenance claims; the attestation does not make the OCI config label accurate.
- The signed OCI attestation (publication run 43991839986) verifies the index subject. At this point the decision between a separately versioned correction and acceptance of the metadata discrepancy was still pending, and 0428-002 depended on this Verify card.

### Versioned correction path prepared — 2026-12-04

At Core develop commit [`9805f259044f00843f787fea3874c2a1f0009d25`](https://github.com/mcpdev80/baseharbor/commit/9805f259044f00843f787fea3874c2a1f0009d25), the pre-release workflow builds a multi-platform OCI archive for `linux/amd64` and `linux/arm64` and sets both build argument `COMMIT` and label `org.opencontainers.image.revision` to `needs.source.outputs.candidate_sha` ([exact workflow lines 642–658](https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/pre-release.yml#L642-L658)). The release workflow checks that the qualified archive has amd64+arm64, calculates the original index digest, copies with `skopeo copy --all --preserve-digests`, then compares the published index digest to the qualified digest ([exact workflow lines 173–194](https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/release.yml#L173-L194)).

This is a concrete technical path for a separately authorized, newly versioned correction: for each platform verify the embedded binary `COMMIT` and OCI revision label equal the actually qualified source SHA; record the archive/index digest and attestation; verify the promoted index preserves the qualified digest. The old v0.4.27 route using `docker/metadata-action` remains at the recorded workflow source [`c000c5db…`](https://github.com/mcpdev80/baseharbor/blob/c000c5db2560c471fe84842136e03d6e54d96779/.github/workflows/runtime-image.yml#L106-L112); existing v0.4.27 tag object `d9402460…` still points to source `6c40fab4…`. Do not rewrite or republish those tags, and do not start `workflow_dispatch`. This preparation makes no release authorization or status change.

### Versioned correction target

The Owner selected v0.4.28 on `release/v0.4.28` for the separately versioned correction, based on the exact commit behind the unchanged `refs/tags/v0.4.27`. [0428-433](t-20261213-r28-oci-revision-label.md) records the accepted Core implementation. [0428-002 cleanup](t-20261017-release-0-4-28-cleanup.md) may proceed while this verification remains open. Branch creation, product work, pre-release qualification, promotion, tagging and publication take their own authorizations.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-release-0-4-27-verify"
card_number: "0427-010"
project: "baseharbor"
card_short_title: "verify publication, artifacts,"
type: "gate"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.27"
version: "v0.4.27"
parent: "v0.4.27"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["t-20261017-release-0-4-27-publish"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27","uri":"https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27"},{"id":"SRC-002","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/tree/v0.4.27","uri":"https://github.com/mcpdev80/baseharbor/tree/v0.4.27"},{"id":"SRC-003","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/actions/workflows/runtime-image.yml","uri":"https://github.com/mcpdev80/baseharbor/actions/workflows/runtime-image.yml"},{"id":"SRC-004","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime","uri":"https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime"},{"id":"SRC-005","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/pre-release.yml#L642-L658","uri":"https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/pre-release.yml#L642-L658"},{"id":"SRC-006","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/release.yml#L173-L194","uri":"https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/release.yml#L173-L194"},{"id":"SRC-007","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/blob/c000c5db2560c471fe84842136e03d6e54d96779/.github/workflows/runtime-image.yml#L106-L112","uri":"https://github.com/mcpdev80/baseharbor/blob/c000c5db2560c471fe84842136e03d6e54d96779/.github/workflows/runtime-image.yml#L106-L112"}]
early: false
blocker: null
wait_reason: "Await accepted v0.4.28 runtime image correction evidence under 0428-005. The published v0.4.27 OCI revision label identifies the workflow commit instead of the packaged source. Keep the v0.4.27 tag unchanged."
resolution: null
evidence: [{"id":"E-001","kind":"observation","source_id":"SRC-001","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-002","kind":"observation","source_id":"SRC-002","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-003","kind":"observation","source_id":"SRC-003","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-004","kind":"observation","source_id":"SRC-004","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-005","kind":"observation","source_id":"SRC-005","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-006","kind":"observation","source_id":"SRC-006","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-007","kind":"observation","source_id":"SRC-007","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."}]
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-27-verify","card_number":"0427-010","card_short_title":"verify publication, artifacts,","type":"acceptance","areas":["release"],"release":"v0.4.27","version":"v0.4.27","release_stage":"verify","parent":"v0.4.27","owner":"","kanban_lane":"wait","kanban_summary":"Prove the published release is usable and close the release cycle.","kanban_status":"wait","kanban_title":"0427-010 · verify publication, artifacts,","priority":"normal","depends_on":["t-20261017-release-0-4-27-publish"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo"],"prs":[],"sources":[],"blocker":"","wait_reason":"Await accepted v0.4.28 runtime image correction evidence under 0428-005. The published v0.4.27 OCI revision label identifies the workflow commit instead of the packaged source. Keep the v0.4.27 tag unchanged.","resolution":"","evidence":["https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27","https://github.com/mcpdev80/baseharbor/tree/v0.4.27","https://github.com/mcpdev80/baseharbor/actions/workflows/runtime-image.yml","https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime","https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/pre-release.yml#L642-L658","https://github.com/mcpdev80/baseharbor/blob/9805f259044f00843f787fea3874c2a1f0009d25/.github/workflows/release.yml#L173-L194","https://github.com/mcpdev80/baseharbor/blob/c000c5db2560c471fe84842136e03d6e54d96779/.github/workflows/runtime-image.yml#L106-L112"]},"legacy.source-sha256":"633e29f35c937e31516d0670ac2f1d7d4a6d6a48b5e60262a56955c252d0e33a"}
-->
