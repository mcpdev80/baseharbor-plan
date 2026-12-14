---
id: t-20261129-trusted-plan-additive-coverage
card_number: "0428-355"
card_short_title: "validate additive source"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Allow a product PR to register coverage for the exact source paths it changes. The Trusted Plan must require every focused gate…
kanban_title: 0428-355 · validate additive source
priority: "high"
depends_on: [t-20261214-trusted-ha-native-registration]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894, mcpdev80/baseharbor#1910, mcpdev80/baseharbor#1915, mcpdev80/baseharbor#2030]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1894@93c7d15625639fbdc7e52d056b4efb4cbad2368c", "mcpdev80/baseharbor#1910@ec87a40e3d81628cdf4374f148362faac6aab278", "mcpdev80/baseharbor#1915@a6a6ef0869699f2c435f9ac365244862c5f7a8d4", "mcpdev80/baseharbor#2030@3202ad34ef5e879a3b790aa7ede87e5b870281cf"]
evidence:
  - "https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151896329630"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151896329826"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151901575980"
  - "https://github.com/mcpdev80/baseharbor/commit/1a385f35380888d2ab627b80094545bfcd6fff9d"
  - "https://github.com/mcpdev80/baseharbor/pull/1894"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/46282620242"
  - "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/46311565846"
  - "https://github.com/mcpdev80/baseharbor/pull/1915"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/46416613010"
  - "https://github.com/mcpdev80/baseharbor/pull/1894"
  - "https://github.com/mcpdev80/baseharbor/actions/runs/46282620242"
---

- [x] t-20261129-trusted-plan-additive-coverage · 0428-355 CI: validate additive source coverage in same PR #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894), [baseharbor#1910](https://github.com/mcpdev80/baseharbor/pull/1910), [baseharbor#1915](https://github.com/mcpdev80/baseharbor/pull/1915), [baseharbor#2030](https://github.com/mcpdev80/baseharbor/pull/2030)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151896329630), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151896329826), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151901575980), [proof 4](https://github.com/mcpdev80/baseharbor/commit/1a385f35380888d2ab627b80094545bfcd6fff9d), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46311565846), [proof 9](https://github.com/mcpdev80/baseharbor/pull/1915), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/46416613010), [proof 11](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/46282620242)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-trusted-ha-native-registration](t-20261214-trusted-ha-native-registration.md)  
**Required by:** [t-20261122-native-plan-self-selection](t-20261122-native-plan-self-selection.md), [t-20261214-unified-cli-ha-catalog-admission](t-20261214-unified-cli-ha-catalog-admission.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894), [baseharbor#1910](https://github.com/mcpdev80/baseharbor/pull/1910), [baseharbor#1915](https://github.com/mcpdev80/baseharbor/pull/1915), [baseharbor#2030](https://github.com/mcpdev80/baseharbor/pull/2030)  
**Source:** 
<!-- /generated:links -->

## Goal

Allow a product PR to register coverage for the exact source paths it changes. The Trusted Plan must require every focused gate established by trusted evidence for those paths and preserve all obligations selected by the trusted base.

## Scope

- Review the merged source-coverage implementation in [BaseHarbor PR #1894](https://github.com/mcpdev80/baseharbor/pull/1894) against the [independent review finding on gate selection](../evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md).
- Assess new or previously unowned `cmd/` and `internal/` source paths and mixed changes that also touch trusted-owned paths. Cover exact same-PR ownership and the completeness of focused Area and Native gate selection through the blocking executor and final result. Derive the affected gate set by path and keep release-only checks on their existing routes. The Owner superseded the historical global union proposal on 2026-12-04.
- [0428-388](t-20261201-trusted-candidate-source-coverage.md) supplies same-PR source registration. [0428-367](t-20261201-trusted-base-candidate-gate-routing.md) supplies trusted-base and candidate-only dispatch separation. [0428-422](t-20261202-r28-ci-pr-integration-binding.md) supplies Owner-controlled native bindings for its named PRs. Source completeness for 0428-355 requires its own path-specific proof.

## Acceptance

- Identify each exact changed source path from the verified diff. For each path, record the trusted basis for the expected focused gate IDs, the exact tests and fixtures that cover the affected behavior, and the blocking jobs that execute them. The expectation must come from the verified base or independently reviewed trusted evidence bound to the exact candidate and paths. Candidate-declared `surfaces` and native associations are inputs to validate.
- Same-PR source entries must use exact, unique, schema-valid changed paths. Candidate input may add coverage while preserving every trusted-base mapping, selected gate, native obligation and blocking route. Fail closed when required path ownership, focused coverage or its blocking executor cannot be established, including missing, invalid, duplicate, unrelated or unresolved mappings. Preserve existing behavior for fully classified changes without candidate additions.
- The regression must use the same changed path and trusted expected gate set in both cases. Complete coverage must select the expected focused IDs and carry them through the planner, applicable matrix and required final check. Omitting or narrowing candidate-declared coverage must either leave every expected gate required through trusted selection or block the PR as unresolved. Include an applicable Native gate in this assertion and preserve trusted-base obligations in a mixed change. The final check must fail if an expected blocking result is missing, skipped or unsuccessful.
- Hosted evidence must identify the exact candidate and trusted base SHAs, changed paths, expected and actual focused gate IDs, exact regression test IDs, selected check or gate, selecting path or event, and terminal result. Show the positive and negative assertions executed without skips. Require actual Docker and rootless Podman/Quadlet gate execution when the reviewed path affects both. Independent exact-head review must link this evidence to the criterion before acceptance.

## Required checks

- **Test binding** — Contract via the existing required planner suite. Bind the regression in `scripts/test_pr_ci_fallback.py` to `PR · Validation · pr-planner-tests` and verify that the changed planner or test paths select that check on the applicable ready PR event.
- Verify `PR · Trusted Plan`, the applicable Native plan and the required `PR Selected Checks` using the exact expected gate IDs and blocking job results. Use the existing focused jobs selected by the paths.

## Public status history and evidence

[0428-442](t-20261214-trusted-ha-native-registration.md) records the accepted trusted gate registration and the same-path planner regression for complete, omitted and narrowed candidate coverage. [BaseHarbor #2030](https://github.com/mcpdev80/baseharbor/pull/2030) associates the changed `cmd/baha/update_ha_recovery_runtime_test.go` fixture with the two trusted gates. The [selected PR run](https://github.com/mcpdev80/baseharbor/actions/runs/49357713635) passed on head `3202ad34ef5e879a3b790aa7ede87e5b870281cf` and Develop base `710a78192bdd4bfa0a2616c49387aa652132c1bf`.

`TestCoreHACutoverRollbackRuntimeAcceptance` ran on the exact integration `ea44184017abd4210dd21873c8b4f0b421d6ac51` through the [Docker native gate](https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151896329630) and the [rootless Podman native gate](https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151896329826). Both logs recorded a successful switchover and physical SQL/WAL restore after an injected replica failure, with the old volumes preserved. The [required aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/49357713635/job/151901575980) passed, and the [Develop merge](https://github.com/mcpdev80/baseharbor/commit/1a385f35380888d2ab627b80094545bfcd6fff9d) has the tested integration tree.

### Earlier evidence

Finding 1 was raised on head `1662f4a3e70d236dba1994f054bae90d2c571844`, where the required final check passed with no Native gate selected. The read-only comparison traced it to final head `93c7d15625639fbdc7e52d056b4efb4cbad2368c`, merged into `develop` as `5d7386ffed4531afe264a4195271cd19f9c5cb73`. [Earlier independent review](../evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md) · [BaseHarbor PR #1894](https://github.com/mcpdev80/baseharbor/pull/1894)

The changed `scripts/test_pr_ci_fallback.py` fixture uses the synthetic source path `internal/coreupdate/ha_spilo_compose.go`. The final planner and Native selector both apply additive coverage, and the catalog maps the fixture's declared surface to the focused gate `atomic/docker/data-capabilities`. The comparison checked the planner test and required-final route, and the published merge record lists successful planner tests, Native gate planning and `PR Selected Checks` on that head. [Final fixture](https://github.com/mcpdev80/baseharbor/blob/93c7d15625639fbdc7e52d056b4efb4cbad2368c/scripts/test_pr_ci_fallback.py#L98-L108) · [Gate mapping](https://github.com/mcpdev80/baseharbor/blob/93c7d15625639fbdc7e52d056b4efb4cbad2368c/scripts/pr-gate-coverage.json#L3126-L3142) · [Final workflow](https://github.com/mcpdev80/baseharbor/blob/93c7d15625639fbdc7e52d056b4efb4cbad2368c/.github/workflows/ci.yml) · [Merge evidence](../evidence/2026-11-30/1894-merge-review-reconcile.md)

**Assignment blocker.** The card remains Planned. Finding 1 still lacks an independently trusted minimum for this new path and same-path negative proof that candidate omission or narrowing cannot drop the Native obligation. Before assigning a product follow-up, use `internal/coreupdate/ha_spilo_compose.go` and the same independently justified trusted gate set in both cases of a planner regression. The positive case must require every justified focused gate through `PR Selected Checks`. The negative case must fail closed when candidate coverage is omitted or narrowed, or show that trusted selection independently retains the full obligation, including Native coverage. An independent review must then bind both results to merged #1894.

At Core `49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49`, the existing `TestCoreHACutoverRollbackRuntimeAcceptance` stopped on rootless Docker during initial Patroni inspection while replica lag was still unknown. A second diagnostic run added a bounded startup wait to the test fixture and used the same Core image and zero-lag requirement. It verified the initial quorum, captured the physical backup and DCS checkpoint, and ran `HAPostgresComposeCheckpoint.Stage` and `RewriteOwnedSpiloImages`. The running cluster then exceeded the permitted replay lag before the first replica could be recreated. The run failed at that check. [HA fixture](https://github.com/mcpdev80/baseharbor/blob/49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49/cmd/baha/update_ha_recovery_runtime_test.go#L29-L35) · [Spilo staging](https://github.com/mcpdev80/baseharbor/blob/49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49/internal/coreupdate/ha_spilo_compose.go#L177-L204) · [Pre-mutation quorum check](https://github.com/mcpdev80/baseharbor/blob/49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49/internal/coreupdate/patroni_cluster_roll.go#L66-L82)

This establishes that the fixture reaches the exact Compose source on Docker. A passing switchover and SQL rollback, native execution on rootless Podman/Quadlet, and an independently reviewed binding to the blocking PR checks remain outstanding. The existing HA workflow selects the fixture only on its historical push route. [HA workflow selection](https://github.com/mcpdev80/baseharbor/blob/49fe7fa4d64ca096a1ff8fb64d022e950e9b4c49/.github/workflows/targeted-integration.yml#L893-L923)

[PR #1910](https://github.com/mcpdev80/baseharbor/pull/1910) merged as `00093abcedbbf7bb5992256bccfe9732d9ecf83f` after the [executor regression qualification](https://github.com/mcpdev80/baseharbor/actions/runs/46382657070). [PR #1915](https://github.com/mcpdev80/baseharbor/pull/1915) merged as `6f1fa7c89cf179aad2a1e6173ee268130669cd34` after [focused CI qualification](https://github.com/mcpdev80/baseharbor/actions/runs/46416613010). The earlier candidate, review and follow-up history remains available in the [prior published card](https://github.com/mcpdev80/baseharbor-plan/blob/4ca85a96e89d26cccfea0b1e0604f8f7d72cd674/tasks/t-20261129-trusted-plan-additive-coverage.md).
