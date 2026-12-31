# 0428-235 — catalog and planner

**Status:** planned / backlog · **Priority:** high · **Release:** Unassigned · **Iteration:** Unassigned

## Goal

After 0428-355 reaches a stable terminal Plan state, determine whether edits to the native gate catalog/planner select the checks needed to validate those same mechanisms. Avoid duplicating 0428-355 evidence; report only remaining self-selection gaps against the resulting current develop.

## Requirements and scope

**Original title:** CI: catalog and planner self-change selects zero gates

### Scope

- Execution: read-only
- Inspect scripts/pr-native-gate-plan.py, scripts/pr-gate-plan.py, scripts/pr-gate-coverage.json, the relevant selector tests and the CI job that consumes their output, at one measured develop SHA after the 0428-355 dependency is accepted/closed.
- Trace the source paths changed by catalog/planner maintenance to selected validation/native checks and their triggers. Use existing PR evidence only; do not execute the planner or tests.
- No edits to scripts/**, .github/**, tests, CI, or PRs. This is a read-only diagnosis because those change surfaces are Owner-controlled.

## Dependencies

### Original published links

- **State:** backlog
- **Release:** [backlog](../releases/backlog.md)
- **Depends on:** [t-20261129-trusted-plan-additive-coverage](t-20261129-trusted-plan-additive-coverage.md)
- **Owner:** unassigned
- **Priority:** high
- **PRs:** none
- **Source:**

### Dependencies and file ownership



### Dependencies and file ownership

- Owned files or areas: none; inspect immutable source and existing evidence only.
- Shared files: none; no checkout or changes.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Exact develop SHA and file:line evidence for each relevant selector and route.
- [ ] AC-002 — State whether a catalog/planner self-change selects an executable check, and identify any empty/skipped route without treating it as proof.
- [ ] AC-003 — Recommend one narrow next step; no implementation or check run.

## Tests and verification

### Required checks



### Required checks

- Read-only diagnosis only. No local tests, Hosted CI, workflow dispatch, PR comments, or code edits.

## Implementation and evidence

### Handoff

After 0428-355 terminal disposition, perform a read-only diagnosis of any remaining catalog/planner self-selection gap on measured develop. Report source-to-check mapping, trigger, and any missing route; no edits/tests/CI/PR actions.

### Finding (2026-11-22, from the PR #1756 hop)

Head `ebb6c9434a6` (run `44992226702`, 0 failed) emitted `PR  Native gate plan` job `137115562373` with
matrix `{"include":[]}`. The candidate changes exactly four catalog/planner files
(`scripts/ci-native-pr-gate.sh`, `scripts/pr-gate-coverage.json`, `scripts/test_pre_release_runtime_reuse.py`,
  `scripts/validate-pr-gate-coverage.py`) and none of those paths has a `components` row - neither in base
`c463edf87ee` nor in the head - so path->gate selection picks nothing and `PR  Selected Runtime`
(`137115617859`) plus `PR  Native  matrix` (`137115597380`) stay skipped. Consequence: edits to the admission
machinery itself carry no native gate evidence.

Missing: catalog rows whose `affected_sources` cover those four paths plus `scripts/pr-gate-plan.py` and
`scripts/pr-native-gate-plan.py`, mapped to the validation/coverage gates.

Scope note: `scripts/**` is Owner scope (card 0428-209); a worker may only implement this after the Owner
unblocks the path. Analysis witness:
`evidence/r28-welle5-2026-11-22/gate-admission-census/hop-develop-c463edf8-w223.md`.

### Second finding (2026-11-22): the plan reads a LAGGING base pointer, not the trusted develop tip

`.github/workflows/ci.yml:501-505` resolves the catalog with `BASE_SHA = github.event.pull_request.base.sha`
(`ci.yml:495`). Measured base pointers vs develop tip `52a3c5446f4`: PR #1627 -> `8b9a8f50645` (03:36 UTC),
PR #1723 -> `c463edf87ee`, PR #1746 -> `82825e95a6f6`. All three predate the #1756 rows, so the planner loads the OLD
catalog and selects zero native runtime gates even when the PR head already contains the new develop - which is exactly
what run `44995034290` showed (`matrix {include:[]}`).

Checked and rejected: the 'missing from base' warning branch never fires - `scripts/pr-native-gate-plan.py` exists at
`1ff16925c4e`, `8b9a8f50645` and `c463edf87ee`; the warning text appears in logs only because the step echoes the whole
script.

Fix owner: `.github/workflows/ci.yml` is Owner scope. Options: (a) plan against the trusted `develop` head resolved
from the checkout instead of `pull_request.base.sha`; (b) advance the PR base pointer when a hop lands. Until then,
'green' for hopped PRs means their lifecycle jobs, not the native matrix - do not read an empty matrix as proof.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261122-native-plan-self-selection"
card_number: "0428-235"
project: "baseharbor"
card_short_title: "catalog and planner"
type: "task"
areas: ["ci"]
iteration: null
card_kind: "product"
release: null
version: null
parent: "backlog"
owner: null
kanban_status: "planned"
kanban_lane: "backlog"
priority: "high"
depends_on: ["t-20261129-trusted-plan-additive-coverage"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: []
early: false
blocker: null
wait_reason: null
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261122-native-plan-self-selection","card_number":"0428-235","card_short_title":"catalog and planner","type":"task","areas":["ci"],"release":"backlog","version":"","parent":"backlog","owner":"","tags":["#task","#release/backlog"],"kanban_status":"backlog","kanban_lane":"backlog","kanban_summary":"After 0428-355 reaches a stable terminal Plan state, determine whether edits to the native gate catalog/planner select the…","kanban_title":"0428-235 · catalog and planner","priority":"high","depends_on":["t-20261129-trusted-plan-additive-coverage"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":[],"blocker":"","wait_reason":"","resolution":"","evidence":[]},"legacy.source-sha256":"8eaf27f9a5246df197408c6eb843549fa73e8e886b81df176b3a5a5d6b726b10"}
-->
