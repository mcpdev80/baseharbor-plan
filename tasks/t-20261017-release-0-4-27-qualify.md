# 0427-008 — complete required candidate

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.4.27 · **Iteration:** Unassigned

## Goal

Obtain complete release-boundary validation for the frozen candidate.

## Requirements and scope

**Original title:** v0.4.27 · Pre-release: complete required candidate checks

## Dependencies

### Original published links

- **State:** wait
- **Release:** [v0.4.27](../releases/v0.4.27.md) (v0.4.27)
- **Depends on:** [t-20261017-release-0-4-27-prepare](t-20261017-release-0-4-27-prepare.md)
- **Required by:** [t-20261017-release-0-4-27-publish](t-20261017-release-0-4-27-publish.md)
- **Owner:** unassigned
- **Priority:** normal
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#qualify). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — Require accepted preparation and explicit Maintainer authorization for the complete pre-release. Record that authorization and exact candidate/ecosystem matrix before dispatch.
- [ ] AC-002 — Use the existing pre-release workflow, canonical release requirements and original test owners. Inspect queued/running equivalent runs first; do not create a duplicate full run or a new proof system.
- [ ] AC-003 — Fix demonstrated failures and rerun only the failed or affected checks during diagnosis. Normal job results determine success; no manifests, evidence reuse or completed-run/job re-verification.
- [ ] AC-004 — Targeted/selected runs cover only their chosen scope. Complete validation executes every required test on the frozen ecosystem sources through normal workflow dependencies. No release-approved.json or other approval payload is required.
- [ ] AC-005 — Deliver exact approval origin, candidate/consumer SHAs, complete coverage, accepted exceptions if any and remaining failures. Do not claim release-ready with required coverage missing. No promotion or tagging under this card.

## Tests and verification

### Required checks

Normal required-job result checks and actual Docker/rootless Podman/consumer test execution. Not-required is justified, never synthetic PASS; no repeat whole matrix merely because one gate failed.

## Implementation and evidence

### Handoff

- 2026-11-14 (mission-closeout27, review-pending act): no complete pre-release run exists on any 0.4.27 candidate head; targeted run 43633496362 failed at fe018b97 and current head 385b0410 has no checks reported. Candidate not frozen (pinned Demo SHA 2494b05a only on open PR #160), pre-release source gate broken on main (PR #1576, .github/ routing = Owner), no Maintainer run authorization recorded. Full dossier: [round-1](../evidence/r27-closeout-2026-11-14/round-1.md). Review state deferred: schema requires a card PR (plan.py:417); no admissible product PR exists for this acceptance card.

### Release-state reconciliation — 2026-11-21

- The prior wait note described an unpublished candidate and is stale. GitHub now has tag `v0.4.27` at commit `6c40fab4de9a611bc8da2e834417427a83c01ca5`; the release workflow 43991839986 completed successfully and the published `baha version --json` reports version `0.4.27` and that exact commit.
- 0427-191 is accepted. 0427-189 was subsequently accepted when PR #1585 merged as `d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3`; it is not an outstanding prerequisite. Prepare 0427-006 remains incomplete, and no complete exact-source pre-release validation/authorization record has been established. The later publication run does not replace that required qualification. No qualification PASS is claimed.

### Historical qualification reconciliation — 2026-12-03

- The recorded release source is `6c40fab4de9a611bc8da2e834417427a83c01ca5`. The live [tag](https://github.com/mcpdev80/baseharbor/tree/v0.4.27), [GitHub Release](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27), and [release workflow definition](https://github.com/mcpdev80/baseharbor/actions/workflows/release.yml) establish the published source and release process; the attestation names publication run 43991839986, whose Actions page now returns HTTP 404. None of these establishes that the complete required Core+Demo pre-release matrix passed before publication.
- Keep this stage open. The missing historical qualification cannot be supplied by treating a post-publication workflow or provenance attestation as an earlier pre-release result. Retain the explicit Maintainer authorization and complete exact-source validation requirements; seek an Owner disposition for the historical gate gap rather than fabricating acceptance.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-release-0-4-27-qualify"
card_number: "0427-008"
project: "baseharbor"
card_short_title: "complete required candidate"
type: "gate"
areas: ["release"]
iteration: null
card_kind: "gate"
release: "v0.4.27"
version: "v0.4.27"
parent: "v0.4.27"
owner: null
kanban_status: "planned"
kanban_lane: "waiting"
priority: "normal"
depends_on: ["t-20261017-release-0-4-27-prepare"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27","uri":"https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27"},{"id":"SRC-002","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/tree/v0.4.27","uri":"https://github.com/mcpdev80/baseharbor/tree/v0.4.27"},{"id":"SRC-003","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/commit/d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3","uri":"https://github.com/mcpdev80/baseharbor/commit/d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3"},{"id":"SRC-004","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/pull/1585","uri":"https://github.com/mcpdev80/baseharbor/pull/1585"},{"id":"SRC-005","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/actions/workflows/release.yml","uri":"https://github.com/mcpdev80/baseharbor/actions/workflows/release.yml"},{"id":"SRC-006","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime","uri":"https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime"}]
early: false
blocker: null
wait_reason: "v0.4.27 was published at tag v0.4.27, currently pointing to 6c40fab4de9a611bc8da2e834417427a83c01ca5, but no complete exact-source pre-release qualification record was established before publication. Prepare 0427-006 remains historically incomplete, and the existing card evidence does not record explicit Maintainer authorization for a complete pre-release or a complete frozen Core+Demo validation result. 0427-189 is accepted (merged as d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3) and is not a blocker. Keep qualification open; do not infer PASS from the publication workflow or the later OCI attestation."
resolution: null
evidence: [{"id":"E-001","kind":"observation","source_id":"SRC-001","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-002","kind":"observation","source_id":"SRC-002","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-003","kind":"observation","source_id":"SRC-003","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-004","kind":"observation","source_id":"SRC-004","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-005","kind":"observation","source_id":"SRC-005","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-006","kind":"observation","source_id":"SRC-006","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."}]
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-27-qualify","card_number":"0427-008","card_short_title":"complete required candidate","type":"acceptance","areas":["release"],"release":"v0.4.27","version":"v0.4.27","release_stage":"qualify","parent":"v0.4.27","owner":"","kanban_lane":"wait","kanban_summary":"Obtain complete release-boundary validation for the frozen candidate.","kanban_status":"wait","kanban_title":"0427-008 · complete required candidate","priority":"normal","depends_on":["t-20261017-release-0-4-27-prepare"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo"],"prs":[],"sources":[],"blocker":"","wait_reason":"v0.4.27 was published at tag v0.4.27, currently pointing to 6c40fab4de9a611bc8da2e834417427a83c01ca5, but no complete exact-source pre-release qualification record was established before publication. Prepare 0427-006 remains historically incomplete, and the existing card evidence does not record explicit Maintainer authorization for a complete pre-release or a complete frozen Core+Demo validation result. 0427-189 is accepted (merged as d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3) and is not a blocker. Keep qualification open; do not infer PASS from the publication workflow or the later OCI attestation.","resolution":"","evidence":["https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27","https://github.com/mcpdev80/baseharbor/tree/v0.4.27","https://github.com/mcpdev80/baseharbor/commit/d1acf3f31a360cd2a5e0ebaed1c70ccdd7957cf3","https://github.com/mcpdev80/baseharbor/pull/1585","https://github.com/mcpdev80/baseharbor/actions/workflows/release.yml","https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime"]},"legacy.source-sha256":"83d97796e70e0575200a47b40ba6cdcab3cc21d00ce24000507c4dee2cdeb667"}
-->
