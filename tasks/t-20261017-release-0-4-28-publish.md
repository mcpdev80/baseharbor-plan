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
kanban_lane: closed
kanban_summary: Promote only approved content and provide the complete exact tagging command to the Maintainer.
kanban_status: closed
kanban_title: "0428-004 · promote the validated"
priority: normal
depends_on: [t-20261017-release-0-4-28-qualify]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor-plan#359"]
merge_heads: ["mcpdev80/baseharbor-plan#359@a223d1fa189d038ba8ec6e84a67a304baaeacf85"]
sources: []
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49498177030/job/152381737878", "https://github.com/mcpdev80/baseharbor/actions/runs/49499050355/job/152384776969", "https://github.com/mcpdev80/baseharbor/actions/runs/49499186813", "https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28"]
---

- [x] t-20261017-release-0-4-28-publish · v0.4.28 · Release: promote the validated candidate and deliver exact tagging commands #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor-plan#359](https://github.com/mcpdev80/baseharbor-plan/pull/359)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49498177030/job/152381737878), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49499050355/job/152384776969), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49499186813), [proof 4](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md) (v0.4.28)  
**Depends on:** [t-20261017-release-0-4-28-qualify](t-20261017-release-0-4-28-qualify.md)  
**Required by:** [t-20261017-release-0-4-28-verify](t-20261017-release-0-4-28-verify.md)  
**Owner:** unassigned  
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
- Tag only after explicit authorization. Never move an existing version tag. Verify the resulting Main tree, the promotion PR and exact head, the Demo pin, the archive checksums, and the OCI provenance before tagging. For v0.4.28 use the [approved recovery procedure](../RELEASE_WORKFLOW.md#v0428-artifact-binding-recovery): the protected focused promotion must verify the original qualification and bind the unchanged artifacts to the exact tagged recovery tree. Any qualification or artifact mismatch blocks publication.
- Record release PR/main SHA, exact delivered command, tag/ref and publish run if authorized. A prepared tagging command is not proof the tag was pushed; publication verification belongs to the next card.

## Required checks

Direct Git candidate-to-Main tree verification, selected workflow checks, the original successful qualification, the protected recovery check on the exact promotion head, and the immutable Main and tag checks.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#publish). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Read-only preparation: [promotion workflow and delta checklist](../evidence/0428-004-promotion-workflow-delta-checklist.md) (protection rules, approvals, candidate/Main tree comparison, Main-only delta disposition, open tag block). The checklist authorizes no execution.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Promotion and tag execution — 2026-12-15

The original product promotion [Core #2044](https://github.com/mcpdev80/baseharbor/pull/2044) merged as `807ca5e05016c1ebee1841796a9e40ce15f31d2d`. The follow-up protected [Core #2073](https://github.com/mcpdev80/baseharbor/pull/2073) corrected verification after the historical PR closed. Its [focused recovery](https://github.com/mcpdev80/baseharbor/actions/runs/49498177030/job/152381519616) and [required Main check](https://github.com/mcpdev80/baseharbor/actions/runs/49498177030/job/152381737878) passed on head `12b4ce577af73cce36bb829b27f37d9e2658d94e`. The full qualification job was skipped on this follow-up. Both its head and actual Main squash commit have tree `a0a80d256447e7927f4288f95f692dc3e16fa995`.

With the Maintainer's authorization, the exact tagged workflow's artifact resolver was run in read-only mode against the actual Main commit. It verified [original qualification 49486185667](https://github.com/mcpdev80/baseharbor/actions/runs/49486185667), source `1e50fd9e560758daa01632b22583ebf7b77e130c`, Demo `1dbe4f036a9fa15d9d67ae4c4b80aff75f450fa4`, both archive checksums, and the original signed OCI index and platform provenance.

The executed tag procedure was:

```bash
set -euo pipefail
main=7989ba873438814bcd0d9e541be00ff730cab9ef
tag=v0.4.28
test -z "$(git status --porcelain)"
test "$(git remote get-url origin)" = https://github.com/mcpdev80/baseharbor.git
test "$(git rev-parse HEAD)" = "$main"
test "$(git rev-parse 'HEAD^{tree}')" = a0a80d256447e7927f4288f95f692dc3e16fa995
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$main"
test -z "$(git tag --list "$tag")"
test -z "$(git ls-remote --tags origin "refs/tags/$tag")"
git -c user.email=22537373+mcpdev80@users.noreply.github.com tag -a "$tag" "$main" -m 'BaseHarbor v0.4.28'
git -c remote.origin.pushurl=git@github.com:mcpdev80/baseharbor.git push origin "refs/tags/$tag:refs/tags/$tag"
test "$(git cat-file -t "$tag")" = tag
test "$(git ls-remote --tags origin "refs/tags/$tag^{}" | cut -f1)" = "$main"
```

The public annotated tag object is `daa16cc07c46c8b5ff69bf1089f7cf979508204b`. [Publication run 49498404556](https://github.com/mcpdev80/baseharbor/actions/runs/49498404556) started from the exact tagged commit.


The tag-triggered run verified the tag and original build artifacts, then stopped at OCI attestation because the registry signing step could not access the credentials. Protected [Core #2074](https://github.com/mcpdev80/baseharbor/pull/2074) corrected the registry login on Main. Its [required Main check](https://github.com/mcpdev80/baseharbor/actions/runs/49499050355/job/152384776969) passed on head `c7e115caaa6731617794d672ff1f819520c65283`. The corrective workflow commit `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` is a direct child of the tagged product commit. It rechecked the original tag object before [publication recovery run 49499186813](https://github.com/mcpdev80/baseharbor/actions/runs/49499186813) was dispatched from protected Main. The tag was unchanged.

[GitHub Releases](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28) made the stable v0.4.28 release and its three download assets public at 08:39:20 UTC.
