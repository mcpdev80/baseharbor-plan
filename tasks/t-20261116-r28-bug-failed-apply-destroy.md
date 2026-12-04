---
id: t-20261116-r28-bug-failed-apply-destroy
card_number: 0428-286
card_short_title: Recover failed apply destroy
type: bug
areas: [deployment]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: review
kanban_lane: review
kanban_summary: A failed baha app apply may register a DEGRADED deployment without a materialized application runtime; baha app destroy --yes…
kanban_title: 0428-286 · Recover failed apply destroy
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1929"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1929", "https://github.com/mcpdev80/baseharbor/actions/runs/46697287939", "https://github.com/mcpdev80/baseharbor/actions/runs/47237230718", "https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533344", "https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533522", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-04/0428-383-pr1929-current-cli-negative.md", https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144729899534, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329584, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329501, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329519, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329617, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799437, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799411, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799414, https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799456, "https://github.com/mcpdev80/baseharbor/pull/1941", "https://github.com/mcpdev80/baseharbor/actions/runs/47245168291", "https://github.com/mcpdev80/baseharbor/actions/runs/47277129759", "https://github.com/mcpdev80/baseharbor/commit/93f5b1eaeed1127533112ebdca5bc46df6114946", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884533357", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603351", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603357", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064554", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064641", "https://github.com/mcpdev80/baseharbor/commit/07fb6c7ff2662c46b3df25b053eff75452f13bca", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144894448460", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884533402", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603270", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603352", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064380", "https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064539"]
active_pr: 1929
head_sha: 93f5b1eaeed1127533112ebdca5bc46df6114946
merge_heads: ["mcpdev80/baseharbor#1929@93f5b1eaeed1127533112ebdca5bc46df6114946"]
---

- [ ] t-20261116-r28-bug-failed-apply-destroy · Recover failed apply destroy #task #release/v0-4-28 #status/review #view/review #area/deployment #kind/bug
    <!-- generated:card -->
    **Priority:** critical  
    **PR:** [baseharbor#1929](https://github.com/mcpdev80/baseharbor/pull/1929)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1929), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46697287939), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533344), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533522), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-04/0428-383-pr1929-current-cli-negative.md), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144729899534), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329584), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329501), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329519), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720329617), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799437), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799411), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799414), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144720799456), [proof 16](https://github.com/mcpdev80/baseharbor/pull/1941), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47245168291), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47277129759), [proof 19](https://github.com/mcpdev80/baseharbor/commit/93f5b1eaeed1127533112ebdca5bc46df6114946), [proof 20](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884533357), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603351), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603357), [proof 24](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064554), [proof 25](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064641), [proof 26](https://github.com/mcpdev80/baseharbor/commit/07fb6c7ff2662c46b3df25b053eff75452f13bca), [proof 27](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144894448460), [proof 28](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884533402), [proof 29](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603270), [proof 30](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603352), [proof 31](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064380), [proof 32](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064539)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** critical  
**PRs:** [baseharbor#1929](https://github.com/mcpdev80/baseharbor/pull/1929)  
**Source:** 
<!-- /generated:links -->

## Goal

A failed `baha app apply` may register a DEGRADED deployment without a materialized application runtime; `baha app destroy --yes` then fails `retained provider ownership could not be verified through its canonical deployment and native renderer`. `baha app list` reports DEGRADED while `baha app status` reports NOT APPLIED.

## Reproduction (2026-11-16 J-Commerce live test)

Run `baha app init` in J-Commerce, select SQL/cache/queue/metrics, confirm candidate, allow preflight to reject privileged `cadvisor` and docker.sock-mounted `floci`, then run `baha app destroy --yes`. A deployment record persists although no app runtime exists.

## Acceptance

- Destroy safely reconciles partial provider registration and removes verified exclusively app-owned records/resources. Shared/foreign/ambiguous resources remain protected and are reported. A second destroy is idempotent; app list no longer contains the failed app. Regression reproduces exact ownership error on baseline and passes on fix. Link historical v0.4.27 `t-20261104-r27-destroy-after-aborted-apply` but do not reopen that accepted card.
- Missing runtime projection is not enough to forgive a failed native-provider detection, inventory lookup, or resource inspection; an inspection error remains ambiguous and must not authorize reclaiming the retained owner. Missing never-delivered proof alone likewise does not prove that runtime resources are absent; a repeated destroy is a no-op only when cleanup is independently established.
- Preserve existing BaseHarbor safety, immutable candidate consent, source ownership and shared-provider isolation. Never bypass preflight or delete foreign resources.
- Include positive/negative regressions and classify baseline-red vs candidate-green.

## Required checks and CI mapping

- Discover all affected existing tests; implement smallest causal regression and register it in existing package tests / PR-gate selection. Prove touched paths select the test and unrelated paths do not trigger unnecessary full native gates.
- Capture exact SHA, test ID, actual CI check/trigger and passing run URL. Where behavior is common to Docker and rootless Podman, produce independent native evidence in existing appropriate integration/release qualification gates. No separate CI framework.
- Reproduction is local user evidence; its observations must be verified in code before declaring a product fix.

## Mandatory regression and existing-green-test audit

- **Investigate the green-test gap before implementing the fix:** identify all existing unit, contract, integration, native Docker, native rootless Podman and release/guided journey tests that *claim or should claim* this behavior; record exact test IDs, assertions, fixtures, mocks, skipped paths, CI selectors, job names and actual run evidence. Do not infer coverage from a green check.
- Prove whether the existing green test path actually executed the failing behavior and rejected it (including Compose detection -> generated manifest -> apply/preflight -> interrupted deployment -> app destroy -> installation destroy where relevant). Classify each gap: missing test, too-weak assertions, fixture mismatch, skipped/conditional path, wrong CI mapping, or actual product regression.
- **Red-first proof is mandatory:** add a deterministic reproduction that fails against the affected current baseline with the exact J-Commerce failure mode, then passes on the candidate. A test that remains green on the broken baseline cannot close the bug.
- Validate the changed test is discovered and executed in the *real* appropriate hosted CI check with a positive path-selection proof; show that unrelated changes do not relaunch costly native suites. Capture exact commit SHA, test ID, check name, selector/trigger, run URL and assertion result. Never count a skipped, mocked-only or non-executed assertion as native PASS.
- Where lifecycle behavior is supported for both engines, provide independent native Docker and rootless Podman verification, using existing acceptance/release qualification runs rather than adding duplicate heavyweight PR gates. Do not change gate/permission/security semantics merely to turn tests green.

## Dependencies and file ownership

- Coordinate shared CLI, wizard, lifecycle and provider files with existing v0.4.28 CLI redesign owners; no competing writes or blanket permissions.
- Historical related accepted card: `t-20261104-r27-destroy-after-aborted-apply` (different abort state; do not duplicate or reopen).

## Handoff

- Follow-up tracked: #1834 CLOSED_UNMERGED (in-branch catalog edit violated trusted-base rule); work continues on #1835 (fresh branch, no scripts delta) - see installation-reset card prs link.


- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.

- Rows-PR #1836 MERGED (9d7e22902) - trusted-base unblock for all catalog-blocked candidates.

2026-12-01 Luna-PO-Entscheidung: Historischer Ghost-Claim/Reaktivierungsvorbehalt nach direkter Owner-Vorgabe zur Belegung freier Ready-Arbeit aufgehoben. Neue Lane w528-0428-286-applydest. PR #1834 bleibt geschlossen/unmerged und wird nicht wiederverwendet; Arbeit startet auf frischem isoliertem Branch.

2026-12-01 Luna-PO-Korrektur: Der historische Handoff-Verweis auf #1835 ist überholt. #1834 bleibt CLOSED_UNMERGED; weder Alt-PR noch Alt-Branch werden fortgeführt. w528 implementiert auf dem frischen Branch aus der Mission.

Historical worker handoff for PR #1929 at `f748037466ea0f98b0c60cafe085aacfc67f32f3` and run 46697287939 is retained as prior evidence only. The 0428-383 native-gate diagnosis also applied to that old head; it does not explain the current CLI-shard failures.

## Historical review at prior head

The prior review of head `f748037466ea0f98b0c60cafe085aacfc67f32f3` raised uncertain-inventory and missing-proof concerns. That head is superseded; use the current exact-head evidence below for qualification decisions.


## Prior exact-head evidence — 2026-12-04

GitHub PR API reports #1929 OPEN at head `e5e7a3987202d2749309f46898c20ab93e9994e0` and base `b4263688ac53e352e795251c77e1f1f146df4f1d`. Run [47237230718](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718), attempt 1, completed `failure` at 2026-12-04T01:07:05Z on that exact head. Its CLI shards completed separately and both failed:

- [CLI-1, job 144719533344](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533344): `TestW128DestroyAfterInterruptedFirstApplyReconcilesRetainedOwners` fails its second-destroy idempotency assertion with `cannot establish never-delivered state` after first-destroy cleanup.
- [CLI-0, job 144719533522](https://github.com/mcpdev80/baseharbor/actions/runs/47237230718/job/144719533522): `TestAppDestroyRequiresNeverDeliveredProofForRetainedRepositoryIdentity` fails its fail-closed assertion; it expected missing proof to refuse, but received `Application already absent`.

These are distinct current-candidate negative results. The first is not a pass for idempotent retry; the second fails the existing fail-closed contract. The exact run also completed all four Selected Runtime jobs successfully: Docker guided (144720329519), Docker data-capabilities (144720329617), Podman guided (144720329584), and Podman data-capabilities (144720329501). All four Native jobs also passed: Docker guided (144720799411), Docker data-capabilities (144720799456), Podman guided (144720799437), and Podman data-capabilities (144720799414). `PR Selected Checks` job 144729899534 failed. Thus runtime coverage is positive, while the candidate remains unqualified because both CLI shards and the aggregate required check failed. This update does not change `kanban_status`, `kanban_lane`, or acceptance criteria. Full check links and API results are preserved in [current CLI/qualification evidence](../evidence/2026-12-04/0428-383-pr1929-current-cli-negative.md).


## Planner route and current qualification — 2026-12-04

Core PR [#1941](https://github.com/mcpdev80/baseharbor/pull/1941), exact head `29fad9dcbbe83fba803a093d2b05c93132845efb`, merged at `b4263688ac53e352e795251c77e1f1f146df4f1d`. It adds narrow Planner classification for the three exact CLI lifecycle sources and the paired pending-owner reconciliation source; this enables the existing checks and does not complete the destroy product card.

The live PR is now #1929 head `6f7e9da8c68435a5f6babf8de8b18a7d236a6c64`. Exact Hosted run [47245168291](https://github.com/mcpdev80/baseharbor/actions/runs/47245168291) passed all four Selected and four Native Docker/Podman guided and data-capabilities jobs. Its [required check](https://github.com/mcpdev80/baseharbor/actions/runs/47245168291/job/144758746779) failed. [CLI shard 1](https://github.com/mcpdev80/baseharbor/actions/runs/47245168291/job/144746633749) still rejected the second destroy after the never-delivered file had been consumed, and [Source format](https://github.com/mcpdev80/baseharbor/actions/runs/47245168291/job/144746495041) reported 911 lines against the 800-line limit in `app_destroy_lifecycle.go`. The retry and file-size corrections are under review. Keep 0428-286 open pending all required exact-head checks and merge.


## Current exact-base #1929 qualification — 2026-12-04

Core PR [#1929](https://github.com/mcpdev80/baseharbor/pull/1929) is OPEN at head `93f5b1eaeed1127533112ebdca5bc46df6114946` on base `05e6842d87dbf419bfaa9f518877c6b415c01dba`. Exact run [47286533046](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046) remains in progress. CLI shards 0–3, Affected Go packages, planner tests, build, vet, and gofmt have passed; Docker and Podman guided checks passed; Native Docker data-capabilities [144884603351](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603351) passed, while Native Podman [144884603357](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884603357) and Selected Runtime Docker/Podman data-capabilities [144885064641](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064641) / [144885064554](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064554) were still running at the last live query.

Earlier exact run [47277129759](https://github.com/mcpdev80/baseharbor/actions/runs/47277129759) completed successfully on predecessor head `6e4ec0773e5292e3269239fd1c41cd7e4508863a` and its former base; that eight-runtime result is historical and does not qualify current #1929. Keep 0428-286 Active and unaccepted pending terminal current-head checks, independent review, and merge. The separate completed diagnosis card 0428-383 remains unchanged.


## Latest exact-head runtime checks — 2026-12-04

Run [47286533046](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046) remains in progress on the current #1929 head `93f5b1eaeed1127533112ebdca5bc46df6114946` / base `05e6842d87dbf419bfaa9f518877c6b415c01dba`. Both Native Docker and Podman guided/data-capabilities jobs have now passed; both Selected Runtime guided jobs and Selected Runtime Podman data-capabilities [144885064554](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064554) passed. Selected Runtime Docker data-capabilities [144885064641](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144885064641) is still in progress at the latest live query. This remains nonterminal current-head evidence; no acceptance.


## Stage A — exact merged candidate for review — 2026-12-04

Core #1929 merged at `2026-12-04T07:30:09Z` as `07fb6c7ff2662c46b3df25b053eff75452f13bca`. The live PR API confirms exact reviewed head `93f5b1eaeed1127533112ebdca5bc46df6114946`, prior `develop` base `05e6842d87dbf419bfaa9f518877c6b415c01dba`, ordered merge parents `[05e6842d87dbf419bfaa9f518877c6b415c01dba, 93f5b1eaeed1127533112ebdca5bc46df6114946]`, and tree `0160f7fd23843e6460d7e794793ec8d5eb3731d5`. Public synthetic commit `01b7bc0475d9379d28400cfd27cb711a7c3aa6dd` has the same ordered parents and tree. The card's `merge_heads` binds only `mcpdev80/baseharbor#1929@93f5b1eaeed1127533112ebdca5bc46df6114946`.

Exact Hosted run [47286533046](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046) completed successfully on that head; required [PR Selected Checks job 144894448460](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144894448460) passed. CLI-1 [144884533402](https://github.com/mcpdev80/baseharbor/actions/runs/47286533046/job/144884533402) passed and its log records `TestNoRecordDestroyRetryExcludesFreshSameRepositoryRegistration`, `TestW128DestroyAfterInterruptedFirstApplyReconcilesRetainedOwners`, and `TestW138DestroyAfterRefusedApplyReturnsZero` as PASS. All four existing Atomic Docker/Podman guided and data-capabilities jobs and all four Native Docker/Podman guided and data-capabilities jobs passed at the exact head; their individual run links are listed above.

This is Stage A only: the card is in Review, with its exact PR/head pair preserved. No acceptance or witness is recorded here. Stage B can run only after this Stage A commit is published and rechecked with `--acceptance-base`. Core PR #1929's merged diff included `scripts/pr-gate-coverage.json`; this does not change the separate open/dirty #1928 candidate or release 0428-293's reserved diagnostics mapping, and creates no dependency or scope authorization for that work.
