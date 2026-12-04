---
id: t-20261124-r28-broker-build-identity-commit
card_number: "0428-271"
card_short_title: "broker identity version-only"
type: bug
areas: [runtime, lifecycle, cli]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: The apply/verify readiness probe either proves the runtime broker is the exact candidate commit or surfaces the commit…
kanban_title: 0428-271 · broker identity version-only
priority: normal
depends_on: [t-20261124-gate-catalog-baseline-1820]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1948]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: [mcpdev80/baseharbor#1948@85e0e82b9eee6fabfa5a5446aae0b3286429a9be]
evidence:
  - https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-24/broker-build-identity-w60/evidence.md
  - https://github.com/mcpdev80/baseharbor/pull/1948
  - https://github.com/mcpdev80/baseharbor/actions/runs/47269180635
  - https://github.com/mcpdev80/baseharbor/actions/runs/47275524125
  - https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144852430386
  - https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144853372599
  - https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144853372643
  - https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144868445772
  - https://github.com/mcpdev80/baseharbor/actions/runs/47260035116
  - https://github.com/mcpdev80/baseharbor/actions/runs/47260035116/job/144797036373
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925
  - https://github.com/mcpdev80/baseharbor/commit/23186f07e227360cb82a544a11e1232e0e746e6d
  - https://github.com/mcpdev80/baseharbor/commit/0a2b59af8e65226556ca8a120799508af3f51af4
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286431588
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286557454
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286557645
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286666133
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286666188
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145288233209
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145288233225
  - https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145302179488
---

- [x] t-20261124-r28-broker-build-identity-commit · verifyRuntimeBrokerBuildIdentity discards both commit SHAs, so a runtime broker at the wrong commit passes readiness whenever the semver matches. #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/lifecycle #area/runtime #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1948](https://github.com/mcpdev80/baseharbor/pull/1948)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle6-2026-11-24/broker-build-identity-w60/evidence.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1948), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47269180635), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47275524125), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144852430386), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144853372599), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144853372643), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47275524125/job/144868445772), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116/job/144797036373), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925), [proof 12](https://github.com/mcpdev80/baseharbor/commit/23186f07e227360cb82a544a11e1232e0e746e6d), [proof 13](https://github.com/mcpdev80/baseharbor/commit/0a2b59af8e65226556ca8a120799508af3f51af4), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286431588), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286557454), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286557645), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286666133), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286666188), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145288233209), [proof 20](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145288233225), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145302179488)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261124-gate-catalog-baseline-1820](t-20261124-gate-catalog-baseline-1820.md)  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1948](https://github.com/mcpdev80/baseharbor/pull/1948)  
**Source:** 
<!-- /generated:links -->

## Goal

The apply/verify readiness probe either proves the runtime broker is the exact candidate commit or surfaces the commit divergence as a named condition instead of silently dropping it. Witnessed on develop 3ebfb90d (bughunt-hv26 F4):

- `cmd/baha/app_broker.go:652-672`, `verifyRuntimeBrokerBuildIdentity(actualVersion, actualCommit string)`: fails closed on an empty version (`:658-660`), enforces the version match with the `dev`/`edge` development-pair exception (`:661-666`), then discards provenance via `_ = expectedCommit` / `_ = actualCommit` (`:668-669`) under the comment "Commit SHAs are build provenance, not a runtime compatibility contract."
- Call sites: the readiness probe at `cmd/baha/app_broker.go:641` (`verifyRuntimeBrokerBuildIdentity(ready.Version, ready.Commit)`) inside `verifyRuntimeBrokerRunning` (`:192`), reached from the apply/verify loop.
- The candidate path pins provenance everywhere else: the CI candidate job builds the image with `BASEHARBOR_SOURCE_REF=$CANDIDATE_SHA`, and `pre-release-runtime-suite.yml:318` requires the candidate binary `version` to contain `$CANDIDATE_SHA`. So an image built from a different commit at the same semver is accepted by this probe.

## Acceptance

1. The commit comparison becomes a real check with an explicit, narrow contract rather than `_ = actualCommit`: at minimum the readiness path fails closed, or reports a distinct named incompatibility, when the CLI carries a non-development candidate commit and the broker reports a different non-empty commit; the single place that defines which combinations are legitimately allowed (patch/docs-only rebuilds, the `dev`/`edge` pair) is documented at that function.
2. One regression test per direction in `cmd/baha`: same version and same commit passes; same version with a different commit fails (or records divergence as designed); the `dev`/`edge` pair with an empty commit stays green. The different-commit test must be RED against the current discard-the-SHA behaviour.
3. The test is picked up by the CI group that covers `cmd/baha` ("PR · Go unit"); the evidence names job, trigger and run URL (AGENTS 5.3).

## Boundaries

`cmd/baha/app_broker.go` (identity function, its call site, its tests) and, if the contract needs it, the readiness field that carries `Commit`. No change to the version-compatibility rule itself, no image-build provenance machinery, no `.github/**` or `scripts/**` edits.

## Related

- bughunt-hv26 F4 rated this low/medium: a documented by-design weakening rather than a crash or false-green in the normal path. It is filed as a card so the provenance-strength decision is explicit instead of a discarded parameter.
- Source: bughunt-hv26 F4 dossier `evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).

Dispatched w60 (ornith, dep-free). Fix verifyRuntimeBrokerBuildIdentity to prove exact candidate commit (currently drops both SHAs; wrong-commit broker passes on semver). Write-set disjoint check first; scripts/.github untouched (catalog owner-scope). Hosted, merge-frost. Card BLOCKED on 0428-274 catalog owner-baseline: the regression test file needs a coverage-catalog row (scripts/ = #1817 owner-scope); fix + regression + build/vet + PR #1820 (head f5e50f5a) complete. On 0428-274 landing: rebase fix/broker-build-identity onto develop, push, mark #1820 ready, re-run exact-head CI.

head 514084f3c up-to-date on develop 05ef48536, 19 PASS/0 FAIL, MERGEABLE; routed to CODEX-REVIEW+MERGE.

CODEX-REVIEW CHANGES: acceptance-criterion-2 regression (dev/edge + EMPTY commit together) missing; corrected write-set gate passes. w60->w69 handoff (same branch fix/broker-build-identity): add the combined case + rebase onto develop 05ef48536 + rerun. Fills freed ornith seat with real work.

Status correction: this is a sequenced prerequisite wait, not an independent technical impossibility. Card 0428-274 remains wait; #1820 qualification is deferred until the #1812 sequence completes. Existing prior-head run 45710380590 remains historical evidence only.

## Historical evidence reconciliation — 2026-11-30

The original w219 report from Plan #178/#182 is preserved at [this path](../evidence/2026-11-25/preserved-original/w219-0428-271-0428-286-1820hop.md). The pre-existing same-named file elsewhere contained a Git error, not the report. An independent review verified run [45698338888](https://github.com/mcpdev80/baseharbor/actions/runs/45698338888) failed Trusted Plan and PR Selected Checks (3 success / 2 failure / 24 skipped), rather than the later runtime gates; the two later reports now carry explicit historical corrections. This preserves evidence and does not accept or merge product PR #1820.

## Superseded evidence PR disposition — 2026-11-30

Plan PRs [#178](https://github.com/mcpdev80/baseharbor-plan/pull/178) and [#182](https://github.com/mcpdev80/baseharbor-plan/pull/182) were closed as superseded after preserving their shared w219 report and reconciling historical run attribution on main. PR heads and branch history remain available. This is not a merge or acceptance of product #1820.

## Current PR content mismatch — 2026-11-30

GitHub shows open [#1820](https://github.com/mcpdev80/baseharbor/pull/1820) head `abfbfcb5b9deebac26a04a9e9efcdbbabe3aed97` changes `.github/workflows/pre-release-runtime-suite.yml`, `internal/application/runtime_postgres.go`, `internal/metrics/perses_dashboard_provision.go` and its test. These are the content successor of closed #1819 / card 0428-181, per its closure comment, and do not constitute this card’s described broker readiness fix. Keep this broker card open; locate and compare the intended broker candidate and preserve existing branches before selecting a successor. Do not treat #1820 title or older run evidence as proof of this broker fix. No product branch, owner or task status was changed by this observation.

## Owner-authorized desktop recovery — 2026-11-30

Independent review located the historical broker implementation and tests at product commit `28803d11027197e7734fb3ec94bef9b34e224b0d`; current develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` still discards both commit values. Current #1820 carries unrelated Perses content and must be preserved for 0428-181. The user-authorized visible Codex desktop review chat `01a22b7c-6e61-7b11-aeee-37cfdf4da812` takes 0428-271 as `codex-broker-desktop` for an isolated, forward-only recovery and its own appropriately scoped PR. Live Codeman session inventory showed no 0428-271 worker at claim time. No duplicate implementation should be dispatched while that chat is active. Review against current source, preserve the exact agreed empty-commit semantics, and independently qualify the correct code/tests and focused CI before merge; no large CI. This claim does not accept the task or authorize changes to the #1820 branch.

The current #1820 is retained only as a historical reference above; its present diff is a Perses consumer and therefore is no longer listed as this broker card’s PR. The recovered broker change needs its own accurately scoped PR before review and acceptance.

PO Handoff 755: the prior owner-authorized desktop claim is preserved as assignment history, but current Codex TUI/live inventory cannot verify an active working session, and the required catalog baseline remains in wait. Set card to wait pending both dependency resolution and a fresh desktop CLAIM_READY/progress witness; no duplicate Codeman implementation is authorized.

## Local broker candidate under review — 2026-11-30

The authorized desktop chat prepared clean local commit `64ee2b59c58e9661fed710e21f206004ad17046a` on develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`, in `its isolated local worktree`. It changes the broker identity function and regression test; gofmt and diff-check passed, but no tests, build, push or CI ran. Independent initial review found that existing code explicitly permits same-version patch/docs-only builds with differing provenance. The candidate currently rejects all differing concrete release commits, so its effect on that documented compatibility and on the user's non-blocking-development requirement requires further review against acceptance 1 before publication. Its current catalog also selects Docker and Podman data-capabilities gates, which need cost and relevance review under the no-large-CI boundary. No product PR or acceptance is implied.

Independent follow-up found that current `/readyz` reports version and commit but has no compatibility marker to distinguish a legitimate same-version CLI rebuild from incompatible source. Candidate `64ee2b59c58e9661fed710e21f206004ad17046a` would reject both and silently accepts a missing reported commit. Additionally, the current Podman path returns on container health without the Docker mTLS identity probe. The desktop owner is revising the local candidate to expose named divergence/unverified states without blocking documented compatible rebuilds, and to handle the Podman observation honestly. This is not acceptance; the revised candidate requires review and exact required checks.

## Desktop session witness — 2026-11-30

The user-authorized desktop chat `01a22b7c-6e61-7b11-aeee-37cfdf4da812` is currently active, with live turn `01a22c10-ead5-7292-9ff8-d8bb347085e3` modifying the isolated broker worktree. It is outside the Codeman worker API and therefore cannot be inferred absent from that pool. The revision is in progress; the local previous candidate and review are recorded above. Supersede the recent no-witness wait disposition, retain this existing owner, and avoid duplicate dispatch. The old separate baseline dependency does not impose a blanket serial wait under the user's same-PR CI policy; exact required coverage remains mandatory before acceptance. No PR or merge is implied.

## Revised local broker candidate — 2026-11-30

The desktop owner prepared `b52cf13cb4060c9bcae4941e4c15bd87b6a0602c` in `its isolated local worktree`, on top of `64ee2b59c58e9661fed710e21f206004ad17046a`. It replaces strict commit mismatch rejection with named non-blocking identity states, preserves version incompatibility errors and explicitly marks the Podman health-only path unverified. The author reports gofmt, diff-check and compilation without test execution passed. Independent read-only cross-review of the complete candidate and actual CI impact is underway in desktop chat `01a22b92-3ef2-7bc1-acb9-bcfbfeb4bc42`; this has not been pushed, run in CI, accepted or merged.

## Independent review — 2026-11-30

Independent review of exact local `b52cf13cb4060c9bcae4941e4c15bd87b6a0602c` requests changes: the code retains the version-error contract and reports commit mismatch/unavailability without blocking, but `cmd/baha/app_apply_lifecycle.go`, `cmd/baha/app_doctor_collect.go` and `cmd/baha/app_up_lifecycle.go` have no trusted source coverage on develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`. Existing new tests mainly exercise helpers and do not directly establish visible Apply/Up/Status/Doctor results or the precise Podman unchecked message and nonblocking status. The reviewer is preparing focused test/coverage follow-up in another isolated worktree under this existing desktop claim; same-PR exact coverage is permitted, and no broad runtime gate is to be launched or trusted policy bypassed. The candidate remains unpushed, unqualified and unaccepted.

## Review follow-up prepared — 2026-11-30

The independent reviewer prepared unpushed local `0bc954ab29ef9a7b8f582d498998eb28e04928eb` on `b52cf13cb4060c9bcae4941e4c15bd87b6a0602c`, in `a separate isolated local worktree`. It adds visible warning adapters and focused surface tests, plus additive exact coverage rows. Author reports coverage validation, diff-check and compile-only passed; no tests, CI or push. The static PR planner is resolved but still selects both existing broad Docker and Podman data-capabilities gates, and a separate native resolver picks Docker as its representative. Review the complete candidate and the genuine minimal required coverage; do not publish into a large run or weaken required checks. No acceptance or merge.

## Independent static review — 2026-11-30

A separate desktop review of exact local `0bc954ab29ef9a7b8f582d498998eb28e04928eb` against develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` found no code-level blocker: version mismatches remain errors, commit differences are nonblocking, and Podman identifies its health-only path as unchecked. Apply/Up display WARN; Status and Doctor retain READY/OK with explanatory detail, and the new tests exercise shared render/result adapters rather than full CLI invocations. This is static review only, not a claim of executed tests. The required exact-head PR Go-unit result is absent; static planning still selects both broad data-capabilities runtime gates, under separate review for relevance and cost. The candidate is not pushed, CI-qualified, accepted or merged.

## Focused CI selection assessment — 2026-11-30

Read-only analysis of the full `00093abcedbbf7bb5992256bccfe9732d9ecf83f..0bc954ab29ef9a7b8f582d498998eb28e04928eb` diff found that the existing trusted `runtime_specific: true` mapping for `cmd/baha/app_broker_diagnostics_test.go` causes both Docker and Podman native selections; a prior Docker-only observation covered only the follow-up diff and was incomplete. The full PR plan also selects both data-capabilities Runtime gates, each with a 50-minute job limit. They cover broader secrets/lifecycle behavior and do not specifically exercise the new named identity warnings. Existing base mappings cannot be removed by same-PR additive coverage. A focused trusted route for both affected engine contracts is being investigated without modifying w441's isolated #1901 test-fix work; do not trigger broad runs, weaken existing requirements, or treat the candidate as CI-qualified.

## Development reset disposition

Qualify broker build identity on an attributable candidate before reopening review. The previous PR #1820 link referred to a different requirement.

## Preserved unqualified broker work — 2026-12-04


The existing local product work is retained for resumption, not acceptance: `64ee2b59c58e9661fed710e21f206004ad17046a` adds strict commit-mismatch rejection; `b52cf13cb4060c9bcae4941e4c15bd87b6a0602c` changes this to a named build-identity state; `0bc954ab29ef9a7b8f582d498998eb28e04928eb` adds CLI-visible warning coverage. The commits form the recorded progression from `64ee` to `b52` to `0bc`; `b52cf13` is preserved on `codex/0428-271-broker-build-identity` and `0bc954a` on `codex/0428-271-review-fixes`. These branches are local and unqualified. None of the three commits is an ancestor of live Core `develop` `c84345c08f3077f2d9d574aaee8effecb3736e96`; no exact-current-head Hosted qualification or merge witness exists. Reconcile one candidate to current `develop`, address its documented review/coverage gaps, and verify before returning this card to Ready. No local paths or product completion are asserted.

The earlier wait on catalog card 0428-274 is resolved by the accepted #1822 baseline: its `cmd/baha/app_broker_compat_test.go` gate row is present with Docker and Podman data-capabilities surfaces. This satisfies coverage setup only; it does not qualify broker product behavior or restore the stale Ready state.


## Earlier candidate at 066798ce — 2026-12-04

Core PR [#1948](https://github.com/mcpdev80/baseharbor/pull/1948) is open at head `066798ce947b89c519b822535a6173ea8e104e85`; current run [47275524125](https://github.com/mcpdev80/baseharbor/actions/runs/47275524125) is queued, with source-format and Trusted Plan checks not yet complete. Earlier exact candidate run [47269180635](https://github.com/mcpdev80/baseharbor/actions/runs/47269180635) passed at its own head `30420350d2cfde949163fc806eefefebb0cb0efc`; it is prior evidence and does not qualify the new head. The live PR base is `e2d6abec6ee343a7acb40c553b129eba4c58620b`. Keep this card active and unaccepted pending the current exact-head qualification; do not treat unrelated #1820 Perses content as broker delivery.


## Exact qualification at 066798ce — 2026-12-04

Core #1948 is OPEN at exact head `066798ce947b89c519b822535a6173ea8e104e85`, still based on `5907f562962d59cdf82d5245a343f9629ab8e3a0`; GitHub reports BEHIND current develop after #1952. Exact run [47275524125](https://github.com/mcpdev80/baseharbor/actions/runs/47275524125) is fully SUCCESS: Affected Go packages, CLI-0..3, build/vet/gofmt, both Atomic data-capabilities jobs `144853372599`/`144853372643`, and PR Selected Checks `144868445772` all pass. This qualifies only that exact older head; do not merge it as current. Keep the local candidate preparation separate and require a normal current-base update plus fresh exact-head checks before any integration. No product acceptance or merge is claimed.

## Historical handoff before current-Develop refresh — 2026-12-04

[Core #1948](https://github.com/mcpdev80/baseharbor/pull/1948) is now open at `1dfc94209503c51ced2a959ae666ce8f829884e2`. It stays Planned while the existing candidate awaits a current-Develop refresh and exact Hosted qualification.

## Historical exact candidate snapshot — Hosted qualification started — 2026-12-04

Core #1948 was OPEN at exact head `85e0e82b9eee6fabfa5a5446aae0b3286429a9be`, updated on `develop` `e1632ea882c7de97bfc30dbb1d29d500b558a1fc`. Official `pull_request` run [47403085925](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925) started at `2026-12-04T18:56:50Z` on that head. Its synthetic integration snapshot is [23186f07e227360cb82a544a11e1232e0e746e6d](https://github.com/mcpdev80/baseharbor/commit/23186f07e227360cb82a544a11e1232e0e746e6d), with ordered parents `e1632ea882c7de97bfc30dbb1d29d500b558a1fc` then `85e0e82b9eee6fabfa5a5446aae0b3286429a9be`, tree `0ed118b96a86b4adb26dd3008316fbfdab80cb7c`. This records the candidate and run start as observed then; the terminal result and protected merge are recorded below.

The earlier hard-RED remains historical evidence: run [47260035116](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116), CLI-1 job [144797036373](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116/job/144797036373), failed the named `TestVerifyRuntimeBrokerBuildIdentityReportsDifferentConcreteCommits` because same-version broker commit divergence was silently accepted. It documents the prior behavior; it is not a result for the new head. The existing card scope and acceptance criteria remain unchanged, and 0428-271 is Active only while current qualification runs.

## Historical commit-divergence RED witness — 2026-12-04

The required different-commit regression was executed in the normal CLI-1 unit shard. Run [47260035116](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116), job [144797036373](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116/job/144797036373), is the historical `pull_request` RED witness. The job log checked out merge commit `e4b5c1a`, merging PR head `52a8cafcd7008a4d910de1aefc3879df01e9e49d` with the then-current Develop base `06e3d41513251cbb8614a4f57c678c0fe047c65e`; the test-only commit `38088b07fcf4a73adab0af50c7ab79eb3bbd160f` is in that PR head's ancestry. `TestVerifyRuntimeBrokerBuildIdentityReportsDifferentConcreteCommits` failed at its behavioral assertion, `same-version broker commit divergence was silently accepted`, rather than at compilation or fixture setup.

The same named test later passed in CLI-1 job [144902037271](https://github.com/mcpdev80/baseharbor/actions/runs/47291860569/job/144902037271) on PR head `1dfc94209503c51ced2a959ae666ce8f829884e2`. These historical RED/GREEN runs establish the regression's execution path and behavior. At the time this note was written, they did not qualify the then-current candidate; the new exact-head qualification and merge are recorded below.

## Stage A — exact merged candidate under review — 2026-12-04

Core #1948 is protected-merged to `develop` as [0a2b59af8e65226556ca8a120799508af3f51af4](https://github.com/mcpdev80/baseharbor/commit/0a2b59af8e65226556ca8a120799508af3f51af4), with exact reviewed PR head `85e0e82b9eee6fabfa5a5446aae0b3286429a9be`, ordered parents `e1632ea882c7de97bfc30dbb1d29d500b558a1fc` and `85e0e82b9eee6fabfa5a5446aae0b3286429a9be`, and tree `0ed118b96a86b4adb26dd3008316fbfdab80cb7c`. Live GitHub confirms the merge to `develop` at `2026-12-04T19:23:37Z`; the live Develop ref is the merge commit.

Official exact-head `pull_request` run [47403085925](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925) completed SUCCESS. The live log for CLI-1 job [145286557645](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286557645) records `TestVerifyRuntimeBrokerBuildIdentityReportsDifferentConcreteCommits pass`; the affected-Go packages job [145286557454](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286557454) and trusted plan [145286431588](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286431588) succeeded. Native Podman [145286666133](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286666133) and Native Docker [145286666188](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286666188) passed. The existing Atomic Podman [145288233209](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145288233209) and Atomic Docker [145288233225](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145288233225) runtime steps passed, and Required App 15368 [145302179488](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145302179488) succeeded. The genuine earlier RED remains the exact historical job and test above; it is separate from this current passing run.

This Stage A binds the card to the exact merged candidate for independent review. It does not record acceptance; the existing acceptance criteria, product scope, and 0428-274 dependency remain unchanged.

## Stage B — acceptance — 2026-12-04

The published Stage-A Review is the exact parent snapshot `aca9b07e09eacaf46f4067517718764461f8ec89`; it carries the same card and live merge witness as the previously reviewed Stage-A commit. The live witness confirms Core #1948 merged to `develop` at exact head `85e0e82b9eee6fabfa5a5446aae0b3286429a9be`, merge commit `0a2b59af8e65226556ca8a120799508af3f51af4`, and merge time `2026-12-04T19:23:37Z`. The ordered parents and tree match the tested integration snapshot recorded in Stage A.

The exact-head Hosted run [47403085925](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925) completed successfully. CLI-1 job [145286557645](https://github.com/mcpdev80/baseharbor/actions/runs/47403085925/job/145286557645) records the named `TestVerifyRuntimeBrokerBuildIdentityReportsDifferentConcreteCommits` pass, following the documented historical behavioral RED in run [47260035116](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116), job [144797036373](https://github.com/mcpdev80/baseharbor/actions/runs/47260035116/job/144797036373). The affected-Go job, both Native Docker/Podman gates, both Atomic Docker/Podman runtime steps, and Required App 15368 also passed at the exact candidate, as detailed in Stage A.

This accepts only the existing 0428-271 broker build-identity scope and its recorded criteria. The separate 0428-274 baseline dependency remains part of the task history and is already accepted; 0428-271 adds no CI/catalog scope. No unrelated Perses work is included.
