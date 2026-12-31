# 0431-002 — reconcile old PRs, tasks and

**Status:** planned / queued · **Priority:** high · **Release:** v0.4.31 · **Iteration:** Unassigned

## Goal

Reconcile previous-release leftovers before new development.

## Requirements and scope

**Original title:** v0.4.31 · Release start: reconcile old PRs, tasks and branches

## Dependencies

### Original published links

- **State:** queued
- **Release:** [v0.4.31](../releases/v0.4.31.md) (v0.4.31)
- **Depends on:** none
- **Required by:** [t-20261017-release-0-4-31-updates](t-20261017-release-0-4-31-updates.md)
- **Owner:** unassigned
- **Priority:** high
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#cleanup). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — Read current remote PRs, task claims, branches, release evidence and running CI across BaseHarbor, Demo, Console, Connector and this plan repository.
- [ ] AC-002 — Close or supersede obsolete PRs/tasks only with an integration or explicit-obsolescence reference. Preserve genuinely active/future work and owner claims; no blanket deletion of unmerged code.
- [ ] AC-003 — Delete incorporated temporary branches. Preserve maintained tracks, immutable tags, approval/candidate refs and evidence still needed by release verifiers; apply existing artifact-GC retention rules.
- [ ] AC-004 — Publish a concise kept/removed/deferred inventory with reasons on planning main. No product changes, release or task acceptance is implied by cleanup.

## Tests and verification

### Required checks

Inspect actual remote state; verify required changes are incorporated before deletion. No runtime journey or full matrix for housekeeping.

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
id: "t-20261017-release-0-4-31-cleanup"
card_number: "0431-002"
project: "baseharbor"
card_short_title: "reconcile old PRs, tasks and"
type: "release"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.31"
version: "v0.4.31"
parent: "v0.4.31"
owner: null
kanban_status: "planned"
kanban_lane: "queued"
priority: "high"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-console","display_name":"mcpdev80/baseharbor-console"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-node-connector","display_name":"mcpdev80/baseharbor-node-connector"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: "Release v0.4.31 is not active in the published BaseHarbor plan."
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-31-cleanup","card_number":"0431-002","card_short_title":"reconcile old PRs, tasks and","type":"maintenance","areas":["release"],"release":"v0.4.31","version":"v0.4.31","release_stage":"cleanup","parent":"v0.4.31","owner":"","kanban_lane":"queued","kanban_summary":"Reconcile previous-release leftovers before new development.","kanban_status":"planned","kanban_title":"0431-002 · reconcile old PRs, tasks and","priority":"high","depends_on":[],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo","mcpdev80/baseharbor-console","mcpdev80/baseharbor-node-connector"],"prs":[],"sources":[],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"8f4001b250951c1d8c916e4da2e6521cafa8904cf56587cfe08e6ac2a31ed576"}
-->
