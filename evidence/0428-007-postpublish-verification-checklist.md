# 0428-007 · v0.4.28 post-publication verification checklist

Independent, read-only checklist for card [0428-007](../tasks/t-20261017-release-0-4-28-verify.md),
qualified by planning review at Plan revision
[`5be57b8c6050268ec3a3b106275f6f65e31b2926`](https://github.com/mcpdev80/baseharbor-plan/commit/5be57b8c6050268ec3a3b106275f6f65e31b2926).
This is a checklist only: **no item below has been verified**; no tag, publication,
deployment or verification was performed by producing it. Execution waits for the
authorized publication under
[0428-004](../tasks/t-20261017-release-0-4-28-publish.md); a prepared tagging command
or a pushed tag is never release completion.

Procedure sources: [RELEASE_WORKFLOW.md#verify](../RELEASE_WORKFLOW.md) and
canonical audit sections 10–13
([pre-release-documentation-audit.md](https://github.com/mcpdev80/baseharbor/blob/develop/docs/internal/pre-release-documentation-audit.md)).
Product sources are read at execution time at the exact published candidate; the
links below are the contract sources consulted for this checklist.

## 1. Tag, ancestry and exact SHA

- Source: audit §12–13; RELEASE_WORKFLOW.md#publish/#verify;
  [releases.md](https://github.com/mcpdev80/baseharbor/blob/develop/docs/reference/releases.md)
  (immutable published tags; rollback rule: never move a tag).
- Expected evidence: annotated tag `v0.4.28` on `mcpdev80/baseharbor` resolves to
  exactly the approved main SHA delivered by 0428-004; that SHA is on `main`
  (ancestry), its tree matches the qualified candidate tree, the tag object is
  unchanged after publication, and the tag's `CHANGELOG.md` and
  `docs/releases/v0.4.28.md` entries exist (the release workflow's tag validation).
- Post-publication-only input: the actual pushed tag name/object and the resolved
  full commit SHA on the remote, plus the remote `main` history after promotion.
  None of these exist before 0428-004 executes.
- Record the qualified promotion PR head and the tagged `main` commit separately.
  A squash merge may produce different commit SHAs. Verify equality of their
  source trees using the successful exact-head qualification manifest.

## 2. GitHub Release and artifacts

- Source: audit §13; releases.md "Release artifacts";
  [release.yml](https://github.com/mcpdev80/baseharbor/blob/develop/.github/workflows/release.yml)
  (publishes qualified Pre-Release archives; `gh release create` for tag).
- Expected evidence: a non-draft, non-prerelease GitHub Release `v0.4.28` pointing
  to the exact tag/commit; assets `baseharbor_linux_amd64.tar.gz`,
  `baseharbor_linux_arm64.tar.gz`, `checksums.txt` all present; no invented
  platform artifacts (only the two contracted Linux archives plus the current
  contract).
- Post-publication-only input: the Release page/ID and its asset list and digests,
  which exist only after the Release workflow publishes them.

## 3. Checksums and version metadata

- Source: audit §13; releases.md "Release artifacts" (verification commands);
  release.yml (`sha256sum --strict -c checksums.txt`, re-download `cmp`).
- Expected evidence: download both Linux archives and `checksums.txt`. The
  checksum file must match the one from the successful qualification run, and
  `sha256sum --strict -c checksums.txt` must pass for both archives. The extracted
  binary must report version `0.4.28` and the qualified promotion PR head SHA
  recorded in `qualified-release.json` when run with `baha system version --output json`.
  Record the tagged commit from step 1 and the exact Demo SHA from
  `docs/releases/v0.4.28.demo-ref` alongside that source SHA.
- Post-publication-only input: the actual downloaded archive bytes and their
  checksums; the binary's embedded version/commit output.

## 4. GHCR image and provenance/attestations

- Source: audit §13; releases.md "Published channels"
  (`ghcr.io/mcpdev80/baseharbor-runtime:X.Y.Z`, `latest`, `edge`);
  release.yml (promote qualified image, attest runtime/archives/checksums, advance
  stable aliases only to the newest eligible release).
- Expected evidence: versioned image `ghcr.io/mcpdev80/baseharbor-runtime:0.4.28`
  exists with both contracted platforms; expected compatible/minor (`0.4`) and
  `latest` channels advanced per the workflow rule; runtime digest, index digest
  and attestations (`gh attestation verify` for archives and image) are present and
  verifiable; compare OCI `org.opencontainers.image.revision`/build provenance
  against the packaged source SHA — the v0.4.27 lesson
  ([0427-010 card](../tasks/t-20261017-release-0-4-27-verify.md),
  round-2 evidence) requires any label/source mismatch to be recorded as a genuine
  Owner decision, not silently accepted.
- Compare the published runtime index digest to the digest in the qualification
  manifest and verify the revision of each Linux platform image against the
  qualified promotion PR head. Verify the publication attestation against the
  tagged commit and the release workflow selected from that tag.
- Post-publication-only input: the actual GHCR digests/manifests for the new
  version tag and its attestations, available only after the release workflow runs.

## 5. Published EN/DE Pages

- Source: audit §7 and §13;
  [pages.yml](https://github.com/mcpdev80/baseharbor/blob/develop/.github/workflows/pages.yml)
  (builds EN `mkdocs.yml` and DE `mkdocs.de.yml` with `--strict`, deploys from `main`).
- Expected evidence: the actual post-promotion Pages workflow run from the tagged
  `main` commit is green; the live site shows the v0.4.28 release notes in both EN
  and DE, correct navigation, roadmap/current-version messaging and no stale
  references. A candidate Pages build is not published-site evidence.
- Post-publication-only input: the run ID of the real `main`-branch Pages deploy and
  the live EN/DE URLs, which only exist after promotion to `main`.

## 6. Consumer / release-mode Demo dispatch

- Source: audit §13 ("External release-mode demo/dispatch is reviewed if the release
  workflow or project policy triggers it"); release.yml tag step resolves
  `docs/releases/v0.4.28.demo-ref`; card 0428-007 scope ("Review release-mode
  Demo/consumer dispatch when required").
- Expected evidence: when the `demo-ref` file exists at the tag and the release
  workflow or policy requires it, the exact Demo SHA matches the recorded
  `docs/releases/v0.4.28.demo-ref` and any triggered release-mode dispatch/pipeline
  is reviewed to completion. When the release makes no Demo dispatch claim (the
  current release contract must be re-read at execution time), record that finding
  explicitly instead of inventing a consumer step. Console/Node Connector stay
  archived and out of scope.
- Post-publication-only input: the tag-time `demo-ref` content and any dispatch run
  it triggers; both are unknowable before publication.

## 7. Closeout

- Source: audit §10 and §13; RELEASE_WORKFLOW.md#verify;
  [v0.4.28 release note](../releases/v0.4.28.md) (lifecycle sequence).
- Expected evidence: audit/release/task records updated with the actual candidate
  SHA, Demo SHA, run IDs and outcomes; no release-scoped issue accidentally open;
  roadmap/current-version messaging points onward (next release handoff); superseded
  PRs closed and incorporated temporary branches removed under retention rules while
  immutable tags, required artifacts and historical records are preserved; card
  0428-007 records actual verification results and any explicit remaining blockers.
  The result block format of audit §13 ("Release audit: vX.Y.Z" with exact immutable
  identifiers) is the acceptance record shape.
- Post-publication-only input: the post-release GitHub/Plan state (closed issues,
  branch inventory, final roadmap wording) and the verified identifiers of every
  item above, all of which exist only after publication completes.
