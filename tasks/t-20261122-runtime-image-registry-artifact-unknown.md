---
id: t-20261122-runtime-image-registry-artifact-unknown
card_number: 0428-249
card_short_title: light-runtime blob unknown
type: bug
areas: [ci, testing]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
superseded_by: t-20261211-0428-249-postmerge-qualification
kanban_summary: ""
kanban_title: 0428-249 · light-runtime blob unknown
priority: high
depends_on: [t-20261124-r28-release-candidate-testonly-binary]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1812", "mcpdev80/baseharbor#1837", "mcpdev80/baseharbor-plan#182"]
sources: []
blocker: ""
wait_reason: ""
resolution: superseded
evidence: [https://github.com/mcpdev80/baseharbor/pull/1812, https://github.com/mcpdev80/baseharbor/commit/050379070fe8bebccbad4a3528e2b2e7078a7742, https://github.com/mcpdev80/baseharbor/pull/1837, https://github.com/mcpdev80/baseharbor/commit/f7540e591609e0db6453e9b690fbb5d6686448a2, https://github.com/mcpdev80/baseharbor/actions/runs/47239510691, "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md", "https://github.com/mcpdev80/baseharbor-demo/pull/175", "https://github.com/mcpdev80/baseharbor/actions/runs/45944501306", "https://github.com/mcpdev80/baseharbor/actions/runs/46951656715", https://github.com/mcpdev80/baseharbor-demo/pull/179, https://github.com/mcpdev80/baseharbor-demo/actions/runs/47236135380, https://github.com/mcpdev80/baseharbor-demo/actions/runs/47236135380/job/144715649685, https://github.com/mcpdev80/baseharbor/actions/runs/47239510691, https://github.com/mcpdev80/baseharbor/actions/runs/47239510691/job/144727321097]
kanban_scope: [.github/workflows/pre-release-runtime-suite.yml]
kanban_acceptance: ["Continue only PR #1812 at its freshly observed head. Refresh develop and PR head before editing; preserve the one-file workflow boundary and the two approved runtime image archive reloads.", "Integrate current develop with a normal forward-only merge and push normally. Do not force-push, modify ci.yml, edit scripts, or add an optional-binary/build-from-source fallback.", "Run all 14 authorized Docker and Podman Light gates plus PR Selected Checks on the exact final PR head. Every required check must succeed on that head; skipped, failed, stale, or missing evidence blocks handoff.", "Record the exact head, base SHA, changed-file list, required-check results, and run URLs in the handoff. Do not merge or accept the PR."]
kanban_followup_needed: ""
---

- [x] t-20261122-runtime-image-registry-artifact-unknown · Light-runtime blob/manifest unknown root cause is not a scripts publish gap, it is .github workflow ordering plus a dangling acceptance.sh reference (owner decision) #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1812](https://github.com/mcpdev80/baseharbor/pull/1812), [baseharbor#1837](https://github.com/mcpdev80/baseharbor/pull/1837), [baseharbor-plan#182](https://github.com/mcpdev80/baseharbor-plan/pull/182)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1812), [proof 2](https://github.com/mcpdev80/baseharbor/commit/050379070fe8bebccbad4a3528e2b2e7078a7742), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1837), [proof 4](https://github.com/mcpdev80/baseharbor/commit/f7540e591609e0db6453e9b690fbb5d6686448a2), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47239510691), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-27/planpr-backlog-disposition.md), [proof 7](https://github.com/mcpdev80/baseharbor-demo/pull/175), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/45944501306), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/46951656715), [proof 10](https://github.com/mcpdev80/baseharbor-demo/pull/179), [proof 11](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47236135380), [proof 12](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47236135380/job/144715649685), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47239510691), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47239510691/job/144727321097)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** superseded  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261124-r28-release-candidate-testonly-binary](t-20261124-r28-release-candidate-testonly-binary.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1812](https://github.com/mcpdev80/baseharbor/pull/1812), [baseharbor#1837](https://github.com/mcpdev80/baseharbor/pull/1837), [baseharbor-plan#182](https://github.com/mcpdev80/baseharbor-plan/pull/182)  
**Source:** 
<!-- /generated:links -->

## Finding (0847d100 audit, develop 3cbb2bac  713aadd4)

`scripts/ci-local-oci-registry.sh` publish path is CORRECT (local docker+podman test: it tags, pushes blob+manifest, and oras resolves the sha256 digest; it only fails on the local-only unbound GITHUB_ENV/GITHUB_STEP_SUMMARY vars). So no scripts fix is warranted.

The 'blob/manifest unknown' seen by the light-runtime cells comes from causes outside `scripts/**`:
1. `.github/workflows/pre-release-runtime-suite.yml:198-201`  the publish-before-ORAS-resolve ordering must be verified.
2. per-job runner registry sharing (the local registry may not be shared across runner jobs).
3. `scripts/acceptance.sh` is MISSING from the tree (`git cat-file` 404, `gh contents` 404) yet is referenced in `.github/workflows/pre-release-runtime-suite.yml:306`, `pre-release.yml:1080`, `targeted-demo-acceptance.yml:345`, and registered as a core in `scripts/pre-release-runtime-impact.json:104`.

This is an Owner `.github` + missing-file decision; a lane must not fabricate a scripts workaround.

Die Freigabe ist auf den belegten Pre-Release-Fix begrenzt. ci.yml und der normale CI-Pfad bleiben unverändert.

owner release 2026-11-22/23: one narrow PR (.github pre-release workflows + acceptance.sh + impact.json, ci.yml untouched), Docker+Podman light gates green before merge

fix done in write-set; tests green; not merged (frost+pending)

OWNER ACTION DONE 19:4xZ: dispatched Release·Pre-Release Validation run 45251664813 (7 light gates Docker+Podman). Scope crossing RESOLVED: #1812 head now 69de976f1e, diff = ONLY .github/workflows/pre-release-runtime-suite.yml (+20/-0), scripts/** clean (verified ls-remote+gh pr diff). Lane finish: reconcile PR body (still describes discarded scripts fix), watch OWN dispatched run to terminal, verify it tested candidate 69de976f1e (run headSha shows develop dc8626e9c5 - flag if candidate not built), republish evidence, END only when run green. No merge (frost+acceptance).

fix landed YAML-only, scope clean, lane held (no scripts/** re-cross); blocked pending owner re-dispatch on correct ref

OWNER re-dispatched Hosted Pre-Release Validation run 45255981415 on exact candidate 69de976f1e (ref lane-0428-249-runtime-image-fix, Demo pin f23b6e09, 14 light gates; verified gh run headSha=69de976f1e). Lane resume: watch OWN run to terminal + reconcile PR body (still describes discarded scripts fix). #1812 write-set clean (diff = ONLY .github yaml). No merge (frost).

OWNER re-dispatched Hosted Pre-Release Validation run 45255981415 on exact candidate 69de976f1e (verified gh run headSha). Lane: watch OWN run to terminal + reconcile PR body (still describes discarded scripts fix). diff = ONLY .github yaml. No merge.

own-run terminal FAILURE at artifact preflight, not lane code; held pending CI-owner artifact fix

OWNER artifact gap FIXED in-scope (same authorized workflow): head 5ab9fe4a63, diff = ONLY .github/workflows/pre-release-runtime-suite.yml (scripts/** + ci.yml clean, verified gh pr diff --name-only). Fallback: when baha-ci-operator-testonly absent, Demo installer builds it under the job GOFLAGS test-only tag for exact BASEHARBOR_SOURCE_REF; present-case version-SHA check stays fail-closed. PR hosted run 45258883468 = SUCCESS on 5ab9fe4. Fresh Pre-Release Validation 45259373990 in_progress on candidate ref 5ab9fe4 (14 Docker+Podman light gates). Lane: watch OWN run 45259373990 to terminal + republish evidence/round-1.md to origin/main with head 5ab9fe4; END_DONE when the 14 gates go green. No merge (frost).

reconciled per Owner: 1812 in-scope fix complete; gate-red external (0428-250 fixture allowlist). Lane holds, no edit to shared fixture on this branch.

No live owner lane (Lane gone); parked at exact-scope review. No coordinator/worker edit, CI-acceptance, or merge until owner decides.

Within 0428-249 approval; no alternate logic added. Owner-handled.

Unblocked by #1815 merge. OWNER executing #1812 rebuild from develop 3ebfb90d with ONLY the two approved runtime image archive reloads (removing the unapproved optional-binary/build-from-source fallback per scope ruling), then running final Docker+Podman Light gates. Owner-handled .github/** scope; no worker lane.

Rebuilt on develop 3ebfb90d: ONLY the two approved runtime image archive reloads; optional-binary/build-from-source fallback removed; force-guarded against old head 7bce1838. New PR head b1b31a59 / base 3ebfb90d. General run 45313094627 started (planner queued; selected light gates not yet scheduled). Owner-handled .github scope.

EXACT owner-approved 14 Docker+Podman Light acceptance gates running in workflow-dispatch run 45313489014 (head b1b31a59 / base 3ebfb90d, candidate SHA = exact PR head, demo pin f23b6e09). v0.4.27 gate catalog supplies the 14 light IDs; v0.4.28 release catalog (static-only) NOT edited. PR-triggered general run 45313094627 also active. Scope = exactly one file, 20 additions, ci.yml untouched, no optional fallback.

Lane correctly stopped, awaiting owner. No coordinator/worker edit. This is the same artifact-availability root as #1818/#1810 (baha-ci-operator-testonly production).

Unblocked: batch #1822 merged to develop 90086a1f9 (baha-ci-operator-testonly production landed). Rebase+14-light-gate rerun onto new develop by w66 (mechanical, no owner-scope edits). Review merges on green.

Sequence step 1 (owner re-release): rebase #1812 onto develop 05ef48536; superseded files take develop version, only .github/workflows/pre-release-runtime-suite.yml (owner's existing delta) survives byte-for-byte. Trigger+verify exact-head run incl 14 runtime-suite gates. No merge. #1819/#1820 follow ONLY after #1812 terminal-green.

Rebased onto develop 46d3dccc, exact head 47590207518, one-file diff pre-release-runtime-suite.yml. PR CI 45397265257 SUCCESS. Docker Light dispatch 45398943139 on head; w81 reports a .github resource-validation blocker (static_gates vs runtime_light_gates_* classification) at pre-release-runtime-suite.yml:237-246 — owner-scope, escalated (card 0428-280). Podman held until owner scope answer + Docker outcome.

Core fixture handoff (2026-11-24): BaseHarbor PR [#1827](https://github.com/mcpdev80/baseharbor/pull/1827) merged at `adf43709b8b37cd2b18a6bf4710019d7343d54b4` (source `83d7c7afc84740b565ff654562a178361c3522c8`) with two exact-head green Hosted CI runs: [45455276409](https://github.com/mcpdev80/baseharbor/actions/runs/45455276409) and [45460654225](https://github.com/mcpdev80/baseharbor/actions/runs/45460654225). This closes only the Core test-only fixture half; #1812 still needs its own requalification after merge, assigned to a lane. Existing #1812 scope and blocker are unchanged.## Handoff

- Catalog PR #1837 MERGED (develop f7540e591): 14 Light IDs required_for v0.4.28 (CI 45511970224 terminal green exact d57a8253; APPROVE stored as COMMENTED - same-account). #1812 final sequence resumed on this base (workflow-only diff).



- CATALOG PR LIVE: #1837 head d57a8253b478f461e616d5058c42331d50c4662e - exactly the two approved files, 14 Light IDs required_for v0.4.28 only, v0.4.27 unchanged; run 45511970224 all-completed-green (pr-planner-tests pending). Terminal green -> independent review/merge; after merge #1812 rebases for the 14-gate reruns.


- AUTHORIZATION GAP (2026-11-25): the 14 Docker/Podman Light-gate IDs are not required IDs in the current v0.4.28 catalog (only static/ci-fast-check + atomic/static/mcp; #1746/#1805 covered ci-fast-check). Catalog authorization decision = Owner. PR #1812 stays OPEN/nonqualifying; runs 45504224635/45505198117/45506742327 void.
-20261122-runtime-image-registry-artifact-unknown
card_number: "0428-249"
card_short_title: "light-runtime blob unknown"
type: bug
areas: [ci, testing]
release: v0.4.28
version: ""
parent: v0.4.28
owner: 
kanban_status: blocked
kanban_lane: blocked
kanban_summary: ""
kanban_title: 0428-249 · light-runtime blob unknown
priority: high
depends_on: [t-20261124-r28-release-candidate-testonly-binary]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1812]
sources: []
blocker: "ROOT CAUSE NOT YET DETERMINED (run 45432650561 head 9140b2cb still active: 7 fail / 5 pass / 2 running). >=3 distinct failure signatures, NOT one consent cause: (1) Docker policy job 138587494655 = consent refusal (--confirm-candidate) AND operator-auth 'not a terminal'; (2) Podman connectivity job 138587494809 = digest retry issued + guided-up-consented reached READY + repo workload ready, then EMPTY Acceptance group header + demo-connectivity FAIL with NO concrete assertion (possibly a distinct harness/acceptance bug, not consent); that job also logs ci-operator-testonly managed-local-gate decisions for up with and without --confirm-candidate. Classification HELD until all 14 Light jobs reach terminal + artifacts/logs inspected. Merge held; #1819/#1820 parked. develop f14fb87c8."
wait_reason: ""
resolution: ""
evidence: []
---

    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1812](https://github.com/mcpdev80/baseharbor/pull/1812)  
    **Blocker:** ROOT CAUSE NOT YET DETERMINED (run 45432650561 head 9140b2cb still active: 7 fail / 5 pass / 2 running). \>=3 distinct failure signatures, NOT one consent cause: (1) Docker policy job 138587494655 = consent refusal (--confirm-candidate) AND…  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261124-r28-release-candidate-testonly-binary](t-20261124-r28-release-candidate-testonly-binary.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1812](https://github.com/mcpdev80/baseharbor/pull/1812)  
**Source:** 
<!-- /generated:links -->

## Finding (0847d100 audit, develop 3cbb2bac  713aadd4)

`scripts/ci-local-oci-registry.sh` publish path is CORRECT (local docker+podman test: it tags, pushes blob+manifest, and oras resolves the sha256 digest; it only fails on the local-only unbound GITHUB_ENV/GITHUB_STEP_SUMMARY vars). So no scripts fix is warranted.

The 'blob/manifest unknown' seen by the light-runtime cells comes from causes outside `scripts/**`:
1. `.github/workflows/pre-release-runtime-suite.yml:198-201`  the publish-before-ORAS-resolve ordering must be verified.
2. per-job runner registry sharing (the local registry may not be shared across runner jobs).
3. `scripts/acceptance.sh` is MISSING from the tree (`git cat-file` 404, `gh contents` 404) yet is referenced in `.github/workflows/pre-release-runtime-suite.yml:306`, `pre-release.yml:1080`, `targeted-demo-acceptance.yml:345`, and registered as a core in `scripts/pre-release-runtime-impact.json:104`.

This is an Owner `.github` + missing-file decision; a lane must not fabricate a scripts workaround.

Die Freigabe ist auf den belegten Pre-Release-Fix begrenzt. ci.yml und der normale CI-Pfad bleiben unverändert.

owner release 2026-11-22/23: one narrow PR (.github pre-release workflows + acceptance.sh + impact.json, ci.yml untouched), Docker+Podman light gates green before merge

fix done in write-set; tests green; not merged (frost+pending)

OWNER ACTION DONE 19:4xZ: dispatched Release·Pre-Release Validation run 45251664813 (7 light gates Docker+Podman). Scope crossing RESOLVED: #1812 head now 69de976f1e, diff = ONLY .github/workflows/pre-release-runtime-suite.yml (+20/-0), scripts/** clean (verified ls-remote+gh pr diff). Lane finish: reconcile PR body (still describes discarded scripts fix), watch OWN dispatched run to terminal, verify it tested candidate 69de976f1e (run headSha shows develop dc8626e9c5 - flag if candidate not built), republish evidence, END only when run green. No merge (frost+acceptance).

fix landed YAML-only, scope clean, lane held (no scripts/** re-cross); blocked pending owner re-dispatch on correct ref

OWNER re-dispatched Hosted Pre-Release Validation run 45255981415 on exact candidate 69de976f1e (ref lane-0428-249-runtime-image-fix, Demo pin f23b6e09, 14 light gates; verified gh run headSha=69de976f1e). Lane resume: watch OWN run to terminal + reconcile PR body (still describes discarded scripts fix). #1812 write-set clean (diff = ONLY .github yaml). No merge (frost).

OWNER re-dispatched Hosted Pre-Release Validation run 45255981415 on exact candidate 69de976f1e (verified gh run headSha). Lane: watch OWN run to terminal + reconcile PR body (still describes discarded scripts fix). diff = ONLY .github yaml. No merge.

own-run terminal FAILURE at artifact preflight, not lane code; held pending CI-owner artifact fix

OWNER artifact gap FIXED in-scope (same authorized workflow): head 5ab9fe4a63, diff = ONLY .github/workflows/pre-release-runtime-suite.yml (scripts/** + ci.yml clean, verified gh pr diff --name-only). Fallback: when baha-ci-operator-testonly absent, Demo installer builds it under the job GOFLAGS test-only tag for exact BASEHARBOR_SOURCE_REF; present-case version-SHA check stays fail-closed. PR hosted run 45258883468 = SUCCESS on 5ab9fe4. Fresh Pre-Release Validation 45259373990 in_progress on candidate ref 5ab9fe4 (14 Docker+Podman light gates). Lane: watch OWN run 45259373990 to terminal + republish evidence/round-1.md to origin/main with head 5ab9fe4; END_DONE when the 14 gates go green. No merge (frost).

reconciled per Owner: 1812 in-scope fix complete; gate-red external (0428-250 fixture allowlist). Lane holds, no edit to shared fixture on this branch.

No live owner lane (Lane gone); parked at exact-scope review. No coordinator/worker edit, CI-acceptance, or merge until owner decides.

Within 0428-249 approval; no alternate logic added. Owner-handled.

Unblocked by #1815 merge. OWNER executing #1812 rebuild from develop 3ebfb90d with ONLY the two approved runtime image archive reloads (removing the unapproved optional-binary/build-from-source fallback per scope ruling), then running final Docker+Podman Light gates. Owner-handled .github/** scope; no worker lane.

Rebuilt on develop 3ebfb90d: ONLY the two approved runtime image archive reloads; optional-binary/build-from-source fallback removed; force-guarded against old head 7bce1838. New PR head b1b31a59 / base 3ebfb90d. General run 45313094627 started (planner queued; selected light gates not yet scheduled). Owner-handled .github scope.

EXACT owner-approved 14 Docker+Podman Light acceptance gates running in workflow-dispatch run 45313489014 (head b1b31a59 / base 3ebfb90d, candidate SHA = exact PR head, demo pin f23b6e09). v0.4.27 gate catalog supplies the 14 light IDs; v0.4.28 release catalog (static-only) NOT edited. PR-triggered general run 45313094627 also active. Scope = exactly one file, 20 additions, ci.yml untouched, no optional fallback.

Lane correctly stopped, awaiting owner. No coordinator/worker edit. This is the same artifact-availability root as #1818/#1810 (baha-ci-operator-testonly production).

Unblocked: batch #1822 merged to develop 90086a1f9 (baha-ci-operator-testonly production landed). Rebase+14-light-gate rerun onto new develop by w66 (mechanical, no owner-scope edits). Review merges on green.

Sequence step 1 (owner re-release): rebase #1812 onto develop 05ef48536; superseded files take develop version, only .github/workflows/pre-release-runtime-suite.yml (owner's existing delta) survives byte-for-byte. Trigger+verify exact-head run incl 14 runtime-suite gates. No merge. #1819/#1820 follow ONLY after #1812 terminal-green.

Rebased onto develop 46d3dccc, exact head 47590207518, one-file diff pre-release-runtime-suite.yml. PR CI 45397265257 SUCCESS. Docker Light dispatch 45398943139 on head; w81 reports a .github resource-validation blocker (static_gates vs runtime_light_gates_* classification) at pre-release-runtime-suite.yml:237-246 — owner-scope, escalated (card 0428-280). Podman held until owner scope answer + Docker outcome.

Core fixture handoff (2026-11-24): BaseHarbor PR [#1827](https://github.com/mcpdev80/baseharbor/pull/1827) merged at `adf43709b8b37cd2b18a6bf4710019d7343d54b4` (source `83d7c7afc84740b565ff654562a178361c3522c8`) with two exact-head green Hosted CI runs: [45455276409](https://github.com/mcpdev80/baseharbor/actions/runs/45455276409) and [45460654225](https://github.com/mcpdev80/baseharbor/actions/runs/45460654225). This closes only the Core test-only fixture half; #1812 still needs its own requalification after merge, assigned to a lane. Existing #1812 scope and blocker are unchanged.

## W16 status correction (historical state)

At the time of the W16 correction, this card was reopened in `wait` because PR #1812 remained OPEN and unmerged; the prior `accepted` closure was unsupported. The 2026-11-27 claim-gap receipt below later clears the stale lane owner and sets the unassigned card to `planned`; #1812 and its exact-head failure remain recorded. Existing historical evidence bytes and the task ID are unchanged.

## Claim-gap receipt (2026-11-27)

- Plan PR #182 remains OPEN at head 51bcb2fe8b69cbc64b498eec55b09b5055b09eef. Its 0428-249 Akte blob (632834de8bb76bd64b7da20b468b04146d6c1b70) differs from the same-path current-main blob (28dc747a0e34a89b0bdf5eb2f7628bcd1e8affb7); the PR also contains other unlanded evidence. This receipt records only the current 0428-249 claim and does not assert that #182 is absorbed or close it.

## Historical evidence disposition — 2026-11-30

[Plan PR #269](https://github.com/mcpdev80/baseharbor-plan/pull/269) was corrected, independently APPROVED at `cfdd358753cc733906f6a14b927c96716676ddd7`, passed [Plan run 46384946903](https://github.com/mcpdev80/baseharbor-plan/actions/runs/46384946903), and merged as `deae552060474ed8b4a3c2298981764c264a3b25`. It records the historical #1812 failure and actual scope; it does not resolve or accept #1812. The product card remains open.

## Superseded evidence PR disposition — 2026-11-30

Plan PR [#182](https://github.com/mcpdev80/baseharbor-plan/pull/182) was closed as superseded after comparing its shorter #1812 evidence with the fuller record already on main and preserving its other distinct Lane content. Head `51bcb2fe8b69cbc64b498eec55b09b5055b09eef` and branch history remain available. Product #1812 remains open; this is not product acceptance.

## Historical harvest PR disposition — 2026-11-30

Plan PR [#130](https://github.com/mcpdev80/baseharbor-plan/pull/130) contained an older #1812 head; it was closed after review and preservation of relevant history. Product #1812 remains open at the independently verified failed historical run already linked here; this is not an acceptance or CI qualification.

## Historical #1812 run report retained — 2026-11-30

Plan #122 head `c0e25e9788d6383f108066469029fc0f99cbc6df` contains the original [Lane exact-head report](../evidence/2026-11-26/w322-0428-249-pr1812gate/akte.md), preserved verbatim here. Its failed run 45814943294 concerns historical product head `7e42c1e686574b1317f8262696c0abd10d8f7e47`, not current qualification; the old sequential PR-chain language is historical and does not prohibit independent parallel work. Pagination of the full PR file list found 552 changed paths including 530 added paths absent from main. Only the report above is dispositioned here; Plan #122 remains open while the remaining historical stack is reviewed. The product PR/card remain unaccepted and their owner/status unchanged.


2026-12-02 Live-Abgleich: PR #1812 bleibt OPEN auf c2dd3ff04, Basis develop, GitHub mergeStateStatus DIRTY. Verbleibende .github-Änderungen und Requalifikation sind Owner-handled; Karte zählt bis zu einer delegierbaren nicht-Workflow-Folgearbeit nicht als Ready-Reserve.

## Owner disposition — 2026-12-02

The Owner reactivated this card and authorized a continuation on the existing PR #1812. This supersedes earlier no-dispatch holds for this bounded task. The workflow-only write boundary, exact-head required CI, normal-push rule, and no-merge boundary remain binding. The live PR head at reactivation was `c2dd3ff04e30c73046b4eeecb56f3cab20e56c92`; refresh it before work.

## Technical blocker handoff — 2026-12-02

The prepared technical-blocker handoff for this claim records PR #1812 at `c03885619b55d477e6408ea4b05f255cab59d595`, based on current `develop` `df7b974c0a3c4dc67d7595465f27bc710509acb8`. GitHub confirms the PR remains OPEN. Exact-head pull-request run [46951656715](https://github.com/mcpdev80/baseharbor/actions/runs/46951656715) is terminal FAILURE: `PR · Native gate plan`, `PR · Candidate-added checks`, `PR Selected Checks`, and selected Docker/Podman runtime jobs did not qualify the candidate. The handoff attributes the planner failures to unresolved workflow-path classification and the runtime failures to candidate-consent and blob/manifest registry errors. This is not acceptance of the card.

No existing task is an exact, currently assignable resolver for all of these failures. Card 0428-284 remains assigned to its distinct Demo #183 correction; cards 0428-351 and 0428-422 retain their separate reserved CI/catalog scopes, with 0428-351 still blocked by 0428-422; 0428-236 is a dropped historical consent investigation, not a live resolver. Do not reuse those cards as if they owned this exact scope and do not create a duplicate implementation lane. Keep 0428-249 in Planning with this specific `kanban_followup_needed` while the Owner decides the exact workflow-classification and candidate-consent route or assigns a non-overlapping resolver. Preserve PR #1812 and its existing one-file workflow boundary. Do not move the card to Blocked without a concrete linked resolver or to Ready before the required exact-head gates pass.


## Verified Demo fixture successor / current #1812 snapshot — 2026-12-04

Demo #179 is MERGED: head `deb7f4ed20dfc8733d4a29c1bb33db2646d52353`, merge commit `2f84e0b6c1d2344e9a22e922e960b259020a96af`. Exact [run 47236135380](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47236135380) and [Demo PR Selected Checks job 144715649685](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47236135380/job/144715649685) completed successfully. The live Core repository variable `BASEHARBOR_PR_DEMO_SOURCE_SHA` now equals the Demo merge `2f84e0b6c1d2344e9a22e922e960b259020a96af`. Core's v0.4.28 Demo pin remains `5ca92a7cd2f746934890cfd7096a48068bdf218e`; this fixture merge does not itself qualify the pinned Core/Demo candidate.

Core #1812 is open at `20db7610bc3cc5f97d1a223ff110c0a3c24193fe`. [Run 47239510691](https://github.com/mcpdev80/baseharbor/actions/runs/47239510691) ended in failure. The [Demo Pin job](https://github.com/mcpdev80/baseharbor/actions/runs/47239510691/job/144727321097) successfully checked out Demo `2f84e0b6c1d2344e9a22e922e960b259020a96af`. Policy, Connectivity, Reconciliation and Full Destroy failed on both Docker and Podman, and PR Selected Checks failed. The remaining work is to diagnose the actual gate failures on this Core candidate and requalify all 14 Light gates. The release qualification continues to use its separately recorded Demo pin `5ca92a7cd2f746934890cfd7096a48068bdf218e`.

## Ready — 2026-12-11

Prepared for dispatch: all card dependencies accepted, no open product PR, no active work (verified 2026-12-11 against the published plan, GitHub and Orca worktree state). Remaining work, carried over from the resolved qualification note:

> Run 47239510691 verified the new Demo pin. Policy, Connectivity, Reconciliation and Full Destroy failed on Docker and Podman. Diagnose these failures before repeating the 14 Light gates and PR Selected Checks.

Acceptance remains governed by this card's acceptance criteria; this note claims no acceptance.


## Superseded after product PR merges — 2026-12-11

PR #1812 merged at head `635ef638a286ce3862b3d431053ed6fa942c3f81` (merge commit `050379070fe8bebccbad4a3528e2b2e7078a7742`); its final listed product diff is `.github/workflows/pre-release-runtime-suite.yml` (+20/-0). PR #1837, which adds the fourteen v0.4.28 Docker/Podman Light gates to the required catalog, merged at `d57a8253b478f461e616d5058c42331d50c4662e` (merge commit `f7540e591609e0db6453e9b690fbb5d6686448a2`). The original acceptance required all fourteen gates and PR Selected Checks to pass on the exact final #1812 head and explicitly prohibited merging/accepting that PR. The historical exact-head qualification report [47239510691](https://github.com/mcpdev80/baseharbor/actions/runs/47239510691) records failures; GitHub currently returns no workflow runs or checks for merged head `635ef638a286ce3862b3d431053ed6fa942c3f81`. Therefore this card is closed as superseded, not accepted. The follow-up 0428-432 is held pending owner authorization for post-merge qualification; no product worker or CI is authorized.
