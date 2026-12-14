---
id: t-20261116-r28-bug-compose-service-ids
card_number: 0428-288
card_short_title: Preserve Compose service IDs
type: bug
areas: [wizard]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "docker compose config --services yields vectordb, but baha app init persisted vector-db in workload.components and Runtime API…"
kanban_title: 0428-288 · Preserve Compose service IDs
priority: high
depends_on: [t-20261125-0428-284-1812-postretry-gate-failure]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1870", "mcpdev80/baseharbor#1833", "mcpdev80/baseharbor#1965", "mcpdev80/baseharbor#1966"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
merge_heads: ["mcpdev80/baseharbor#1870@40cc04e548bafb4f40cc7338e4a9da60a5fe7365", "mcpdev80/baseharbor#1833@12c3531c90d88b7e5f19d023d00f851885517386", "mcpdev80/baseharbor#1965@113becd4b22de52756235a7505c686e865448650", "mcpdev80/baseharbor#1966@61e2af48f95e6c08c8fb269525c720a6362059d8"]
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/47627612498", "https://github.com/mcpdev80/baseharbor/pull/1963", "https://github.com/mcpdev80/baseharbor/actions/runs/47536306316", "https://github.com/mcpdev80/baseharbor/actions/runs/47537924541", "https://github.com/mcpdev80/baseharbor/actions/runs/47799823762", "https://github.com/mcpdev80/baseharbor/actions/runs/47799715357", "https://github.com/mcpdev80/baseharbor/actions/runs/47799432005"]
---

- [x] t-20261116-r28-bug-compose-service-ids · Preserve Compose service IDs #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/wizard #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1870](https://github.com/mcpdev80/baseharbor/pull/1870), [baseharbor#1833](https://github.com/mcpdev80/baseharbor/pull/1833), [baseharbor#1965](https://github.com/mcpdev80/baseharbor/pull/1965), [baseharbor#1966](https://github.com/mcpdev80/baseharbor/pull/1966)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/47627612498), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1963), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47536306316), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/47537924541), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47799823762), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47799715357), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47799432005)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-0428-284-1812-postretry-gate-failure](t-20261125-0428-284-1812-postretry-gate-failure.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1870](https://github.com/mcpdev80/baseharbor/pull/1870), [baseharbor#1833](https://github.com/mcpdev80/baseharbor/pull/1833), [baseharbor#1965](https://github.com/mcpdev80/baseharbor/pull/1965), [baseharbor#1966](https://github.com/mcpdev80/baseharbor/pull/1966)  
**Source:** 
<!-- /generated:links -->

## Goal

`docker compose config --services` yields `vector_db`, but `baha app init` persisted `vector-db` in `workload.components` and Runtime API consumers. Preflight then fails `workload service "vector-db" is not present in the application Compose file`.

## Reproduction (2026-11-16 J-Commerce live test)

Use J-Commerce docker-compose.yaml including `vector_db`, and run `baha app init`, followed by `baha app apply`. Inspect `baseharbor.yaml` components and runtime permission service names.

## Acceptance

- Use literal Compose service identifiers at all runtime lookup and manifest references, separating presentation/logical IDs from Compose keys. Positive tests for underscores, dashes and mixed service graphs; no silent unsafe aliasing.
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

## Handoff

- QUALIFIED (owner 2026-11-26): exact head a7b0a480 base f7540e59, hosted run 45513816046 TERMINAL SUCCESS (35/35 jobs terminal, 0 fail), mergeable/clean; old 45510613765 superseded-void. Independent review dispatched (Lane); merge on APPROVE.


- BASE REFRESH 2026-11-26: run 45510613765 terminal green AT b9d312b but base 9d7e229 behind develop f7540e591 -> not merge-ready; Lane re-dispatched for merge-develop + requal (two IDs on new exact head).


- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.
- DECISION: YES — PR #1833 may add exactly the three source-classification rows under `scripts/pr-gate-coverage.json` `components`, using only the existing row keys `{id, path, surfaces}`. This is an existing-mechanism data correction: the component array begins at `scripts/pr-gate-coverage.json:138`, source paths resolve through component surfaces in `scripts/validate-pr-gate-coverage.py:21-55`, and the validator checks component `id`/`path`/`surfaces` at `scripts/validate-pr-gate-coverage.py:145-170`. The three rows may classify only `internal/application/manifest_validation.go`, `internal/application/workload.go`, and `internal/application/workload_test.go` to the existing `source.gate.atomic.{docker,podman}.data.capabilities` surfaces. No scripts code, gate-behavior, or `.github` change is authorized by this decision. Expires when PR #1833 is merged or closed; it grants no reusable authorization.

## Historical W15 qualification requirement

Before 0428-288 can qualify, hop PR #1833 onto current develop and obtain two distinct fresh `pull_request` runs on that exact same head, both attempt 1. Run 45513816046 is attempt 2 and is void as pair evidence. The sequencing dependency now points to successor card 0428-284 / PR #1856 rather than closed #1842.
status_note: "#1870 MERGED into develop dff8c9e3 (Lane REVIEW+MERGE ACCEPT 7204947747, witness 7204956795). #1833 consumer: runtime_specific rows now on develop; runtime execution qualification still owed (fresh consumer exact-head CI dispatch when a seat frees)"

## Current qualification handoff — 2026-12-04

The 0428-284 prerequisite is accepted. Product PR [#1833](https://github.com/mcpdev80/baseharbor/pull/1833) merged to Develop at `ea5218d72e263f21e79853b679af50074dab8c25` from `12c3531c90d88b7e5f19d023d00f851885517386`. Catalog follow-up [#1870](https://github.com/mcpdev80/baseharbor/pull/1870) merged to Develop at `dff8c9e3cbc64d97125a3748666fee4d137de34d` from `40cc04e548bafb4f40cc7338e4a9da60a5fe7365`. Review the integrated product and the exact native coverage against the requirements above before accepting this card. Preserve the earlier W15 attempt-1 evidence requirement; run 45513816046 was attempt 2 and remains invalid for that pair.

## Review evidence — 2026-12-07

The W15 qualification pair consists of pull-request runs 47536306316 and 47537924541, each successful on attempt 1 at the same #1963 qualification head `57f0f3f0265549620f84cfe669ddec274be0215f`, with executed Docker and rootless Podman native checks. PR #1963 is retained as a qualification evidence link; it is not an authorized product merge. The separate vector_db journey in #1965 was independently reviewed at head `113becd4b22de52756235a7505c686e865448650`, after its required PR checks and actual Docker/Podman Compose tests passed. Podman attempt 1 failed a separate application-readiness assertion; attempt 2 passed, and the initial failure is retained in the linked run. The readiness discrepancy is not claimed to be fixed.

## Verified merge and runtime evidence — 2026-12-14

- The red-first regression `TestSelectWorkloadServicesMatchesUnderscoreComposeKeysToHyphenComponents` reproduced the missing `vector-db` Compose service on the parent of the product merge, `6d237ccdf3a5db19c5814ad5b76d01be6c38c35c`. On Core develop `438dabc9233cb88d73e9439318853203aa6ea173` the same test and four focused assertions for mixed graphs, generated override keys, missing services, and ambiguous aliases passed. The product fix, catalog, journey regression, and fixture follow-up are all ancestors of that develop commit. [Product merge](https://github.com/mcpdev80/baseharbor/commit/ea5218d72e263f21e79853b679af50074dab8c25)
- On exact #1965 head `113becd4b22de52756235a7505c686e865448650`, the PR’s required checks passed. The existing Compose isolation push route also passed `TestRepositoryComposeWorkloadOnlyLifecycleInCI` on Docker and rootless Podman. Both logs confirm execution of the test that initializes, applies, probes and destroys the `vector_db` fixture. The Podman result is attempt 2 for the journey run. The attempt-1 W15 pair on #1963 remains documented separately above. [Required checks](https://github.com/mcpdev80/baseharbor/actions/runs/47799823762) · [Docker execution](https://github.com/mcpdev80/baseharbor/actions/runs/47799715357/job/146571488643) · [Podman execution](https://github.com/mcpdev80/baseharbor/actions/runs/47799715357/job/146571418428)
- [#1965](https://github.com/mcpdev80/baseharbor/pull/1965) merged to develop as `fa5f729651bedb291333312a92c46ded94e36a0f`. [#1963](https://github.com/mcpdev80/baseharbor/pull/1963) remains linked in the evidence field for its historical qualification runs.
