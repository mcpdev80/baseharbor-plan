---
id: t-20261017-release-0-4-29-verify
card_number: "0429-015"
card_short_title: "verify publication, artifacts,"
type: acceptance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: verify
parent: v0.4.29
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Prove the published release is usable and close the release cycle.
kanban_status: closed
kanban_title: "0429-015 · verify publication, artifacts,"
priority: normal
depends_on: [t-20261017-release-0-4-29-publish]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/52086453890", "https://github.com/mcpdev80/baseharbor/actions/runs/52086419431", "https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.29", "https://mcpdev80.github.io/baseharbor/releases/v0.4.29/", "https://mcpdev80.github.io/baseharbor/de/releases/v0.4.29/", "https://github.com/mcpdev80/baseharbor-demo/tree/ba413661be50d76cc1a572defeffe84e8f1df16d"]
---

- [x] t-20261017-release-0-4-29-verify · v0.4.29 · Release: verify publication, artifacts, Pages and closeout #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/52086453890), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/52086419431), [proof 3](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.29), [proof 4](https://mcpdev80.github.io/baseharbor/releases/v0.4.29/), [proof 5](https://mcpdev80.github.io/baseharbor/de/releases/v0.4.29/), [proof 6](https://github.com/mcpdev80/baseharbor-demo/tree/ba413661be50d76cc1a572defeffe84e8f1df16d)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [t-20261017-release-0-4-29-publish](t-20261017-release-0-4-29-publish.md)  
**Required by:** [t-20261017-release-0-4-30-cleanup](t-20261017-release-0-4-30-cleanup.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Prove the published release is usable and close the release cycle.

## Scope and acceptance

- Require authorized tag/publish completion, not merely a prepared command. Confirm tag immutability, main ancestry and exact release SHA; GitHub Release, archives, checksums and baha version metadata agree.
- Verify required architecture/OS artifacts, build/runtime provenance/attestations and matching GHCR version/compatible/latest channels against the current release contract; unsupported future platform artifacts are not invented.
- Verify the actual post-promotion Pages workflow and published EN/DE release notes, navigation, roadmap and changed references. A candidate build is not published-site verification. Review release-mode Demo/consumer dispatch when required.
- Confirm the actual public release tag/title/version, changelog and human release notes, downloadable assets and checksums, published Pages and Demo source/pin match the approved candidate. Record the full canonical exit disposition before reporting release completion; scope freeze is not activation of v0.4.30.
- Reconcile audit/evidence and task acceptance, release status/evidence, roadmap/current-version messaging and next-release handoff. Tag push alone is never release completion.
- Close superseded PRs, remove incorporated temporary branches and preserve historical records and required build artifacts. Record actual verification results and explicit remaining blockers.

## Required checks

Canonical audit sections 10–13 and existing release-only/artifact/checksum/provenance/Pages checks. Reuse approved source/runtime evidence; no redundant full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#verify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Verify the published artifacts and update the status; do not launch another feature CI or create an empty product PR just to record the closeout. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

Verified the public annotated `v0.4.29` tag against Main `ded728e6aaaf97476d88878800a82858b540e0ac` and the exact qualified source tree. Public release 499368466 serves the committed English release notes and four archives (`linux/amd64`, `linux/arm64`, `darwin/amd64`, `darwin/arm64`) plus `checksums.txt`. Downloaded all five files, checked GitHub asset digests, matched the checksum file and archives to the original protected qualification, and verified each published GitHub attestation. All four executables declare their expected platform and qualified source `06903ecd36d387f235d900b77b842c5cc68edb3b`. The public Linux amd64 executable reports `0.4.29` with the full qualified SHA. Each archive contains the unchanged published changelog. [Release](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.29) · [Publication](https://github.com/mcpdev80/baseharbor/actions/runs/52086453890)

The signed public multi-architecture runtime index `sha256:328bb4e51a654f74f064ee5132c69b41fb821ab737dd7d9486366ad7f9c8385a` matches the qualified original. The version `0.4.29`, source alias `sha-06903ec`, compatible `0.4` and stable `latest` resolve to that index. The index's public attestation verifies against the tagged workflow and commit. [Qualification](https://github.com/mcpdev80/baseharbor/actions/runs/52072026679/attempts/2) · [Publication](https://github.com/mcpdev80/baseharbor/actions/runs/52086453890)

Pages deployed the same Main commit. Verified the live English and German release notes, roadmap, WSL2 rootless inspection instructions and macOS guides. Demo Main and the Core release pin agree on `ba413661be50d76cc1a572defeffe84e8f1df16d`. The Demo development pin is `c10187052dc88f6b3268ceba457980a353cbe758`; the documented release-mode path uses the matching public Core archive. Under the Maintainer's promotion decision, no separate post-publication developer matrix was started. Exact candidate protected Docker and Podman reference results remain the developer-journey evidence for those artifacts. [English notes](https://mcpdev80.github.io/baseharbor/releases/v0.4.29/) · [German notes](https://mcpdev80.github.io/baseharbor/de/releases/v0.4.29/) · [Pages deployment](https://github.com/mcpdev80/baseharbor/actions/runs/52086419431) · [Demo](https://github.com/mcpdev80/baseharbor-demo/tree/ba413661be50d76cc1a572defeffe84e8f1df16d)

The general documentation home pages still carry the pre-existing v0.4.26 caption. The caption matches the tagged home-page source. Both version-specific v0.4.29 release pages and roadmaps serve the correct version and the downloads resolve to the verified release. [English home](https://mcpdev80.github.io/baseharbor/) · [German home](https://mcpdev80.github.io/baseharbor/de/)
