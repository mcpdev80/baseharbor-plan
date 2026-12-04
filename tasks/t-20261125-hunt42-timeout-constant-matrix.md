---
id: t-20261125-hunt42-timeout-constant-matrix
card_number: "0428-315"
card_short_title: "status timeout matrix"
type: task
areas: [cli]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Keep the CLI application-status timeout matrix explicit and stable while sharing constants only for operations with identical…
kanban_title: 0428-315 · status timeout matrix
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1882]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1882", "https://github.com/mcpdev80/baseharbor/commit/7e15a7b830af64b530d64457ea9759968068bbea", "https://github.com/mcpdev80/baseharbor/commit/451db75f28fbf729016013025fddb2d473cf6138", "https://github.com/mcpdev80/baseharbor/actions/runs/47248648709", "https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144758434657", "https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144765504953", "https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144759008664"]
kanban_owner_hold: false
kanban_followup_needed: ""
merge_heads: ["mcpdev80/baseharbor#1882@7e15a7b830af64b530d64457ea9759968068bbea"]
active_pr: 1882
head_sha: 7e15a7b830af64b530d64457ea9759968068bbea
---

- [x] t-20261125-hunt42-timeout-constant-matrix · application status timeout matrix #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1882](https://github.com/mcpdev80/baseharbor/pull/1882)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1882), [proof 2](https://github.com/mcpdev80/baseharbor/commit/7e15a7b830af64b530d64457ea9759968068bbea), [proof 3](https://github.com/mcpdev80/baseharbor/commit/451db75f28fbf729016013025fddb2d473cf6138), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144758434657), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144765504953), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144759008664)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1882](https://github.com/mcpdev80/baseharbor/pull/1882)  
**Source:** 
<!-- /generated:links -->

## Goal

Keep the CLI application-status timeout matrix explicit and stable while sharing constants only for operations with identical semantics.

## Scope

- Product diff is limited to `cmd/baha/app_observe.go` and `cmd/baha/app_status_versions_test.go` at Core head `7e15a7b830af64b530d64457ea9759968068bbea`.
- Preserve the existing values: whole status 120s; required secret 40s; OpenBao, RabbitMQ, and MongoDB 30s; PostgreSQL 15s; broker, Valkey, and logs 10s.
- Do not align or change Tempo trace-query, provider reconciliation, SeaweedFS, readiness, or other operation-specific budgets. No planner, coverage catalog, workflow, or unrelated product changes.

## Acceptance

- Exact Core PR #1882 head `7e15a7b830af64b530d64457ea9759968068bbea` is independently reviewed and merged normally as `451db75f28fbf729016013025fddb2d473cf6138`.
- The effective product diff contains only the two CLI paths above; aliases share timeout constants only where the operation semantics match, and all listed durations remain unchanged.
- Named regression `cmd/baha::TestApplicationStatusTimeoutMatrixValues` checks all nine matrix values. Test binding is **normal auto-discovery** in `./cmd/baha`; the exact hosted CLI shard records this test as `pass`.
- On the exact PR head, Hosted run 47248648709 completed successfully. Job 144758434657 (`PR · Go unit · cli-1`) executed the named test and recorded PASS; job 144765504953 (`PR Selected Checks`, GitHub Actions app 15368) passed; selected Docker data-capabilities job 144759008664 passed.
- Stage A records the verified product head and merge head while leaving the card in Review. Stage B may close and accept only after the generated GitHub witness matches PR #1882's exact head and merge SHA.

## Required checks and test binding

- Existing `PR · Go unit · cli-1` shard, on `pull_request` for the exact Core head, uses the fail-closed discovered CLI test inventory. `TestApplicationStatusTimeoutMatrixValues` hashes to this shard and the run's per-test ledger records `pass`.
- The relevant trigger is a change under `cmd/baha/`; the trusted planner selected the existing Docker data-capabilities runtime gate for this exact PR. Record its live job result without treating it as a substitute for the named unit test.
- No new test registry, check, native gate, CI mapping, or workflow is introduced by this card.

## Dependencies and file ownership

- Product scope: `cmd/baha/app_observe.go`, `cmd/baha/app_status_versions_test.go`.
- The former shared `scripts/pr-gate-coverage.json` ownership hold applied to an earlier proposed patch and is historical; the merged exact patch does not touch that file.

## Handoff

- Stage A commit `114b329bc18f47db21934f61cd68e79962837a79` records the exact merged product head, named test ledger, required check and Docker runtime result; it left the card in Review.
- Stage B generated the GitHub witness with `scripts/witness.py write --head 7e15a7b830af64b530d64457ea9759968068bbea mcpdev80/baseharbor 1882`, verified it against the live PR and the supplied merge receipt, then closed and accepted without changing product scope or the reviewed PR/head set.

## Historical intake and scope narrowing

The 2026-11-25 H-V42 intake compared Tempo trace-query, provider reconciliation, and SeaweedFS timeout values and proposed a broad timeout-matrix alignment. The merged #1882 patch and exact-head review narrowed the accepted product work to the two CLI application-status files above. The other systems keep their distinct budgets and are not acceptance requirements for this card.

## PO disposition — 2026-12-02

PR #1882 is OPEN/BEHIND at `78ab390579afeb483fb1c181ad9eb11e0e317ea3`, and its current eight-file diff matches the scoped timeout task. Clear the stale w400 owner; old w402 work remains historical under the clean-restart rule. Keep the card planned and unclaimed. The shared catalog path currently overlaps active #1874/0428-306, so Flash must wait for that lane's terminal run and release before dispatching this card. No CI rerun is authorized by this disposition.

2026-12-02 Luna disposition after w616 release: PR #1882 remains OPEN/BEHIND at remote head 78ab390579afeb483fb1c181ad9eb11e0e317ea3; Run 46055569861 at that head has PR Trusted Plan and PR Selected Checks FAILURE. The announced workers/evidence/w616-0428-315-315timeoutmatrix/EVIDENCE.md is not present in the shared workspace, so no successful candidate handoff is established. Keep the existing PR; restart in a fresh isolated lane from the current remote head, merge current develop normally and push with ls-remote verification, then observe Hosted checks at the new exact head to terminal. Do not run local tests; format/vet/build are non-test prechecks only. Preserve the released detached worktree and its untracked outputs; do not clean it or reuse it. Classify the 13 reported pre-existing internal/application failures with their actual hosted run evidence before any acceptance.

2026-12-02 PO disposition after w621 terminal evidence: lane released, candidate retained, no acceptance. In-scope evidence is preserved at coordinator/evidence/w621-0428-315-315observe.md. Work may resume after out-of-scope regression fixes land on develop and a new exact candidate is qualified.

2026-12-02 correction after Flash event 3175 and direct inspection of terminal job logs 143417032613, 143417032781, 143417032813. Prior PO note misattributed the failures to #1379/0428-291; this is withdrawn. Actual failed wrapper test: cmd/baha/context_terminal_test.go:467, zsh executable missing. No acceptance or bypass.

## Historical technical holds — 2026-12-02

The then-current PR candidate was held: [run 46055569861](https://github.com/mcpdev80/baseharbor/actions/runs/46055569861) was red on stale head `78ab390579afeb483fb1c181ad9eb11e0e317ea3`, and [run 46868731087](https://github.com/mcpdev80/baseharbor/actions/runs/46868731087) reported stale/unresolved Trusted Plan coverage for `internal/application/timeouts.go` and `internal/application/timeouts_test.go`; its candidate-added check repeated that unresolved coverage; `PR · Affected Go packages` failed `TestEndToEndInstalledZshAndFishWrappers` because zsh was absent from PATH. The shared `scripts/pr-gate-coverage.json` hold for 0428-306 also applied to that earlier proposed catalog change. Those were real holds on that candidate, not on the final two-file CLI patch. The final patch moved the timeout aliases and their matrix test into `cmd/baha`, changed no shared coverage file, and was qualified on exact head `7e15a7b830af64b530d64457ea9759968068bbea`.


## Stage A product qualification — 2026-12-04

Core #1882 merged normally from base `52608e969fa3f097c8824b059e29df0b98018a83`: exact reviewed head `7e15a7b830af64b530d64457ea9759968068bbea`, merge `451db75f28fbf729016013025fddb2d473cf6138`. Hosted run [47248648709](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709) completed successfully. Its [CLI-1 job](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144758434657) recorded `TestApplicationStatusTimeoutMatrixValues pass`; [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144765504953) passed; selected [Docker data-capabilities job](https://github.com/mcpdev80/baseharbor/actions/runs/47248648709/job/144759008664) passed. These facts were recorded in Stage A while the plan card remained in Review pending the migration witness.

## Stage B witness acceptance — 2026-12-04

The actual `scripts/witness.py write` output matches the live merged PR and supplied receipt on PR number, exact head, merge SHA, and merge time. The live PR base is `develop` at `52608e969fa3f097c8824b059e29df0b98018a83`. The record is: #1882, `7e15a7b830af64b530d64457ea9759968068bbea`, `develop`, `451db75f28fbf729016013025fddb2d473cf6138`, `2026-12-04T02:20:59Z`. `migration/witness/records.json` now contains 12 records; #1882 is the only new record. The reviewed PR/head pair is unchanged. With all card criteria satisfied, 0428-315 is accepted and closed.
