# 0431-006 — integrate Renovate updates

**Status:** planned / waiting · **Priority:** high · **Release:** v0.4.31 · **Iteration:** Unassigned

## Goal

Complete dependency intake before feature development.

## Requirements and scope

**Original title:** v0.4.31 · Release start: integrate Renovate updates before feature work

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.4.31](../releases/v0.4.31.md) (v0.4.31)
- **Depends on:** [t-20261017-release-0-4-31-cleanup](t-20261017-release-0-4-31-cleanup.md)
- **Required by:** [core-862](core-862-quality-staticcheck-govulncheck-risk-tests.md), [t-20261017-release-0-4-31-prepare](t-20261017-release-0-4-31-prepare.md), [t-20261226-r31-runtime-deployment-ownership](t-20261226-r31-runtime-deployment-ownership.md), [t-20261229-r31-prometheus-scrape-peer-isolation](t-20261229-r31-prometheus-scrape-peer-isolation.md)
- **Owner:** unassigned
- **Priority:** high
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#updates). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — Immediately inventory all open Renovate PRs, dependency-dashboard entries, grouped updates and lockfile/container/action/toolchain pins in all four product repositories; include this plan repository when applicable.
- [ ] AC-002 — Process and integrate all applicable pending updates first through product PR review and sufficient targeted checks. Resolve stale bases, conflicts, grouped/superseded PRs and actual failures; then freeze the post-update baseline.
- [ ] AC-003 — Never merge unverified or incompatible updates blindly. An update that cannot safely land is an explicit blocker until fixed or the Maintainer explicitly decides its documented exclusion; remaining unresolved updates do not silently count as done.
- [ ] AC-004 — Record PRs, merged SHAs, exact checks and any explicit exclusion. Keep subsequent Renovate arrivals in the normal intake; candidate-time changes go back through affected qualification.

## Tests and verification

### Required checks

Existing trusted dependency/lockfile/build/security/compatibility checks by impact; native tests only for uniquely uncovered risks. No automatic full matrix.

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
id: "t-20261017-release-0-4-31-updates"
card_number: "0431-006"
project: "baseharbor"
card_short_title: "integrate Renovate updates"
type: "release"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.31"
version: "v0.4.31"
parent: "v0.4.31"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "high"
depends_on: ["t-20261017-release-0-4-31-cleanup"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-console","display_name":"mcpdev80/baseharbor-console"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-node-connector","display_name":"mcpdev80/baseharbor-node-connector"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: t-20261017-release-0-4-31-cleanup"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-31-updates","card_number":"0431-006","card_short_title":"integrate Renovate updates","type":"maintenance","areas":["release"],"release":"v0.4.31","version":"v0.4.31","release_stage":"updates","parent":"v0.4.31","owner":"","kanban_lane":"planned","kanban_summary":"Complete dependency intake before feature development.","kanban_status":"planned","kanban_title":"0431-006 · integrate Renovate updates","priority":"high","depends_on":["t-20261017-release-0-4-31-cleanup"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo","mcpdev80/baseharbor-console","mcpdev80/baseharbor-node-connector"],"prs":[],"sources":[],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"5085b1e04177bab4a9c5b3f9bca0f15da68ac463b75578a16ffd2d50e11ae2c0"}
-->
