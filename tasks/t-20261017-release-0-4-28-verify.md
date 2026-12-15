---
id: t-20261017-release-0-4-28-verify
card_number: "0428-007"
card_short_title: "verify publication, artifacts,"
type: acceptance
areas: [release]
release: v0.4.28
version: v0.4.28
release_stage: verify
parent: v0.4.28
owner: ""
kanban_lane: closed
kanban_summary: Prove the published release is usable and close the release cycle.
kanban_status: closed
kanban_title: "0428-007 · verify publication, artifacts,"
priority: normal
depends_on: [t-20261017-release-0-4-28-publish]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28", "https://github.com/mcpdev80/baseharbor/actions/runs/49499186813", "https://github.com/mcpdev80/baseharbor/actions/runs/49499167001"]
---

- [x] t-20261017-release-0-4-28-verify · v0.4.28 · Release: verify publication, artifacts, Pages and closeout #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49499186813), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49499167001)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-publish](t-20261017-release-0-4-28-publish.md)  
**Owner:** unassigned  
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
- Reconcile audit/evidence and task acceptance, release status/evidence, roadmap/current-version messaging and next-release handoff. Tag push alone is never release completion.
- Close superseded PRs, remove incorporated temporary branches and preserve historical records and required build artifacts. Record actual verification results and explicit remaining blockers.

## Required checks

Canonical audit sections 10–13 and existing release-only/artifact/checksum/provenance/Pages checks. Reuse approved source/runtime evidence; no redundant full matrix.

## Dependencies and file ownership

- Read-only verification checklist (prepared 2026-12-12 at Plan revision 5be57b8c6050268ec3a3b106275f6f65e31b2926, qualified by planning review): [evidence/0428-007-postpublish-verification-checklist.md](../evidence/0428-007-postpublish-verification-checklist.md). It is a checklist only; no item is verified and execution waits for the authorized publication under 0428-004.
- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#verify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.


## GitHub Pages verification — 2026-12-15

The [production Pages deployment](https://github.com/mcpdev80/baseharbor/actions/runs/49498293081) completed its build and deploy jobs on exact Main commit `7989ba873438814bcd0d9e541be00ff730cab9ef`. Sixteen public EN/DE HTML pages matched the deployed artifact byte for byte: home, roadmap, release index, v0.4.28 release notes, CLI command index, machine coverage, MCP reference and getting started. The release-note page SHA-256 values were `ce78448344b35cd5cc47a1594470fa1c45da258bd1c5da1170fa2455a5643199` ([English](https://mcpdev80.github.io/baseharbor/releases/v0.4.28/)) and `9ee2fa4759d24feb42c2a0556e7baaaec1f85aa61a374841ee686ca58e628d3f` ([German](https://mcpdev80.github.io/baseharbor/de/releases/v0.4.28/)).


The [final Pages deployment](https://github.com/mcpdev80/baseharbor/actions/runs/49499167001) from protected publication recovery commit `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` produced and served the same bytes across all sixteen pages.

## Published release and runtime verification — 2026-12-15

- [GitHub Release v0.4.28](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28) is stable and public. The annotated tag object `daa16cc07c46c8b5ff69bf1089f7cf979508204b` still resolves to `7989ba873438814bcd0d9e541be00ff730cab9ef` on Main. The published release notes match the tagged file.
- The downloaded checksum file is byte-identical to [qualification run 49486185667](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667). Its SHA-256 is `58fd7ac212a9c46cd2bacfa1e815f93fe288dfdb81f909540047e7b29be4d280`. The two archive SHA-256 values are `e534e6f13fa6afb004da2a9f978d160d755f2f4eb881a44e658506719c5eebf8` (amd64) and `793ee4c45afd1d109ba33b2471ca507375ddd513b5e8d8f96f572cf7afee3c0e` (arm64).
- Both binaries were executed and reported v0.4.28 and qualification source `1e50fd9e560758daa01632b22583ebf7b77e130c` through `baha system version --output json`. Both archives carry the tagged changelog and CLI manual.
- The public runtime tags `0.4.28`, `0.4`, `latest` and `sha-1e50fd9` all resolve to the original two-platform index `sha256:c22f1c0c11e73af81bdb2e2f87549763dfaed42910413d8a629cc7af305f0e0f`. Both platform configurations report the qualified source revision and release version.
- Published archive, checksum and runtime attestations verified against the protected `release.yml` workflow on Main commit `0217c1b5c8eb5b138715b0a952cda8358fca2ccb`. [Publication recovery 49499186813](https://github.com/mcpdev80/baseharbor/actions/runs/49499186813) completed successfully.
