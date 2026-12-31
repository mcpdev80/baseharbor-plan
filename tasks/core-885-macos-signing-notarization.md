# core-885 — signing and notarization

**Status:** planned / backlog · **Priority:** normal · **Release:** Unassigned · **Iteration:** Unassigned

## Goal

None recorded.

## Requirements and scope

**Original title:** macOS: signing and notarization

### Scope

Carried over from the source with minimal editing (headings demoted, checkboxes turned into plain bullets).

Parent: #818 · **Follow-up, not part of v0.4.29 #876**

### Context

v0.4.29 ships darwin arm64/amd64 artifacts **without notarization** (decision 2026-10-14, #876/#822):

- Go ad-hoc signs darwin/arm64 binaries at link time, so they run.
- The curl/Go-HTTP installation/update path must be qualified on a clean supported Mac, including actual quarantine/Gatekeeper behavior and checksum/provenance checks. Absence of a quarantine attribute is not publisher identity or a universal guarantee of execution.
- Qualify browser-downloaded artifact behavior separately and document observed Gatekeeper warnings/restrictions. v0.4.29 documents the qualified installer path and its unsigned/not-notarized distribution limits.

### Scope

- Apple Developer Program membership and a Developer ID Application certificate owned by the project.
- Release workflow: codesign with the hardened runtime, `notarytool submit --wait` and record the notarization result in the release evidence. Bare CLI binaries in a tar.gz cannot be stapled, so check whether a signed `.pkg`/zip distribution is needed.
- Secrets handling in `release.yml` without exposing signing material in logs or artifacts.
- Verify with `spctl --assess` and `codesign --verify --strict` on a clean Mac.
- Optional: Homebrew tap (separate decision).

## Dependencies

### Original published links

- **State:** backlog
- **Release:** [backlog](../releases/backlog.md)
- **Parent:** [core-818](../epics/core-818-host-platforms.md)
- **Depends on:** none
- **Owner:** unassigned
- **Priority:** not set
- **PRs:** none
- **Source:** [baseharbor#885](https://github.com/mcpdev80/baseharbor/issues/885)

### Dependencies and file ownership

- Unscheduled (`status/backlog`). Referenced source issues: none.

## Acceptance criteria

### Acceptance

- [ ] AC-001 — Browser-downloaded darwin artifact runs without a Gatekeeper override.
- [ ] AC-002 — Signing and notarization evidence is part of the release receipt.
- [ ] AC-003 — No signing secret leaks into logs or artifacts.

## Tests and verification

### Required checks

- To be defined when scheduled.

## Implementation and evidence

### Handoff

- Not scheduled.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "core-885"
card_number: "core-885"
project: "baseharbor"
card_short_title: "signing and notarization"
type: "feature"
areas: ["platform"]
iteration: null
card_kind: "product"
release: null
version: null
parent: "core-818"
owner: null
kanban_status: "planned"
kanban_lane: "backlog"
priority: "normal"
depends_on: []
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"mcpdev80/baseharbor#885","uri":"https://github.com/mcpdev80/baseharbor/issues/885"}]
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
extensions: {"legacy.baseharbor":{"id":"core-885","areas":["platform"],"type":"feature","release":"backlog","version":"","parent":"core-818","owner":"","kanban_lane":"backlog","kanban_summary":"","kanban_status":"backlog","kanban_title":"macOS: signing and notarization","depends_on":[],"repos":["mcpdev80/baseharbor"],"prs":[],"sources":["mcpdev80/baseharbor#885"],"source_updated":"2026-10-15T16:49:12Z","labels":["kind/feature","area/compatibility","area/artifacts","status/backlog"],"blocker":"","resolution":"","evidence":[]},"legacy.source-sha256":"2fea7a7830faceacdc83d7b6b1961c82155fbcea30111d306462ef6c4940fb58"}
-->
