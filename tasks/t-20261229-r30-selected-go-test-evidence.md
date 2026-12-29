---
id: t-20261229-r30-selected-go-test-evidence
card_number: "0430-028"
card_short_title: "Selected Go test evidence"
type: bug
areas: [testing]
release: v0.4.30
version: ""
parent: core-888
owner: "mcpdev80"
kanban_status: closed
kanban_lane: closed
kanban_title: "0430-028 · Selected Go test evidence"
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2299"]
sources: []
blocker: ""
wait_reason: ""
resolution: "accepted"
merge_heads: ["mcpdev80/baseharbor#2299@0349c32ae04885f779659a301667765b1f44a0ba"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/52476059802/job/162340377924", "https://github.com/mcpdev80/baseharbor/commit/48d690e2721237ec3e39a6bef3e425d50bb51380", "https://github.com/mcpdev80/baseharbor/pull/2299", "https://github.com/mcpdev80/baseharbor/pull/2285", "https://github.com/mcpdev80/baseharbor/actions/runs/52447202067/job/162244364471"]
---

- [x] t-20261229-r30-selected-go-test-evidence · Selected Go test evidence #task #release/v0-4-30 #status/closed #view/closed #board/planned #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** high  
    **PR:** [baseharbor#2299](https://github.com/mcpdev80/baseharbor/pull/2299)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/52476059802/job/162340377924), [proof 2](https://github.com/mcpdev80/baseharbor/commit/48d690e2721237ec3e39a6bef3e425d50bb51380), [proof 3](https://github.com/mcpdev80/baseharbor/pull/2299), [proof 4](https://github.com/mcpdev80/baseharbor/pull/2285), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/52447202067/job/162244364471)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.30](../releases/v0.4.30.md)  
**Parent:** [core-888](../epics/core-888-development-and-ci.md)  
**Depends on:** none  
**Required by:** [t-20261017-release-0-4-30-prepare](t-20261017-release-0-4-30-prepare.md)  
**Owner:** mcpdev80  
**Priority:** high  
**PRs:** [baseharbor#2299](https://github.com/mcpdev80/baseharbor/pull/2299)  
**Source:** 
<!-- /generated:links -->

## Goal

Make actual individual test execution from the existing selected non-CLI Go package runners independently verifiable. This is a general CI evidence defect, not a Gateway or Loki product fix, gate-policy exception, or second product PR. Existing 0430-018 reviewer required 24 individually named executions; exact head a37a576c63f9c3463fdcf3c186c3b29a218f8a10 and protected base 163130f1a5af07c1c37dd7a109957e58024bd2e3 had only aggregate package output in the affected Go job. The same issue exists on the all/non-CLI packages paths. The Owner authorized a reusable correction to normal CI reliability.

## Scope

- Exact four write paths: scripts/pr-go-unit-shard.py, scripts/pr-unit-database.sh, scripts/test_pr_go_unit_shard.py, scripts/test_pr_unit_database_route.py. Extend the existing Go test runner, not a new workflow/runner/job/matrix. Retain the original selected package args, count, parallelism and one actual invocation for affected/changed-paths/all and non-CLI packages, preserving the existing CLI shards and mandatory owner checks exactly. No changed selector, gate routing, release policy, metadata authority, runtime/test fixture, product code or existing product PR changes.
- Emit bounded package-qualified top-level Go JSON lifecycle evidence (run/pass/skip/fail and package outcome) from the actual same invocation. Emit an explicit complete/incomplete ledger boundary and true Go exit status. Missing, duplicate, malformed, contradictory or truncated lifecycle evidence is not complete; a skipped, absent or failed named test never qualifies as passed. Retain original Go exit/failure and cleanup behavior, not a new test selection or gate. Only fixed diagnostic classes and validated identity fields may be logged; never raw test output, credentials, data-dependent subtest names or arbitrary compiler payloads.
- Existing one-card/one-PR normal protected CI and independent exact review; no bypass, rerun storm, or product acceptance inferred from test logger success. 0430-018 may independently use an ordinary same-PR exact named-test route if eligible; do not make its acceptance depend on a new CI job or require unnecessary old product reruns. 0430-016 still requires its original exact real Docker/Podman continuity evidence.

## Acceptance and required checks

- Focused existing Go shard and selected database-route suites demonstrate unchanged original package selection/invocation count, flags/parallelism, unchanged canonical CLI/owner routing and Go return code; package-qualified distinct same-name tests, run/pass/skip/fail, no-tests package, missing/duplicate/out-of-order/malformed/overflow, fixed sanitized diagnostics, nonzero/signal semantics. No raw payload or token reaches evidence output. Real isolated Go-toolchain synthetic pass/skip/failure exercise proves emitted evidence and exit status; not a product runtime test.
- Current canonical planner/CI executor/validator regressions and ordinary exact source PR protected CI green, independent review and normal merge. Existing required checks, selection, runtime gates, review acceptance and actual named test requirements remain unchanged. No approval from this log alone.

## Evidence and dependencies

- Actual PR #2285 affected Go job 162244364471 in run 52447202067: existing quiet package command at protected base and candidate identically emits aggregate internal/devgateway success rather than the required 21 gateway, one retirement and two writer-release test IDs. Existing CLI shard already has individual token-free evidence. General correction contributes independently to release Prepare; 0430-018 and 0430-016 keep their original acceptance/PRs. The card does not qualify product runtime, release or a merge of either original PR.


### Accepted 2026-12-29

- Independent exact technical review approved PR #2299 head 0349c32ae04885f779659a301667765b1f44a0ba on protected develop 163130f1a5af07c1c37dd7a109957e58024bd2e3. Existing package selection, matrix, CLI shards, owner checks and Go return semantics unchanged. Independent 348 focused/planner tests passed; actual isolated Go 1.27.5 exercised package-qualified same-name RUN/PASS/SKIP/no-tests and FAIL with respective rc0/rc1, no raw test payload; forged stderr and contradictory build-fail/PASS regressions passed. Local immutable integration replay resolved ordinary public-contracts plus existing validation gates (no fallback); this is not runtime qualification.
- Hosted [CI run 52476059802](https://github.com/mcpdev80/baseharbor/actions/runs/52476059802) completed successfully, including exact [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/52476059802/job/162340377924), required app 15368 and strict current branch rule. Actual [Focused Python](https://github.com/mcpdev80/baseharbor/actions/runs/52476059802/job/162339129172) executed 16 and 11 tests, both OK; actual existing CI executor, planner, receipt-execution, trusted/native plan and public contracts jobs passed. No required check skipped.
- Owner-authorized ordinary exact-head protected merge completed 2026-12-29 08:02:14 UTC; canonical develop 48d690e2721237ec3e39a6bef3e425d50bb51380, exact reviewed parent and unchanged tree verified. No admin bypass, force push, extra CI job or product PR change. This accepts the CI evidence correction only. Existing 0430-018/016 original product acceptance and release readiness remain independently mandatory.
