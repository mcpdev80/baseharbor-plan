# 0805-001 — establish CLI, agent and

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.8.x · **Iteration:** Unassigned

## Goal

Make Kubernetes as usable through BaseHarbor by humans and generic coding agents as the Compose reference runtime.

The user or agent should not need Kubernetes expertise for normal BaseHarbor operations.

## Requirements and scope

**Original title:** Kubernetes: establish CLI, agent and developer parity

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

### Agent-native parity

The BaseHarbor MCP/JSON control surface frozen in v0.5 must cover the complete supported Kubernetes lifecycle through the same semantic operations.

A generic coding agent must be able to:

```text
discover
inspect
plan
preflight
apply/up
status
doctor
diagnose
update
backup
restore
drift/repair
destroy
```

where those operations are supported.

No generic shell/kubectl/Helm execution tool is added to MCP.

### Safety

Machine operations preserve:

- read-only/mutating/destructive classification;
- confirmation/approval semantics;
- target identity validation;
- policy;
- ownership;
- secret safety;
- preflight;
- verification;
- evidence.

### Human DX

The normal human path remains sparse and runtime-neutral.

BaseHarbor should translate Kubernetes failures into actionable BaseHarbor concepts first, while preserving technical detail for diagnosis.

Examples:

- missing permission -> operation/resource/feature;
- admission rejection -> platform policy;
- route rejected -> exposure unavailable;
- image pull failure -> artifact/runtime verification;
- unsatisfied guarantee -> requested guarantee + missing evidence/capability.

### No Kubernetes questionnaire

Do not force users to understand or supply Kubernetes-specific fields in portable application intent.

Advanced deployment/operator configuration remains available outside the app contract.

### BaseHarbor-first tool experience

The normal human or agent workflow operates BaseHarbor, not the underlying implementation tools.

Users/agents should not need normal-path commands such as:

- `kubectl`;
- `argocd`;
- Flux-specific CLIs;
- Helm;
- provider-native infrastructure CLIs.

`baha`, JSON and MCP remain the primary lifecycle surfaces.

Native UIs/CLIs remain available to platform engineers and experts for drill-down, administration and troubleshooting. BaseHarbor hides operational complexity, not operational capability.

## Dependencies

### Original published links

- **State:** waiting
- **Release:** [v0.8.x](../releases/v0.8.x.md) (v0.8.5)
- **Depends on:** [core-313](core-313-kubernetes-complete-app-lifecycle.md), [core-315](core-315-kubernetes-backup-disaster-recovery.md), [core-316](core-316-kubernetes-observability-diagnostics-evidence.md), [core-317](core-317-kubernetes-updates-migration-recovery.md), [t-20261017-release-0-8-5-updates](t-20261017-release-0-8-5-updates.md)
- **Required by:** [core-319](core-319-kubernetes-production-hardening-conformance.md), [core-320](core-320-acceptance-complete-kubernetes-support.md)
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#318](https://github.com/mcpdev80/baseharbor/issues/318)

### Dependencies and file ownership

- Depends on core-313, core-315, core-316, core-317.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Generic coding agent completes the full supported Kubernetes lifecycle through MCP/JSON.
- [ ] AC-002 — No raw kubectl/Helm/shell fallback is required for normal BaseHarbor operations.
- [ ] AC-003 — Safety/confirmation semantics match human CLI behavior.
- [ ] AC-004 — Target mismatch and destructive actions fail closed.
- [ ] AC-005 — Machine output remains secret-safe.
- [ ] AC-006 — Human errors are actionable BaseHarbor-first diagnostics.
- [ ] AC-007 — Portable application configuration remains sparse and runtime-neutral.
- [ ] AC-008 — Documentation follows `docs/DEVELOPMENT_GUIDELINES.md`.

## Tests and verification

### Required checks

- Economical validation per `docs/DEVELOPMENT_GUIDELINES.md`. The [standard pre-release gate](../releases/v0.5.x.md#standard-pre-release-gate) applies to this patch release.

## Implementation and evidence

### Handoff

- Not started (future release).

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "core-318"
card_number: "0805-001"
project: "baseharbor"
card_short_title: "establish CLI, agent and"
type: "feature"
areas: ["kubernetes"]
iteration: null
card_kind: "product"
release: "v0.8.x"
version: "v0.8.5"
parent: "v0.8.x"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["core-313","core-315","core-316","core-317","t-20261017-release-0-8-5-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#318","uri":"https://github.com/mcpdev80/baseharbor/issues/318"}]
early: false
blocker: null
wait_reason: "Unaccepted prerequisites in the published BaseHarbor plan: core-313, core-315, core-316, core-317, t-20261017-release-0-8-5-updates"
resolution: null
evidence: []
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-008":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"core-318","card_number":"0805-001","card_short_title":"establish CLI, agent and","areas":["kubernetes"],"type":"feature","release":"v0.8.x","version":"v0.8.5","parent":"v0.8.x","owner":"","kanban_lane":"planned","kanban_summary":"Make Kubernetes as usable through BaseHarbor by humans and generic coding agents as the Compose reference runtime.","kanban_status":"planned","kanban_title":"0805-001 · establish CLI, agent and","depends_on":["core-313","core-315","core-316","core-317","t-20261017-release-0-8-5-updates"],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#318"],"source_updated":"2026-10-15T16:52:29Z","labels":["kind/feature","area/kubernetes","area/mcp","area/dx"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"1e4560a59450500855befbb23a720f2cea63949d7729a0f52db88cd25766c653"}
-->
