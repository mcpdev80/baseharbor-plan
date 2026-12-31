# t-20261017-cli-package-layout-after-freeze — assess package decomposition

**Status:** planned / backlog · **Priority:** low · **Release:** Unassigned · **Iteration:** Unassigned

## Goal

After the contract freeze, assess whether decomposing the growing `cmd/baha` package would improve navigation and maintainability, then propose a small evidence-based pilot.

## Requirements and scope

**Original title:** CLI: assess package decomposition after the contract freeze

### Scope

- Deferred by the Maintainer on 2026-10-17: do not start now. No target release is assigned; this is not a v0.4.26, pre-release or freeze prerequisite.
- First map real dependencies, shared unexported helpers and CLI/domain boundaries. File count alone does not prove a package design defect.
- A possible direction is a thin `cmd/baha` entry point and cohesive CLI packages under `internal/cli` (for example app/Target/node), reusing existing domain authorities. This is a hypothesis, not an approved target architecture.
- Avoid import cycles, broad exported helper APIs, generic shared dumping grounds, a second domain layer and mass mechanical moves during parallel feature development.
- Do not start restructuring or expand current release scope from this note. Require fresh Maintainer assignment after the freeze.

## Dependencies

### Original published links

- **State:** backlog
- **Release:** [backlog](../releases/backlog.md)
- **Depends on:** none
- **Owner:** unassigned
- **Priority:** low
- **PRs:** none
- **Source:**

### Dependencies and file ownership

Backlog only. No current release or task depends on this work. Scheduling requires completion of the contract freeze and an explicit Maintainer assignment; an empty dependency list is not permission to start backlog work.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — A future assessment identifies concrete navigation/coupling problems and a bounded pilot with owned files and preserved interfaces.
- [ ] AC-002 — Implementation, if subsequently assigned, uses small independently reviewable PRs and preserves CLI/JSON/MCP behavior, authorization, locking, ownership, consent and error semantics.
- [ ] AC-003 — Verify compile/build and focused package/CLI/contract checks; native gates only for demonstrated affected behavior. No automatic full matrix for file moves.
- [ ] AC-004 — Estimate based on actual dependencies and the pilot. Earlier multi-day estimates were rough, not an audited delivery commitment.

## Tests and verification

### Required checks

Planning render/check for this note only. Product assessment and implementation are deferred, with no current runtime qualification.

## Implementation and evidence

### Handoff

Recorded per Maintainer instruction. Unassigned, not implemented, no product branch or PR. Current priority remains reaching the freeze.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-cli-package-layout-after-freeze"
card_number: "t-20261017-cli-package-layout-after-freeze"
project: "baseharbor"
card_short_title: "assess package decomposition"
type: "architecture"
areas: ["cli","architecture"]
iteration: null
card_kind: "product"
release: null
version: null
parent: "backlog"
owner: null
kanban_status: "planned"
kanban_lane: "backlog"
priority: "low"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: null
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-cli-package-layout-after-freeze","type":"architecture","areas":["cli","architecture"],"release":"backlog","version":"","parent":"backlog","owner":"","kanban_lane":"backlog","kanban_summary":"After the contract freeze, assess whether decomposing the growing cmd/baha package would improve navigation and maintainability,…","kanban_status":"backlog","kanban_title":"CLI: assess package decomposition after the contract freeze","priority":"low","depends_on":[],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":[],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"a2abcf99b19e96febb786bdda5a801cafb3c6738e40f3ebd8984f4ea2a5cb68d"}
-->
