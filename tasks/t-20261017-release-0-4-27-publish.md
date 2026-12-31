# 0427-007 — promote the validated

**Status:** planned / waiting · **Priority:** normal · **Release:** v0.4.27 · **Iteration:** Unassigned

## Goal

Promote only approved content and provide the complete exact tagging command to the Maintainer.

## Requirements and scope

**Original title:** v0.4.27 · Release: promote the validated candidate and deliver exact tagging commands

## Dependencies

### Original published links

- **State:** wait
- **Release:** [v0.4.27](../releases/v0.4.27.md) (v0.4.27)
- **Depends on:** [t-20261017-release-0-4-27-qualify](t-20261017-release-0-4-27-qualify.md)
- **Required by:** [t-20261017-release-0-4-27-verify](t-20261017-release-0-4-27-verify.md)
- **Owner:** unassigned
- **Priority:** normal
- **PRs:** none
- **Source:**

### Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#publish). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Acceptance criteria

### Scope and acceptance

- [ ] AC-001 — Require successful complete validation and separate Maintainer authorization for promotion/merge/publication. Verify current workflows, rulesets, exact content delta and candidate promotion constraints; no historical bypass.
- [ ] AC-002 — Use one reviewed release/promotion PR and the reviewed immutable candidate handoff. Reconcile main-only hotfixes and ongoing develop safely. Promote the approved tree rather than accidentally including later unqualified develop work.
- [ ] AC-003 — Verify the resulting main SHA/tree against the intended candidate directly using Git. No CI evidence verifier or inferred SHA equivalence.
- [ ] AC-004 — Before declaring this card complete, hand the Maintainer one complete ready-to-paste command block with the ACTUAL version, full approved main SHA and verified repository/remote. Include clean-state/identity checks, fetch, local+remote tag-absence guards, annotated tag on that exact SHA and explicit push of that tag only. No placeholders or moving target in the final handoff.
- [ ] AC-005 — Tag only after explicit authorization (or let the Maintainer run the delivered block). Never move an existing version tag. The normal release workflow executes the required reusable pre-release jobs on the exact tag, then handles images, binaries, checksums, release notes and provenance.
- [ ] AC-006 — Record release PR/main SHA, exact delivered command, tag/ref and publish run if authorized. A prepared tagging command is not proof the tag was pushed; publication verification belongs to the next card.

## Tests and verification

### Required checks

Direct Git candidate/published-tree checks, normal required jobs and immutable main/tag checks. No manifest or run-history re-verification.

## Implementation and evidence

### Handoff

- 2026-11-14 (mission-closeout27, review-pending act): promotion not authorized and prerequisites unmet — PR #1574 is CONFLICTING against main (478 conflicted paths, all .github/** = Owner scope), validation missing, pinned Demo SHA unreachable. No tag/Release/publication executed (frozen scope). Ready-to-paste guards and the post-merge block recipe are in the dossier; the final actual-SHA block needs the authorized promotion merge first. Full dossier: [round-1](../evidence/r27-closeout-2026-11-14/round-1.md). Review state deferred: schema requires a card PR (plan.py:417); no admissible product PR exists for this acceptance card.

### Verified publication event — 2026-12-03

- The annotated tag object `d940246080791d926780da0b0df32114603b119b` points to source commit `6c40fab4de9a611bc8da2e834417427a83c01ca5`. The public [GitHub Release](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27) is neither draft nor prerelease and lists `baseharbor_linux_amd64.tar.gz` (SHA-256 `0a7aac55a16adfdc7966bbc656eb23044b8436b5d51ff3f10efd0709b5823c27`), `baseharbor_linux_arm64.tar.gz` (SHA-256 `16e2791343d5de42d03e425f70bf3e60787d9abc2d1d3fe1112efbe85bafb8b2`) and `checksums.txt` (SHA-256 `1f92a6c1d7ca7c2d197e77f7da1c9c84a0eefde78c4ed8f94d57e5e970edf708`). The [tag tree](https://github.com/mcpdev80/baseharbor/tree/v0.4.27) is the published source witness. The published OCI attestation identifies publication run `43991839986`; its Actions page currently returns HTTP 404. The live Release page and published tag tree remain reachable evidence for the publication event.
- This proves the publication event, not that its required predecessor was accepted or its authorization/validation criteria were met. Leave status `wait`, retain dependency on Qualify, and preserve the historical gate deviation. Do not rewrite or move the tag.

## Human decisions and notes

None recorded.

## AI observations and handoff

None recorded.

## System events

None recorded.

---

<!-- kanban-metadata
schema_version: "1.0"
id: "t-20261017-release-0-4-27-publish"
card_number: "0427-007"
project: "baseharbor"
card_short_title: "promote the validated"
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
depends_on: ["t-20261017-release-0-4-27-qualify"]
repos: [{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor","display_name":"mcpdev80/baseharbor"},{"provider":"git","instance_id":"github.com","repository_id":"mcpdev80/baseharbor-demo","display_name":"mcpdev80/baseharbor-demo"}]
prs: []
sources: [{"id":"SRC-001","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27","uri":"https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27"},{"id":"SRC-002","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/tree/v0.4.27","uri":"https://github.com/mcpdev80/baseharbor/tree/v0.4.27"},{"id":"SRC-003","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/actions/workflows/release.yml","uri":"https://github.com/mcpdev80/baseharbor/actions/workflows/release.yml"},{"id":"SRC-004","kind":"forge","ref":"https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime","uri":"https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime"}]
early: false
blocker: null
wait_reason: "Publication actually occurred on 2026-11-17: the published tag v0.4.27 resolves to 6c40fab4de9a611bc8da2e834417427a83c01ca5, with a public GitHub Release and linux/amd64, linux/arm64, and checksum assets. This records the event only. Required predecessor 0427-008 has no accepted complete pre-release qualification, so the Publish card validation and authorization criteria remain unmet; do not close it or infer acceptance from the existing tag."
resolution: null
evidence: [{"id":"E-001","kind":"observation","source_id":"SRC-001","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-002","kind":"observation","source_id":"SRC-002","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-003","kind":"observation","source_id":"SRC-003","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."},{"id":"E-004","kind":"observation","source_id":"SRC-004","observed_at":null,"outcome":"unknown","verification":"reported","criterion_ids":[],"detail":"Historical reference preserved from BaseHarbor plan; outcome and timestamp not independently verified."}]
merge_heads: []
acceptance_results: {"AC-001":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-002":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-003":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-004":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-005":{"status":"pending","evidence_ids":[],"mandatory":true},"AC-006":{"status":"pending","evidence_ids":[],"mandatory":true}}
verification: {"ci_status":"pending","review_status":"pending","test_status":"pending"}
created_at: null
updated_at: null
extensions: {"legacy.baseharbor":{"id":"t-20261017-release-0-4-27-publish","card_number":"0427-007","card_short_title":"promote the validated","type":"acceptance","areas":["release"],"release":"v0.4.27","version":"v0.4.27","release_stage":"publish","parent":"v0.4.27","owner":"","kanban_lane":"wait","kanban_summary":"Promote only approved content and provide the complete exact tagging command to the Maintainer.","kanban_status":"wait","kanban_title":"0427-007 · promote the validated","priority":"normal","depends_on":["t-20261017-release-0-4-27-qualify"],"repos":["mcpdev80/baseharbor","mcpdev80/baseharbor-demo"],"prs":[],"sources":[],"blocker":"","wait_reason":"Publication actually occurred on 2026-11-17: the published tag v0.4.27 resolves to 6c40fab4de9a611bc8da2e834417427a83c01ca5, with a public GitHub Release and linux/amd64, linux/arm64, and checksum assets. This records the event only. Required predecessor 0427-008 has no accepted complete pre-release qualification, so the Publish card validation and authorization criteria remain unmet; do not close it or infer acceptance from the existing tag.","resolution":"","evidence":["https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.27","https://github.com/mcpdev80/baseharbor/tree/v0.4.27","https://github.com/mcpdev80/baseharbor/actions/workflows/release.yml","https://github.com/mcpdev80/baseharbor/pkgs/container/baseharbor-runtime"]},"legacy.source-sha256":"295bbcfd49fbcb828d7705c07fa3163af23bf2fe644cd8477db873e0238a953b"}
-->
