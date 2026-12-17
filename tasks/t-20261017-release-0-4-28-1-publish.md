---
id: t-20261017-release-0-4-28-1-publish
type: acceptance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: publish
parent: v0.4.28.1
owner: mcpdev80
priority: normal
depends_on: [t-20261017-release-0-4-28-1-qualify]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2180"]
sources: []
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49954165132", "https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28.1"]
kanban_status: closed
kanban_lane: closed
---

- [x] t-20261017-release-0-4-28-1-publish · v0.4.28.1 · Release: promote the validated candidate and deliver exact tagging commands #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2180](https://github.com/mcpdev80/baseharbor/pull/2180)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49954165132), [proof 2](https://github.com/mcpdev80/baseharbor/releases/tag/v0.4.28.1)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-qualify](t-20261017-release-0-4-28-1-qualify.md)  
**Required by:** [t-20261017-release-0-4-28-1-verify](t-20261017-release-0-4-28-1-verify.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2180](https://github.com/mcpdev80/baseharbor/pull/2180)  
**Source:** 
<!-- /generated:links -->

## Goal

Promote only approved content and provide the complete exact tagging command to the Maintainer.

## Scope and acceptance

- Require successful complete validation and separate Maintainer authorization for promotion/merge/publication. Verify current workflows, rulesets, exact content delta and candidate promotion constraints; no historical bypass.
- Use one reviewed release/promotion PR and the reviewed immutable candidate handoff. Reconcile main-only hotfixes and ongoing develop safely. Promote the approved tree rather than accidentally including later unqualified develop work.
- Verify the resulting main SHA/tree against the intended candidate directly using Git. No CI evidence verifier or inferred SHA equivalence.
- Before declaring this card complete, hand the Maintainer one complete ready-to-paste command block with the ACTUAL version, full approved main SHA and verified repository/remote. Include clean-state/identity checks, fetch, local+remote tag-absence guards, annotated tag on that exact SHA and explicit push of that tag only. No placeholders or moving target in the final handoff.
- Tag only after explicit authorization (or let the Maintainer run the delivered block). Never move an existing version tag. The normal release workflow executes the required reusable pre-release jobs on the exact tag, then handles images, binaries, checksums, release notes and provenance.
- Record release PR/main SHA, exact delivered command, tag/ref and publish run if authorized. A prepared tagging command is not proof the tag was pushed; publication verification belongs to the next card.

## Required checks

Direct Git candidate/published-tree checks, normal required jobs and immutable main/tag checks. No manifest or run-history re-verification.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#publish). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Not started. Record actual source SHAs, outcomes, authorization where required, evidence and remaining blockers; do not infer acceptance from card creation.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. Use maintenance/hotfix branch and actual v0.4.28.1 tag according to canonical release docs; no v0.4.28 tag rewrite, no unrelated develop promotion.

## Verified result

The authorized protected merge landed at `122186edd0d36ca7057b2e0aa729912ef5f0b9e6` with the exact qualified tree `0d40a7900d5e28babeabf1ae1b046fc999fbb5ff` and publication workflow blob `c44a3bf0ef30b9cc949522394d6e6cfa163bf17a`. The tag-only push created annotated tag object `d4c44e35f0ed36cdfd5c2b82850cfc7715902986`, which peels to that Main commit. The publication workflow selected the verified qualification run and published its artifacts. Historical triage entries retain their recorded dispositions. The targeted BF-01 through BF-05 behavior checks already recorded during preparation apply to the unchanged product paths. [Promotion](https://github.com/mcpdev80/baseharbor/pull/2180) · [Publication](https://github.com/mcpdev80/baseharbor/actions/runs/49954165132)

The executed block below is the audited tagging record. Its absence guards prevent replay once the tag exists.

```bash
cd /home/marcel/.codex/worktrees/hf04281-release-preparation/baseharbor
set -euo pipefail
test -z "$(git status --porcelain)"
test "$(git remote get-url origin)" = https://github.com/mcpdev80/baseharbor.git
git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main
test "$(git rev-parse origin/main)" = 122186edd0d36ca7057b2e0aa729912ef5f0b9e6
test "$(git rev-parse 'origin/main^{tree}')" = 0d40a7900d5e28babeabf1ae1b046fc999fbb5ff
test -z "$(git tag --list v0.4.28.1)"
test -z "$(git ls-remote origin refs/tags/v0.4.28.1 'refs/tags/v0.4.28.1^{}')"
git -c user.name='Marcel Pfingstgräf' -c user.email=22537373+mcpdev80@users.noreply.github.com tag -a v0.4.28.1 122186edd0d36ca7057b2e0aa729912ef5f0b9e6 -m 'BaseHarbor v0.4.28.1'
git push git@github.com:mcpdev80/baseharbor.git refs/tags/v0.4.28.1
git ls-remote origin refs/tags/v0.4.28.1 'refs/tags/v0.4.28.1^{}'
```
