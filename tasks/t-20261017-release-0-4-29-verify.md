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
owner: ""
kanban_lane: planned
kanban_summary: Prove the published release is usable and close the release cycle.
kanban_status: planned
kanban_title: "0429-015 · verify publication, artifacts,"
priority: normal
depends_on: [t-20261017-release-0-4-29-publish]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-29-verify · v0.4.29 · Release: verify publication, artifacts, Pages and closeout #task #release/v0-4-29 #status/planned #view/waiting #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-29-publish](t-20261017-release-0-4-29-publish.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [t-20261017-release-0-4-29-publish](t-20261017-release-0-4-29-publish.md)  
**Required by:** [t-20261017-release-0-4-30-cleanup](t-20261017-release-0-4-30-cleanup.md)  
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

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.
