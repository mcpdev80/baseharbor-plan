# 0427-006 — complete ecosystem readiness

**Status:** blocked / blocked · **Priority:** normal · **Release:** v0.4.27 · **Iteration:** Unassigned

## Goal

Prepare the v0.4.27 ecosystem release-readiness dossier while implementation progress is tracked by its own CardBoard tasks and epics. This stage does not accept or qualify unfinished features.

## Requirements and scope

**Original title:** v0.4.27 · Pre-release: complete ecosystem readiness and candidate preparation

## Dependencies

### Original published links

- **State:** blocked
- **Release:** [v0.4.27](../releases/v0.4.27.md) (v0.4.27)
- **Depends on:** [t-20261017-release-0-4-27-updates](t-20261017-release-0-4-27-updates.md)
- **Required by:** [t-20261017-release-0-4-27-qualify](t-20261017-release-0-4-27-qualify.md)
- **Owner:** unassigned
- **Priority:** normal
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; complete release-scope acceptance is required by Qualify, not duplicated as direct Prepare dependencies.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — At the release-window begin marker, verify candidate Core `scripts/pr-gate-map-v1.json` has `release: v0.4.27`. A mismatch is a red flag and blocks Prepare until the map label and catalog regression are reconciled in the reviewed candidate; record the exact Core SHA and observed label.
- [ ] AC-002 — Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- [ ] AC-003 — Inventory outstanding implementation/CI/docs/consumer tasks from the release scope, existing CardBoard views and epics. Document release-note/epic criteria and deferred or waived test debts; all required work must be accepted before release qualification.
- [ ] AC-004 — Complete implementation/security/ownership/standards and CLI/JSON/MCP parity for the v0.4.27 Core + Demo scope; prove the developer-workstation-to-Core-VM journey on supported Docker/Podman runtimes. Console/Grafana and separate runtime Connector compatibility are v0.4.28 scope.
- [ ] AC-005 — Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- [ ] AC-006 — Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- [ ] AC-007 — Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Tests and verification

### Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Implementation and evidence

### Mandatory CI test-routing audit (Owner decision 2026-11-07)

Before declaring preparation complete, require a test-to-check-to-trigger matrix for every new or modified v0.4.27 regression, including accepted Core and Demo cards in this release scope. The matrix must establish actual package discovery, native Docker and rootless Podman/Quadlet execution where supported, real external prerequisites, and explicit develop-acceptance or release gate registration. A new test with no executable CI route or a silent skip blocks qualification. Use [the current audit](../evidence/v0.4.27-ci-test-routing-audit-2026-11-07.md); coordinate implementation with the assigned [CI-lanes owner](t-20261018-r27-ci-lanes.md). Do not modify that worker's files from this release-preparation task.

The candidate release catalog presently lacks v0.4.27 registration; prepare the mapping without assuming publication. This card authorizes no release workflow execution, tag, promotion or publication.

### Handoff

2026-11-07: Preparation started with a read-only audit. Verified missing `docs/releases/v0.4.27.md` and `docs/releases/v0.4.27.demo-ref` on product develop, plus incomplete release scope and missing final Core+Demo candidate qualification. See `evidence/v0.4.27-prepare-2026-11-07.md`.

2026-11-12: Confirmed v0.4.27 is still **unreleased** (GitHub latest is v0.4.26) and inventoried the four fetched source tips. The exact-source preflight fails because Demo's `baseharbor-core.ref` is not the current Core candidate; Console and Connector manifests remain on the 0.4.26 matrix. Release documentation PRs remain open Draft; BaseHarbor #1522 is conflicting. Strict EN/DE MkDocs builds passed on its draft head, but the full documentation audit found a fenced-command parity mismatch in the workstation guide; no candidate Pages run/deployment exists. Candidate refs must be updated only after implementation/consumer acceptance settles. See `evidence/v0.4.27-prepare-2026-11-12.md` for exact SHAs and the next sequence. No full pre-release, release jobs, tags, promotion, Pages publication, or product source changes were made. Preparation remains active and incomplete.

owner-direktive 2026-11-07: release-vorbereitung FORTSETZEN aber NICHT veroeffentlichen (kein pre-release/tag/promotion bis separate freigabe). umbrella; wartet auf rest der welle (117+ci-seam+118+003).

PR#1151 (prepare-branch) MERGED. Karte BLEIBT active gemaess owner-direktive 2026-11-07: release PREPARE ja, PUBLISH/TAG nein bis freigabe. Kein board-lie — GATE=owner publish.

PR#1151 prepare-branch MERGED. Karte NICHT in arbeit (kein worker) — wartet auf OWNER publish-freigabe (direktive prepare-ja/publish-nein) => wait, nicht active. trigger: owner publish-anweisung.


2026-11-13: Reconciled the current release cards and merged documentation. Core #1522 merged as `1cbfaefe24e19ed6110a0cc68eb8b9b869880e52`; Demo #129 merged as `530c64af8e8943db19d17a2552ef0fd6e7be3e84`. The selected implementation cards for workstation/user lifecycle, stage versions and Demo consent are accepted. Target policy presets are waiting; the broader docs card and user/team, local/remote runtime, and stage/promotion proofs remain open. Exact four-repository pins still do not form a v0.4.27 candidate: Demo points to an older Core SHA, while Console and Connector still declare v0.4.26. Keep Prepare active and Qualify waiting. See `evidence/v0.4.27-prepare-2026-11-13.md`; no release, tag or publication occurred.

### Kanban reconciliation — 2026-11-13

GitHub reports zero open implementation PRs in Core and Demo; Console #17 and Connector #23 are Draft release-note PRs. A full card audit found nine explicit waits where card history records acceptance still missing, one Ready task, 17 other Planned tasks behind prerequisites, and Prepare active. Several prior closed states were corrected because merged PRs or unrelated green jobs did not meet card-specific acceptance. See `evidence/v0.4.27-full-card-audit-2026-11-13.md`.

### Full v0.4.27 card audit — 2026-11-13

After scope correction, 181 cards remain in v0.4.27: 135 accepted, 20 superseded, 2 dropped and 24 open. Open: Prepare active, six Wait, one Ready and 16 other Planned tasks. Connector acceptance moved to v0.4.28, and the Keycloak destroy card was restored to accepted after verifying its passing native Docker/Podman test. Current Core+Demo source heads do not form an immutable compatible candidate: Demo still pins an older Core SHA. Console #17 and Connector #23 are outside v0.4.27 scope. The latest Core Docker/Podman develop workflows passed selection but skipped the runtime cells. v0.4.27 remains unqualified and unpublished. Full details and exact heads are in [the full audit](../evidence/v0.4.27-full-card-audit-2026-11-13.md).

### Maintainer scope correction — 2026-11-13

The selected v0.4.27 journey is the developer workstation connecting to Core on a Docker/Podman VM, then deploying and managing the Demo through that Core. The VM Core manages its own runtime; no separate Connector daemon is involved. Connector enrollment/remote-node acceptance and Console/Grafana are v0.4.28. The candidate matrix is Core + Demo only. See [the corrected full audit](../evidence/v0.4.27-full-card-audit-2026-11-13.md).

### Historical stage reconciliation — 2026-12-03

- The published tag `v0.4.27` was published on 2026-11-17 and resolves to `6c40fab4de9a611bc8da2e834417427a83c01ca5`; the [GitHub Release](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27) is public. This stage's required accepted readiness dossier and exact release-window catalog/source/test record were not established before publication.
- The later tag and published artifacts do not retroactively satisfy Prepare. No readiness PASS is claimed. Keep the card blocked for explicit Owner disposition of this historical gate gap; retain the published tag at the recorded commit and the existing downstream dependency on this stage.
- Preserve the former ghost-claim demotion: this hold is not a worker assignment, and reactivation requires review worker/Owner direction.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-release-0-4-27-prepare"
card_number: "0427-006"
project: "baseharbor"
card_short_title: "complete ecosystem readiness"
type: "gate"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.27"
version: "v0.4.27"
parent: "v0.4.27"
owner: null
kanban_status: "blocked"
kanban_lane: "blocked"
priority: "normal"
depends_on: ["t-20261017-release-0-4-27-updates"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-07.md","uri":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-07.md"},{"id":"SRC-002","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-12.md","uri":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-12.md"},{"id":"SRC-003","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-13.md","uri":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-13.md"},{"id":"SRC-004","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-full-card-audit-2026-11-13.md","uri":"https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-full-card-audit-2026-11-13.md"}]
early: false
blocker: "The historical Prepare stage is incomplete. Its required evidence is still missing."
wait_reason: null
resolution: null
evidence: [{"id":"E-001","kind":"observation","source_id":"SRC-001","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-002","kind":"observation","source_id":"SRC-002","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-003","kind":"observation","source_id":"SRC-003","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-004","kind":"observation","source_id":"SRC-004","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."}]
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-007":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-27-prepare","card_number":"0427-006","card_short_title":"complete ecosystem readiness","type":"acceptance","areas":["release"],"release":"v0.4.27","version":"v0.4.27","release_stage":"prepare","parent":"v0.4.27","owner":"","kanban_lane":"blocked","kanban_summary":"Prepare the v0.4.27 ecosystem release-readiness dossier while implementation progress is tracked by its own CardBoard tasks and…","kanban_status":"blocked","kanban_title":"0427-006 · complete ecosystem readiness","priority":"normal","depends_on":["t-20261017-release-0-4-27-updates"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo"],"prs":[],"sources":[],"blocker":"The historical Prepare stage is incomplete. Its required evidence is still missing.","resolution":"","evidence":["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-07.md","https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-12.md","https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-prepare-2026-11-13.md","https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/v0.4.27-full-card-audit-2026-11-13.md"],"wait_reason":""},"legacy.source-sha256":"d19f3430dbc4a514eb524ca760c58d89967ac58fee160a06b3ce4008fde77b34"}
-->
