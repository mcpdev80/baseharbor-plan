---
id: t-20261117-hunt-signals-102
release: v0.4.28
repos: [mcpdev80/baseharbor]
card_number: "0428-102"
title: "application-Klasse fehlt in der Signal-Registry"
kanban_status: closed
kanban_lane: closed
kanban_title: 0428-102 · App-Klasse fehlt in der
kanban_summary: ""
sources: []
source_note: "hunt hunt-signals befund-1 (akte: evidence/r28-welle3-2026-11-16/hunt-signals/befund-1.md)"
depends_on: [t-20261117-trace-probe-adapter-gap, t-20261117-docker-loki-ingestion-timeout]
owner: ""
blocker: ""
wait_reason: ""
resolution: accepted
superseded_by: ""
prs: [mcpdev80/baseharbor#1677]
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle3-2026-11-16/hunt-signals/befund-1.md", "https://github.com/mcpdev80/baseharbor/pull/1677", "https://github.com/mcpdev80/baseharbor/actions/runs/44031866829", "https://github.com/mcpdev80/baseharbor/pull/1679", "https://github.com/mcpdev80/baseharbor/commit/0ec4706b12c8fa869a2c23db18b6cab4f91f2178", "https://github.com/mcpdev80/baseharbor/commit/dd62b9d30d96ee988e6f914fe86c4d15bf762512", "https://github.com/mcpdev80/baseharbor/actions/runs/44427948182", "https://github.com/mcpdev80/baseharbor/commit/97a840e54dd037949cea3e6ae2614621f637eefb", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-18/codex-welle3-review/1677.md"]
card_short_title: App-Klasse fehlt in der
---

## Owner decision — 2026-11-17

Owner decision (2026-11-17): Unblock for implementation. Integrate the already merged 0428-108 trace adapter fix, resolve the Docker/Loki ingestion failure tracked under 0428-113 with the owning lane, rebase PR #1677 onto current develop, and rerun exact-head targeted CI plus the required observability acceptance tests. Do not merge while relevant gates are red.

- [x] t-20261117-hunt-signals-102 · application-Klasse fehlt in der Signal-Registry #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1677](https://github.com/mcpdev80/baseharbor/pull/1677)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle3-2026-11-16/hunt-signals/befund-1.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1677), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/44031866829), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1679), [proof 5](https://github.com/mcpdev80/baseharbor/commit/0ec4706b12c8fa869a2c23db18b6cab4f91f2178), [proof 6](https://github.com/mcpdev80/baseharbor/commit/dd62b9d30d96ee988e6f914fe86c4d15bf762512), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/44427948182), [proof 8](https://github.com/mcpdev80/baseharbor/commit/97a840e54dd037949cea3e6ae2614621f637eefb), [proof 9](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle4-2026-11-18/codex-welle3-review/1677.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261117-trace-probe-adapter-gap](t-20261117-trace-probe-adapter-gap.md), [t-20261117-docker-loki-ingestion-timeout](t-20261117-docker-loki-ingestion-timeout.md)  
**Required by:** [t-20261117-hunt-signals-103](t-20261117-hunt-signals-103.md), [t-20261117-hunt-signals-104](t-20261117-hunt-signals-104.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1677](https://github.com/mcpdev80/baseharbor/pull/1677)  
**Source:** 
<!-- /generated:links -->

Einzelschritte in der referenzierten hunt-akte (befund-1.md); Umsetzung als normale task-kette (claim -> branch -> CI -> evidence -> review).


## Test binding

- **Test binding (select exactly one):** ☑ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Tests: `internal/observability.TestListApplicationMetricsRequiresExplicitClassAndApplicationScope`; `internal/metrics.TestBindWritesAttributedTargetAndPrunesOnlySameApplication`; `internal/metrics.TestVerifyProviderAndApplicationSourcesSkipsOnlySnapshotMetadata`; existing `internal/metrics.TestWorkloadOnlyRegistersSharedSnapshotOnDeploy`.
- Local route: `go test ./internal/observability ./internal/metrics -count=1` passed at PR head `58db26baf9dcd80566dcbb0042eed2818e5af822`; `go vet ./internal/observability ./internal/metrics` passed. Compile-only checks for updated List call sites in `cmd/baha` and `internal/identityprovider` passed.
- CI trigger/route: Ready PR #1677 with changed Go source paths selected `PR · Go unit · packages`, `PR · Go unit · owner`, `PR · Validation · go-build`, `PR · Validation · go-vet`, and `PR · Validation · identity-provider-package-tests`. Run [44031866829](https://github.com/mcpdev80/baseharbor/actions/runs/44031866829) is exact-head. Go unit shards, package/owner unit checks, build, vet, identity-provider package checks and Docker identity passed. Docker observability failed. Job 133865952530 terminally failed at guided-up-consented: prometheus:bh-atomic-docker-observability-demo-dev is a native OTLP trace source with no runtime probe adapter. The preceding --confirm-candidate refusal is the expected negative-consent assertion; the confirmed flow then fails on trace verification. The offending source is already present on origin/develop (internal/application/runtime_observability.go); #1677 does not change it. Develop advanced from the PR base after #1575 and #1577 merged; latest verified remote develop is ed55d893374b593a7a6032f0de496ca9920ad08d. Keep #1677 unmerged; 0428-108 now owns the same root-cause fix; keep #1677 scoped, wait for 0428-108 acceptance/merge, then rebase and rerun exact-head checks.
- The CI plan selected Docker observability for this PR; no Podman runtime job was selected. Acceptance remains open until the failure is diagnosed and applicable exact-head checks are green.


## Review fix prepared for the next push

- Exact-diff review found application metrics verification filters the registry by app name but not by environment, while IDs are keyed by app+environment and pruning is environment-specific. Fixed in separate local commit `f7b9275dddf2ab0d508df44912e4aac8d8a3fa88`: verification skips IDs outside the current app/environment prefix, with a regression fixture registering the same app in dev and prod and asserting only the current environment is queried.
- Verified on that commit: the targeted regression test, `go test ./internal/observability ./internal/metrics -count=1`, `go vet ./internal/observability ./internal/metrics`, and `git diff --check` pass. Commit remains local/unpushed until the planned 0428-108 hop so the next candidate run includes both fixes. No exact-head CI claim for this commit yet.

## CI failure triage

- Exact run [44031866829](https://github.com/mcpdev80/baseharbor/actions/runs/44031866829), Docker observability job [133865952530](https://github.com/mcpdev80/baseharbor/actions/runs/44031866829/job/133865952530), failed in TestObservabilityFullStackAcceptanceInCI on the consented guided-up path. The non-consented candidate refusal is the expected security assertion.
- Side-find (`--confirm-candidate`, no new card): bounded failure summary in job 133865952530 at log lines 3176-3181 contains both the expected negative-consent message (`:3179`) and the distinct actual failure, `native OTLP trace source ... has no runtime probe adapter` (`:3180`), followed by the consented-path exit (`:3181`). The refusal is implemented at `cmd/baha/app_candidate_consent.go:148-152` (message at `:150`) and the full-stack fixture proceeds to the consented apply at `cmd/baha/app_observability_acceptance_test.go:190`; the terminal assertion is trace queryability at `:249-250`. Thus the bounded summary does not indicate a `--confirm-candidate` gate defect: the refusal is an expected negative-consent assertion, while the separately failing trace assertion is owned by 0428-108. No extra card is warranted.
- Root cause verified from job logs and source: app workload traces are recorded with ProviderPrometheus, Mode Native, Protocol otlp, and a symbolic runtime target; runtimeComponentTraceProbe only supports RuntimeBroker and RuntimeExecutor. This code is already in develop at 4bab986dc; #1677 only touches registry/list/metrics verification paths and does not introduce the trace source.
- Base freshness also changed: latest verified remote develop is ed55d893374b593a7a6032f0de496ca9920ad08d following #1575 and #1577. Branch head remains 58db26baf9dcd80566dcbb0042eed2818e5af822. Coordinator confirmed that 0428-108 is already active on this same root cause and received the independent reproduction as a fourth regression; 0428-102 waits for 0428-108 before rebase and exact-head rerun.


## Dependency refresh - 2026-11-17

- 0428-108 now has PR [#1679](https://github.com/mcpdev80/baseharbor/pull/1679), but it is still in progress: current remote head `af2fb5f6` is incomplete and exact run [44040963470](https://github.com/mcpdev80/baseharbor/actions/runs/44040963470) failed compile/test checks. Do not rebase or rerun #1677 against this candidate.
- Latest verified `origin/develop`: `4094448543359a13ba312119304f1f70d3bc40a9`. Keep #1677 blocked on 0428-108 acceptance; preserve local environment-isolation commit `f7b9275d` for the combined post-dependency candidate.


- 0428-108 has advanced from the incomplete `af2fb5f6` candidate to complete PR head `082cefab0d5a2624031daa520e52c14f17379a69`; exact run [44042477049](https://github.com/mcpdev80/baseharbor/actions/runs/44042477049) completed successfully; independent review remains open. #1677 stays blocked pending accepted 108 and then a fresh develop rebase.


- 0428-108 review requires provider-scoped reconciliation and pruning, including the real empty-desired runtime-component caller, with a same-ID foreign-provider regression. Run #44042477049 is green only on pre-review head 082cefab; it is not acceptance evidence for the follow-up changes.


- 0428-108 has pushed provider-scoped registry correction `39810520b5b1b7859faee4d9b489a4864a150948`; clean-checkout `go build ./...`, affected-package vet, observability tests, and focused application trace/empty-desired tests pass. Exact CI [44046875648](https://github.com/mcpdev80/baseharbor/actions/runs/44046875648) is active. Keep #1677 blocked pending this exact head's gates and acceptance, then rebase against current develop.


## Dependency accepted - 2026-11-17

- 0428-108 / PR #1679 is accepted and merged at 0ec4706b12c8fa869a2c23db18b6cab4f91f2178; current develop is that SHA. The blocker is cleared and 0428-102 is active again.
- PR #1677 still points at head 58db26baf9dcd80566dcbb0042eed2818e5af822 and is four commits behind develop. Rebase the lane, preserve local environment-isolation commit f7b9275dddf2ab0d508df44912e4aac8d8a3fa88, then push and run exact-head selected checks.

## Candidate refresh - 2026-11-17

- After prerequisite 0428-108 merged as develop commit `0ec4706b12c8fa869a2c23db18b6cab4f91f2178`, integrated latest develop into the existing PR branch with a normal merge commit (`merge develop for 0428-102 freshness`) and retained the task fix as commit `ad2f5f5db9dbdd7553e5e523ed553c308638bafc`. A rebase would require force-pushing the shared PR branch, prohibited by repository policy.
- Published the branch update normally; PR #1677 exact head is `ad2f5f5db9dbdd7553e5e523ed553c308638bafc`. Fresh run [44048634632](https://github.com/mcpdev80/baseharbor/actions/runs/44048634632) is in progress; selected Go unit/build/vet/identity-provider jobs and source-format checks are running. Runtime-selection result is still pending.
- At this exact candidate, `git diff --check`, `go test ./internal/observability ./internal/metrics -count=1`, and `go vet ./internal/observability ./internal/metrics` passed. The diff does not modify `security.go`. Exact-head acceptance remains open pending all selected run jobs and independent final PR diff review.

- Run [44048634632](https://github.com/mcpdev80/baseharbor/actions/runs/44048634632) exposed an integration compile error after #1679 changed `observability.List` to distinguish application sources: six existing direct call sites in `internal/application/runtime_observability_trace_source_test.go` still used the old signature. The exact-head `go-vet` job failed on this; this run is superseded by the corrective candidate.
- Updated the six direct `List` call sites with explicit application-source exclusion, preserving provider listing behavior. `go vet ./...`, the targeted runtime observability regressions, and `git diff --check` passed locally. Corrective commit [d144945af13641e5bdb1564f77b807b2d52b81cb](https://github.com/mcpdev80/baseharbor/commit/d144945af13641e5bdb1564f77b807b2d52b81cb) is pushed to PR #1677. Awaiting its fresh selected CI run; no acceptance until it is green.
- Exact-head run [44049176474](https://github.com/mcpdev80/baseharbor/actions/runs/44049176474) passed workflow policy, source format, all Go unit shards, Go build/vet, identity-provider tests, and Docker identity. Docker observability reached the consented workload path and successfully scraped metrics, then failed while querying Loki log ingestion for `prometheus/workload`: the Loki API request timed out after 47.4s (`context deadline exceeded`). The preceding candidate-consent refusal is the expected negative-consent assertion. This is an actual unresolved runtime-gate failure; rerun only this failed gate on the same head to determine reproducibility before acceptance.
- Additional local verification at `d144945af13641e5bdb1564f77b807b2d52b81cb`: `go vet ./...`, full `go test ./internal/application -count=1` (277s), and `go build ./...` passed. Runtime gate remains open pending diagnosis.


## Handoff - 2026-11-17 — [SUPERSEDED 2026-11-19: prerequisites #1679/#1680 merged, review worker claim am band (active/review worker); der ZWEIFEL-stop gilt nicht mehr als arbeitsanweisung, review/refresh laeuft in der review worker-lane. Kein Worker editet/pusht #1677 — verifiziert: 4 laufende lanes gehören zu 118/120/117/119]

**ZWEIFEL / not accepted.** The implementation and unit/build/vet checks are complete, but PR #1677 cannot be accepted while the selected Docker observability gate repeatedly times out querying Loki for prometheus/workload. Two executions at exact head d144945af13641e5bdb1564f77b807b2d52b81cb failed with context deadline exceeded after the metrics scrape passed; the expected negative-consent assertion is separate. See [0428-113](t-20261117-docker-loki-ingestion-timeout.md), [run 44049176474](https://github.com/mcpdev80/baseharbor/actions/runs/44049176474), and [candidate commit](https://github.com/mcpdev80/baseharbor/commit/d144945af13641e5bdb1564f77b807b2d52b81cb). PR #1677 remains open and unmerged. This lane stops work on 0428-102 and moves to next independent Ready card 0428-105; 0428-113 is queued for a separate lane to diagnose the gate failure.

Prerequisites now satisfied: #1679 and #1680 merged. review worker claims exact-head diff/evidence review, non-force freshness merge to develop 9a37b4bc, and required targeted plus observability checks; no merge before all gates pass.

0428-102 accepted: exact PR head dd62b9d30 passed required run 44427948182; MERGE acceptance recorded in PR comment 6995803623; merged to develop as 97a840e54.

MERGED: merge commit 97a840e54dd037949cea3e6ae2614621f637eefb auf develop; exakter PR-head dd62b9d30d96ee988e6f914fe86c4d15bf762512, exact-run 44427948182 SUCCESS, ACCEPT kommentar 6995803623 (Review in eigener lane-uebernahme, kein worker jemals auf 1677). Runtime-/ORAS-debt liegt ausdruecklich bei 0428-114, nicht hier

END_DONE 0428-102: exact head dd62b9d30, run 44427948182 SUCCESS, squash merge 97a840e5; CI cost 34.75 hosted runner-minutes.
