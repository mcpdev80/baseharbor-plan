---
id: t-20261017-release-0-4-29-publish
card_number: "0429-012"
card_short_title: "promote the validated"
type: acceptance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: publish
parent: v0.4.29
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Promote only approved content and provide the complete exact tagging command to the Maintainer.
kanban_status: closed
kanban_title: "0429-012 · promote the validated"
priority: normal
depends_on: [t-20261017-release-0-4-29-qualify]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2258"]
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2258", "https://github.com/mcpdev80/baseharbor/commit/ded728e6aaaf97476d88878800a82858b540e0ac", "https://github.com/mcpdev80/baseharbor/actions/runs/52086453890"]
---

- [x] t-20261017-release-0-4-29-publish · v0.4.29 · Release: promote the validated candidate and deliver exact tagging commands #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2258](https://github.com/mcpdev80/baseharbor/pull/2258)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2258), [proof 2](https://github.com/mcpdev80/baseharbor/commit/ded728e6aaaf97476d88878800a82858b540e0ac), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/52086453890)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [t-20261017-release-0-4-29-qualify](t-20261017-release-0-4-29-qualify.md)  
**Required by:** [t-20261017-release-0-4-29-verify](t-20261017-release-0-4-29-verify.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2258](https://github.com/mcpdev80/baseharbor/pull/2258)  
**Source:** 
<!-- /generated:links -->

## Goal

Promote only approved content and provide the complete exact tagging command to the Maintainer.

## Scope and acceptance

- Require successful complete validation and separate Maintainer authorization for promotion/merge/publication. Verify current workflows, rulesets, exact content delta and candidate promotion constraints; no historical bypass. Explicitly require 0429-013's mandatory bounded final Docker/rootless Podman developer-journey acceptance and the one normal complete hosted qualification accepted for the same frozen Core/Demo candidate, with all existing required native gate evidence actually executed and passed. If the integrated candidate or required scope changes, return to readiness/qualification before promotion. No tag or publication from earlier exploratory QA, an aggregate green check or partial/previous-candidate evidence.
- Use one reviewed release/promotion PR and the reviewed immutable candidate handoff. Reconcile main-only hotfixes and ongoing develop safely. Promote the approved tree rather than accidentally including later unqualified develop work.
- Verify the resulting main SHA/tree against the intended candidate directly using Git. No CI evidence verifier or inferred SHA equivalence.
- Before declaring this card complete, hand the Maintainer one complete ready-to-paste command block with the ACTUAL version, full approved main SHA and verified repository/remote. Include clean-state/identity checks, fetch, local+remote tag-absence guards, annotated tag on that exact SHA and explicit push of that tag only. No placeholders or moving target in the final handoff.
- Tag only after explicit authorization (or let the Maintainer run the delivered block). Never move an existing version tag. The normal release workflow executes the required reusable pre-release jobs on the exact tag, then handles images, binaries, checksums, release notes and provenance.
- Verify that the exact frozen release tree contains correct v0.4.29 version/changelog, human release notes, EN/DE documentation and matching Demo pin before promotion; preserve actual normal publication of required binaries/archives, checksums/provenance, container images and Pages. Do not activate v0.4.30.
- Record release PR/main SHA, exact delivered command, tag/ref and publish run if authorized. A prepared tagging command is not proof the tag was pushed; publication verification belongs to the next card.

## Required checks

Direct Git candidate/published-tree checks, normal required jobs and immutable main/tag checks. No manifest or run-history re-verification.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#publish). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Use the single promotion PR and its normal checks. Do not merge from a chat summary or repeat an already accepted product review; promotion is a separate release decision. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

The Maintainer explicitly authorized promotion on 2026-12-27 after the protected qualification passed. The [release-specific decision](../releases/v0.4.29.md#maintainer-promotion-decision--2026-12-27) removed the separate final physical repeat for this release. The protected Main check passed on Core `06903ecd36d387f235d900b77b842c5cc68edb3b`, tree `90bc66f332c30b7190e019bd54c32e351fad1e26`, with Demo `ba413661be50d76cc1a572defeffe84e8f1df16d`.

GitHub merged the sole promotion PR #2258 using its required squash method. Main commit `ded728e6aaaf97476d88878800a82858b540e0ac` has the exact qualified tree. The coordinator created and pushed annotated tag `v0.4.29` (object `7289bb72e0baf5f4eb096b7bf26ed572c4c26c8c`). GitHub readback confirmed its target and started the normal release workflow. The public release checks remain on 0429-015. [Promotion](https://github.com/mcpdev80/baseharbor/pull/2258) · [Tag](https://github.com/mcpdev80/baseharbor/tree/v0.4.29) · [Release workflow](https://github.com/mcpdev80/baseharbor/actions/runs/52086453890)

Tagging commands recorded for the maintainer. The version is already tagged, so the absence guards now stop the block.

```bash
set -euo pipefail
remote=https://github.com/mcpdev80/baseharbor.git
commit=ded728e6aaaf97476d88878800a82858b540e0ac
tag=v0.4.29
[ "$(git remote get-url origin)" = "$remote" ]
[ -z "$(git status --porcelain)" ]
git fetch --no-tags origin refs/heads/main
[ "$(git rev-parse FETCH_HEAD)" = "$commit" ]
[ "$(git rev-parse "$commit^{tree}")" = 90bc66f332c30b7190e019bd54c32e351fad1e26 ]
[ -z "$(git tag --list "$tag")" ]
[ -z "$(git ls-remote origin "refs/tags/$tag")" ]
git -c user.email=22537373+mcpdev80@users.noreply.github.com tag -a "$tag" -m 'BaseHarbor v0.4.29' "$commit"
git push origin "refs/tags/$tag:refs/tags/$tag"
```
