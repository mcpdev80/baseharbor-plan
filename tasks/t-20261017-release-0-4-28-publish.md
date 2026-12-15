---
id: t-20261017-release-0-4-28-publish
card_number: "0428-004"
card_short_title: "promote the validated"
type: acceptance
areas: [release]
release: v0.4.28
version: v0.4.28
release_stage: publish
parent: v0.4.28
owner: ""
kanban_lane: planned
kanban_summary: Promote only approved content and provide the complete exact tagging command to the Maintainer.
kanban_status: planned
kanban_title: "0428-004 · promote the validated"
priority: normal
depends_on: [t-20261017-release-0-4-28-qualify]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-plan#359"]
sources: []
blocker: ""
resolution: ""
evidence: []
---

- [ ] t-20261017-release-0-4-28-publish · v0.4.28 · Release: promote the validated candidate and deliver exact tagging commands #task #release/v0-4-28 #status/planned #view/waiting #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Priority:** normal  
    **PR:** [baseharbor-plan#359](https://github.com/mcpdev80/baseharbor-plan/pull/359)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261017-release-0-4-28-qualify](t-20261017-release-0-4-28-qualify.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-qualify](t-20261017-release-0-4-28-qualify.md)  
**Required by:** [t-20261017-release-0-4-28-verify](t-20261017-release-0-4-28-verify.md)  
**Priority:** normal  
**PRs:** [baseharbor-plan#359](https://github.com/mcpdev80/baseharbor-plan/pull/359)  
**Source:** 
<!-- /generated:links -->

## Goal

Promote only approved content and provide the complete exact tagging command to the Maintainer.

## Scope and acceptance

- Require successful complete validation and separate Maintainer authorization for promotion/merge/publication. Verify current workflows, rulesets, exact content delta and candidate promotion constraints; no historical bypass.
- Use one reviewed release/promotion PR and the reviewed immutable candidate handoff. Reconcile main-only hotfixes and ongoing develop safely. Promote the approved tree rather than accidentally including later unqualified develop work.
- Verify the resulting main SHA/tree against the intended candidate directly using Git. No CI evidence verifier or inferred SHA equivalence.
- Before declaring this card complete, hand the Maintainer one complete ready-to-paste command block with the ACTUAL version, full approved main SHA and verified repository/remote. Include clean-state/identity checks, fetch, local+remote tag-absence guards, annotated tag on that exact SHA and explicit push of that tag only. No placeholders or moving target in the final handoff.
- Tag only after explicit authorization. Never move an existing version tag. Before the tag, verify the resulting main tree is exactly the qualified tree and that the promotion PR, head, target, Demo pin, checksum files, OCI archive and required provenance match. The frozen candidate must contain the selected v0.4.28 `.github/workflows/release.yml` and reusable `.github/workflows/pre-release.yml` blobs; do not identify the candidate by a moving `develop` ref. Qualification must have passed on the exact promotion-PR head with `PR · Main release checks` and produced `qualified-release-v0.4.28/qualified-release.json`, binding the tag, candidate commit/tree, Demo SHA, PR/target, and archive/runtime digests. The tag workflow verifies that manifest and promotes those same artifacts without a duplicate full run. A mismatch is a stop, not permission to rebuild or substitute older artifacts.
- Record release PR/main SHA, exact delivered command, tag/ref and publish run if authorized. A prepared tagging command is not proof the tag was pushed; publication verification belongs to the next card.

## Required checks

Direct Git candidate/published-tree and selected-workflow-blob checks, the exact successful promotion-PR qualification and its `qualified-release.json` bindings, normal required jobs, and immutable main/tag checks.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#publish). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Read-only preparation: [promotion workflow and delta checklist](../evidence/0428-004-promotion-workflow-delta-checklist.md) (protection rules, approvals, candidate/Main tree comparison, Main-only delta disposition, open tag block). The checklist authorizes no execution.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation. Read-only preparation completed: the qualified [promotion workflow and delta checklist](../evidence/0428-004-promotion-workflow-delta-checklist.md) is published with this card's Plan PR; execution remains blocked on accepted 0428-005 and separate explicit Maintainer authorization.

The [v0.4.28 binding recovery rule](../RELEASE_WORKFLOW.md#v0428-artifact-binding-recovery) specifically permits the tag workflow to recover run 49486185667 after verifying the required original jobs, exact recovery-only promotion tree and artifacts. The protected Main check and verified same-content publication remain mandatory.
