---
id: t-20261017-release-0-4-28-1-verify
type: acceptance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: verify
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-publish]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2180", "mcpdev80/baseharbor-demo#213"]
sources: []
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28.1", "https://github.com/mcpdev80/baseharbor/actions/runs/49954165132", "https://github.com/mcpdev80/baseharbor/actions/runs/49954110205", "https://mcpdev80.github.io/baseharbor/releases/v0.4.28.1/", "https://mcpdev80.github.io/baseharbor/de/releases/v0.4.28.1/", "https://github.com/mcpdev80/baseharbor-demo/pull/213"]
kanban_status: closed
kanban_lane: closed
---

- [x] t-20261017-release-0-4-28-1-verify · v0.4.28.1 · Release: verify publication, artifacts, Pages and closeout #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2180](https://github.com/mcpdev80/baseharbor/pull/2180), [baseharbor-demo#213](https://github.com/mcpdev80/baseharbor-demo/pull/213)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28.1), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49954165132), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49954110205), [proof 4](https://mcpdev80.github.io/baseharbor/releases/v0.4.28.1/), [proof 5](https://mcpdev80.github.io/baseharbor/de/releases/v0.4.28.1/), [proof 6](https://github.com/mcpdev80/baseharbor-demo/pull/213)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-publish](t-20261017-release-0-4-28-1-publish.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2180](https://github.com/mcpdev80/baseharbor/pull/2180), [baseharbor-demo#213](https://github.com/mcpdev80/baseharbor-demo/pull/213)  
**Source:** 
<!-- /generated:links -->

## Goal

Prove the published release is usable and close the release cycle.

## Scope and acceptance

- Require authorized tag/publish completion, not merely a prepared command. Confirm tag immutability, main ancestry and exact release SHA; GitHub Release, archives, checksums and baha version metadata agree.
- Verify required architecture/OS artifacts, build/runtime provenance/attestations and matching GHCR version/compatible/latest channels against the current release contract; unsupported future platform artifacts are not invented.
- Verify the actual post-promotion Pages workflow and published EN/DE release notes, navigation, roadmap and changed references. A candidate build is not published-site verification. Review release-mode Demo/consumer dispatch when required.
- Reconcile audit/evidence and task acceptance, release status/evidence, roadmap/current-version messaging and next-release handoff. Tag push alone is never release completion.
- Close superseded PRs, remove incorporated temporary branches and preserve historical records and required build artifacts. Record actual verification results and explicit remaining blockers.

## Required checks

Canonical audit sections 10–13 and existing release-only/artifact/checksum/provenance/Pages checks. Reuse approved source/runtime evidence; no redundant full matrix.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#verify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. Apply the canonical lifecycle to v0.4.28.1, preserving existing release and security rules.

## Verified result

The stable GitHub Latest Release resolves to v0.4.28.1. Both published Linux archives passed the published checksum list. Its SHA-256 `307dec81071f968c377b0cd277d8aa18946d7af6d93fc76a8684cfc926e5d68c` matches the qualification manifest. The amd64 CLI executed and reported version `0.4.28.1` from qualified source `9fa0bf6e7c0458cfd6daa28f73cbd92754792029`. The other archive contains an ARM aarch64 executable. GHCR tags `0.4.28.1`, `0.4`, and `latest` resolve to the same qualified index `sha256:3d9df7268531d6976111823ff5c5f3d5b634d0547f3d48a1f29fd9d8e33a98b9`. The publication run verified the signed image and attested both release archives and the checksum list.

The post-promotion Pages build and deployment are green. English and German release notes and both release indexes are live, with the new release linked from each index. The public EN/DE roadmap pages retain their links to the authoritative Plan roadmap and GitHub Releases. Demo Main includes the pinned source with the stock-tested tree. The next development release remains v0.4.29. [Release](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28.1) · [Publication and attestations](https://github.com/mcpdev80/baseharbor/actions/runs/49954165132) · [Pages run](https://github.com/mcpdev80/baseharbor/actions/runs/49954110205) · [English notes](https://mcpdev80.github.io/baseharbor/releases/v0.4.28.1/) · [German notes](https://mcpdev80.github.io/baseharbor/de/releases/v0.4.28.1/)
