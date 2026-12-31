# 0431-009 — prove stable runtime ownership

**Status:** blocked / blocked · **Priority:** high · **Release:** v0.4.31 · **Iteration:** Unassigned

## Goal

Resolve the [v0.4.31 Kubernetes architecture proof](../releases/v0.4.31.md#boundaries-to-prove) and satisfy the [v0.5 pre-freeze architecture gate](../releases/v0.5.x.md#pre-freeze-architecture-gate). Historical proof [baseharbor#616](https://github.com/mcpdev80/baseharbor/pull/616) is the comparison point.

## Requirements and scope

**Original title:** Prove stable deployment ownership at the runtime boundary

## Dependencies

### Original published links

- **State:** blocked
- **Release:** [v0.4.31](../releases/v0.4.31.md)
- **Depends on:** [t-20261017-release-0-4-31-updates](t-20261017-release-0-4-31-updates.md)
- **Owner:** unassigned
- **Priority:** high
- **PRs:** [baseharbor#2257](https://github.com/mcpdev80/baseharbor/pull/2257)
- **Source:**

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Carry the existing stable DeploymentID through the semantic runtime workload and lifecycle requests, or prove an equivalent stable per-deployment ownership binding for every read and mutation using the current protocol.
- [ ] AC-002 — Preserve the existing portable Application Intent and Target model. Keep scope interpretation and resource UID checks in the adapter.
- [ ] AC-003 — Prove two deployments of the same ApplicationID and Environment in a shared scope stay distinct. Observe and withdraw one without affecting the other. Fail closed on absent, foreign or mismatched ownership and failed final inventory reads.
- [ ] AC-004 — Provide the exact candidate SHA, executable regression and mandatory CI result. Re-evaluate the proof on the final acceptance head.

## Tests and verification

### Test binding

Normal package auto-discovery applies to focused Go regression coverage when the fix is implemented. The architecture proof is a manually invoked namespace smoke with an isolated fixture and a read-only contract witness. It introduces no product CI gate or production provider.

## Implementation and evidence

### Reproduction

Create two existing Core `DeploymentIdentity` values for the same stable ApplicationID and Environment under different Targets. Bind both Targets to the same runtime endpoint and existing scope. The current external Runtime Provider `ObserveRequest` and `DestroyRequest` identify the workload by application, environment and scope. Even if application is populated with the stable ApplicationID, those selectors collide while the Core DeploymentIDs differ. The mutation idempotency key cannot disambiguate observations.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261226-r31-runtime-deployment-ownership"
card_number: "0431-009"
project: "baseharbor"
card_short_title: "prove stable runtime ownership"
type: "architecture"
areas: ["architecture","runtime"]
iteration: null
card_kind: "product"
release: "v0.4.31"
version: null
parent: "v0.4.31"
owner: null
kanban_status: "blocked"
kanban_lane: "blocked"
priority: "high"
depends_on: ["t-20261017-release-0-4-31-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: [{"repository":{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},"id":"2257","kind":"pr","head_revision":null,"merge_revision":null,"uri":"https://github.com/mcpdev80/baseharbor/pull/2257"}]
sources: [{"id":"SRC-001","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/pull/2257","uri":"https://github.com/mcpdev80/baseharbor/pull/2257"}]
early: false
blocker: "The documented runtime-provider handoff cannot distinguish two stable Deployments of the same application and environment in the same resolved scope."
wait_reason: null
resolution: null
evidence: [{"id":"E-001","kind":"observation","source_id":"SRC-001","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."}]
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261226-r31-runtime-deployment-ownership","card_number":"0431-009","card_short_title":"prove stable runtime ownership","areas":["architecture","runtime"],"type":"architecture","release":"v0.4.31","version":"","parent":"v0.4.31","priority":"high","owner":"","kanban_status":"blocked","depends_on":["t-20261017-release-0-4-31-updates"],"repos":["mcpdev80/baseharbor"],"prs":["mcpdev80/baseharbor#2257"],"sources":[],"blocker":"The documented runtime-provider handoff cannot distinguish two stable Deployments of the same application and environment in the same resolved scope.","resolution":"","evidence":["https://github.com/mcpdev80/baseharbor/pull/2257"],"kanban_title":"0431-009 · prove stable runtime ownership"},"legacy.source-sha256":"f5e80182ddf9d005f3ea91c212067c467cf445137cee1e3776df091443622150"}
-->
