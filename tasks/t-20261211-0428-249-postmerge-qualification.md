# 0428-432 — post-merge qualification

**Status:** planned / backlog · **Priority:** high · **Release:** Unassigned · **Iteration:** Unassigned

## Goal

Determine whether the merged 0428-249 implementation can satisfy its original exact-head qualification on the final #1812 commit, without changing product code. Do not start product work from this card.

## Requirements and scope

**Original title:** 0428-249: qualify merged runtime image fix

### Scope

- This card authorizes no CI dispatch, tests, product edits, PR changes, or merge. Await explicit owner authorization before requesting or running the fourteen Docker/Podman Light gates and PR Selected Checks against the merged candidate.
- If authorized, inspect only existing qualification evidence first. Any new gate dispatch must target and record an exact immutable commit SHA; no code changes are included.
- If any required check fails or the merged candidate cannot be qualified, return the exact failure evidence and a bounded separate product-fix request for plan review. Do not implement the fix in this card.

## Dependencies

### Original published links

- **State:** backlog
- **Release:** [backlog](../releases/backlog.md)
- **Depends on:** none
- **Owner:** unassigned
- **Priority:** high
- **PRs:** [baseharbor#1812](https://github.com/mcpdev80/baseharbor/pull/1812), [baseharbor#1837](https://github.com/mcpdev80/baseharbor/pull/1837)
- **Source:**

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Record whether each of the fourteen required Light gates and PR Selected Checks passed on the exact candidate SHA, with run links; or report the authorization/evidence gap that prevented qualification.
- [ ] AC-002 — No product change, PR merge, or product-worker dispatch is performed under this card.

## Tests and verification

None recorded.

## Implementation and evidence

None recorded.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261211-0428-249-postmerge-qualification"
card_number: "0428-432"
project: "baseharbor"
card_short_title: "post-merge qualification"
type: "test"
areas: ["ci","testing"]
iteration: null
card_kind: "evidence"
release: null
version: null
parent: "backlog"
owner: null
kanban_status: "planned"
kanban_lane: "backlog"
priority: "high"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: [{"repository":{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},"id":"1812","kind":"pr","head_revision":null,"merge_revision":null,"uri":"https://github.com/mcpdev80/baseharbor/pull/1812"},{"repository":{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},"id":"1837","kind":"pr","head_revision":null,"merge_revision":null,"uri":"https://github.com/mcpdev80/baseharbor/pull/1837"}]
sources: [{"id":"SRC-001","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/pull/1812","uri":"https://github.com/mcpdev80/baseharbor/pull/1812"},{"id":"SRC-002","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/commit/050379070fe8bebccbad4a3528e2b2e7078a7742","uri":"https://github.com/mcpdev80/baseharbor/commit/050379070fe8bebccbad4a3528e2b2e7078a7742"},{"id":"SRC-003","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/pull/1837","uri":"https://github.com/mcpdev80/baseharbor/pull/1837"},{"id":"SRC-004","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/commit/f7540e591609e0db6453e9b690fbb5d6686448a2","uri":"https://github.com/mcpdev80/baseharbor/commit/f7540e591609e0db6453e9b690fbb5d6686448a2"},{"id":"SRC-005","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/actions/runs/47239510691","uri":"https://github.com/mcpdev80/baseharbor/actions/runs/47239510691"}]
early: false
blocker: null
wait_reason: null
resolution: null
evidence: [{"id":"E-001","kind":"observation","source_id":"SRC-001","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-002","kind":"observation","source_id":"SRC-002","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-003","kind":"observation","source_id":"SRC-003","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-004","kind":"observation","source_id":"SRC-004","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-005","kind":"observation","source_id":"SRC-005","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."}]
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261211-0428-249-postmerge-qualification","card_number":"0428-432","card_short_title":"post-merge qualification","type":"review","areas":["ci","testing"],"release":"backlog","version":"","parent":"backlog","owner":"","kanban_owner_hold":"true","kanban_status":"backlog","kanban_lane":"backlog","kanban_summary":"Determine whether the merged 0428-249 implementation can satisfy its original exact-head qualification on the final #1812…","kanban_title":"0428-432 · post-merge qualification","priority":"high","depends_on":[],"repos":["mcpdev80/baseharbor"],"prs":["mcpdev80/baseharbor#1812","mcpdev80/baseharbor#1837"],"sources":[],"blocker":"","wait_reason":"","resolution":"","evidence":["https://github.com/mcpdev80/baseharbor/pull/1812","https://github.com/mcpdev80/baseharbor/commit/050379070fe8bebccbad4a3528e2b2e7078a7742","https://github.com/mcpdev80/baseharbor/pull/1837","https://github.com/mcpdev80/baseharbor/commit/f7540e591609e0db6453e9b690fbb5d6686448a2","https://github.com/mcpdev80/baseharbor/actions/runs/47239510691"],"kanban_scope":[],"kanban_acceptance":[],"kanban_followup_needed":""},"legacy.source-sha256":"b6228297c691264ae022a15488d5b78d54af3035c2c0571f0114fe0c4c07d80d"}
-->
