# 0431-007 — verify publication, artifacts,

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.4.31 · **Iteration:** Unassigned

## Goal

Prove the published release is usable and close the release cycle.

## Requirements and scope

**Original title:** v0.4.31 · Release: verify publication, artifacts, Pages and closeout

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.4.31](../releases/v0.4.31.md) (v0.4.31)
- **Depends on:** [t-20261017-release-0-4-31-publish](t-20261017-release-0-4-31-publish.md)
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

## Tests and verification

### Required checks

Canonical audit sections 10–13 and existing release-only/artifact/checksum/provenance/Pages checks. Reuse approved source/runtime evidence; no redundant full matrix.

## Implementation and evidence

### Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-release-0-4-31-verify"
card_number: "0431-007"
project: "baseharbor"
card_short_title: "verify publication, artifacts,"
type: "gate"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.31"
version: "v0.4.31"
parent: "v0.4.31"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["t-20261017-release-0-4-31-publish"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-console","display_name":"mcpdev80/baseharbor-console"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-node-connector","display_name":"mcpdev80/baseharbor-node-connector"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: t-20261017-release-0-4-31-publish"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-31-verify","card_number":"0431-007","card_short_title":"verify publication, artifacts,","type":"acceptance","areas":["release"],"release":"v0.4.31","version":"v0.4.31","release_stage":"verify","parent":"v0.4.31","owner":"","kanban_lane":"planned","kanban_summary":"Prove the published release is usable and close the release cycle.","kanban_status":"planned","kanban_title":"0431-007 · verify publication, artifacts,","priority":"normal","depends_on":["t-20261017-release-0-4-31-publish"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo","mcpdev80/baseharbor-console","mcpdev80/baseharbor-node-connector"],"prs":[],"sources":[],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"54a23b66b4e1246bd042883f7cfdbe3c124a86813de733ab45384d216999800f"}
-->
