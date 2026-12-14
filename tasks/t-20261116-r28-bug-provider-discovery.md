---
id: t-20261116-r28-bug-provider-discovery
card_number: "0428-289"
card_short_title: "Detect mixed Compose providers"
type: bug
areas: [wizard]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "J-Commerce has productdb (MongoDB), vectordb (pgvector Postgres), floci (local S3-compatible emulator); Wizard proposed six…"
kanban_title: 0428-289 · Detect mixed Compose providers
priority: high
depends_on: [t-20261214-native-minima-candidate-replay]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1880]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46011641329", "https://github.com/mcpdev80/baseharbor/commit/357443fc5247e55429b0573f63aa488b64aafbe0", "https://github.com/mcpdev80/baseharbor/blob/357443fc5247e55429b0573f63aa488b64aafbe0/.github/workflows/ci.yml#L798-L830", "https://github.com/mcpdev80/baseharbor/blob/357443fc5247e55429b0573f63aa488b64aafbe0/scripts/pr-gate-coverage.json", "https://github.com/mcpdev80/baseharbor/pull/1880", "https://github.com/mcpdev80/baseharbor/commit/e2d6abec6ee343a7acb40c553b129eba4c58620b", "https://github.com/mcpdev80/baseharbor/actions/runs/47264268349", "https://github.com/mcpdev80/baseharbor/actions/runs/47603703347", "https://github.com/mcpdev80/baseharbor/actions/runs/48432471381", "https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151660306761", "https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151647947518", "https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151648046171", "https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697884297"]
merge_heads: ["mcpdev80/baseharbor#1880@b33ad31a404c4d8f36fc977481e98204f03ac11e"]
---

- [x] t-20261116-r28-bug-provider-discovery · Detect mixed Compose providers #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/wizard #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1880](https://github.com/mcpdev80/baseharbor/pull/1880)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46011641329), [proof 2](https://github.com/mcpdev80/baseharbor/commit/357443fc5247e55429b0573f63aa488b64aafbe0), [proof 3](https://github.com/mcpdev80/baseharbor/blob/357443fc5247e55429b0573f63aa488b64aafbe0/.github/workflows/ci.yml#L798-L830), [proof 4](https://github.com/mcpdev80/baseharbor/blob/357443fc5247e55429b0573f63aa488b64aafbe0/scripts/pr-gate-coverage.json), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1880), [proof 6](https://github.com/mcpdev80/baseharbor/commit/e2d6abec6ee343a7acb40c553b129eba4c58620b), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47603703347), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/48432471381), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151660306761), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151647947518), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151648046171), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697884297)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261214-native-minima-candidate-replay](t-20261214-native-minima-candidate-replay.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1880](https://github.com/mcpdev80/baseharbor/pull/1880)  
**Source:** 
<!-- /generated:links -->

## Goal

J-Commerce has `product_db` (MongoDB), `vector_db` (pgvector Postgres), `floci` (local S3-compatible emulator); Wizard proposed six Postgres logical instances including `identity-db-scraper` but omitted `vector_db`, MongoDB and S3. Capture evidence vs optional capability detection; don't blindly assume each emulator can be replaced.

## Reproduction (2026-11-16 J-Commerce live test)

Run `baha app init` in original J-Commerce repository and compare Compose images and application environment (`MONGO_HOST=product_db`, `PG_URL=...vector_db`, `AWS_ENDPOINT=http://floci:4566`) against the discovered provider inventory.

## Acceptance

- Correctly distinguish SQL Postgres/pgvector from MongoDB, scrutinize scraper-like services, and identify verifiable S3 use without implying `floci` equivalence. Preserve valid app binding names and offer explicit user choice where confidence is insufficient; regression fixtures.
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

## Scope

- Owned files or areas: `internal/repositoryinspect/capability_detection_runtime.go`, `internal/repositoryinspect/compose_analysis.go`, `internal/repositoryinspect/compose_detection.go`, `internal/repositoryinspect/w399_provider_discovery_repro_test.go`.
- In scope: continue product and deterministic regression work in the existing PR #1880 candidate; finish the documented red-first and provider-detection acceptance evidence on the exact candidate head. Inspect its current hosted `PR · Trusted Plan` failure and verify the existing test selection.
- Out of scope: `.github/**`, consent/auth/authorization changes, unrelated provider or wizard refactors, and bypassing Trusted Plan or required CI. Historical reservation: 0428-351 owned the shared coverage catalog while its correction was active; that caveat ended when #1901 was accepted and integrated as `e2d6abec6ee343a7acb40c553b129eba4c58620b` (run 47264268349). Do not treat that completed reservation as the current blocker. Any exact gate-map delta still needed belongs only in this existing PR after checking current ownership and selection requirements; preserve any existing candidate delta.

## Dependencies and file ownership

- PR #1880 is the existing candidate; there is no product-code dependency. Historical: 0428-351 temporarily owned the shared gate-map file; #1901 is now accepted and integrated, so that reservation is released. The [December 5 disposition](https://github.com/mcpdev80/baseharbor-plan/commit/c3ca7d0) removed the administrative Owner hold. Continue the existing PR within its recorded scope. A conflict-free update to current Develop and exact Trusted Plan and test-selection evidence are still required for qualification.
- Coordinate any discovered shared CLI, wizard, lifecycle or provider-file overlap before touching files outside the exact owned list above.

## Handoff

[BaseHarbor #1880](https://github.com/mcpdev80/baseharbor/pull/1880) merged into Develop as [`13ca2400227d3b686c0bb84951750b7c10f1658e`](https://github.com/mcpdev80/baseharbor/commit/13ca2400227d3b686c0bb84951750b7c10f1658e). The merged tree matches the tested integration `983dad9751ce1d80dda5cfe882c6808cfef78e46` for head `b33ad31a404c4d8f36fc977481e98204f03ac11e`. [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151660306761), the [repository inspection suite](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151647947518), [native Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151648046171), and the [selected Docker runtime](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151648949008) all passed on that integration.

The [Develop Podman workflow](https://github.com/mcpdev80/baseharbor/actions/runs/49291724578) selected no runtime jobs for this merge. A later integration in [BaseHarbor #1999](https://github.com/mcpdev80/baseharbor/pull/1999) descended from the #1880 merge and carried the same eight changed product and Go test files. On integration [`f62f77f8db3d788860049f627352c99d38c1bed3`](https://github.com/mcpdev80/baseharbor/commit/f62f77f8db3d788860049f627352c99d38c1bed3), the [native rootless Podman data-capabilities job](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151697884297) passed `TestApplicationCapabilityLifecycleExistingCore`, `TestApplicationCapabilityLifecycleFootprintShowDigestConsent`, and `TestDestroyRealRecoveryVolumes`. The [selected Atomic Podman lifecycle job](https://github.com/mcpdev80/baseharbor/actions/runs/49302316512/job/151699041000) also passed on that integration.

A focused local run on `f62f77f8db3d788860049f627352c99d38c1bed3` passed `TestComposeDetectionDistinguishesMixedJCommerceProviders`, `TestComposeDetectionSeparatesMongoProvidersFromScrapers`, `TestNormalizeComposeSourceKeepsMixedProvidersAndConsumers`, `TestComposeDetectionKeepsScraperContradictionAmbiguous`, `TestGuidedWorkloadSelectionKeepsMixedProviderConsumers`, and `TestDetectAppProjectFiltersAmbiguousFromWorkload`. These tests check Compose classification and guided selection. The hosted jobs provide representative lifecycle coverage, while the mixed-provider fixture exercises discovery without deploying its MongoDB or S3-compatible services. Rootless Podman execution on the frozen promotion candidate remains part of release qualification.

## Acceptance evidence

`TestComposeDetectionDistinguishesMixedJCommerceProviders` failed on the Develop base `1491aabd45c4336e396576c2109c78074858ef3c` because the pgvector service was absent from the SQL suggestions. It passed on the accepted descendant with the pgvector, MongoDB and S3-compatible services classified separately and both scrapers kept as workloads. The [repository inspection job](https://github.com/mcpdev80/baseharbor/actions/runs/49288031595/job/151647947518) ran the uncached package suite on the #1880 integration. The previous green-test gap was the missing mixed-provider fixture.

The paired native evidence uses the same three lifecycle cases. Docker executed them on the tested #1880 integration. Rootless Podman executed them on the verified #1999 descendant with identical discovery and guided-selection product and test files. This satisfies the card's integration evidence. The promotion candidate retains its existing release qualification requirements.

## Earlier investigation

As of 2026-12-10, work continues on the existing [PR #1880](https://github.com/mcpdev80/baseharbor/pull/1880), at head `c9f611c9d87f6605fb9654bf656f64a491af2e17`. Its exact-head [CI run 48432471381](https://github.com/mcpdev80/baseharbor/actions/runs/48432471381) completed successfully, including `PR Selected Checks`. Fachliche review disposition is **REVISE**, so follow-up remains on this same PR. No acceptance or integration is recorded. Original source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.

2026-12-02 PO disposition from Coordinator 2854/2859/2860: Lane is END_DONE and released; product/test files are persisted. At that snapshot the card awaited an Owner-controlled MIGRATION_CONTROLLER correction and 0428-351 catalog release. The lane-created tmp-cov-fix branch is not an Owner-authored correction; preserve it but do not merge/integrate it. The controller-pin finding is superseded by the current-base ancestry/selector evidence below; the 0428-351 release is recorded below as completed.

## Trusted Plan evidence — 2026-12-04

0428-351 is accepted and #1901 is integrated as `e2d6abec6ee343a7acb40c553b129eba4c58620b` after successful run [47264268349](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349). In the local replay on Core Develop `357443fc5247e55429b0573f63aa488b64aafbe0`, pinned controller `85965486154284d4ae7974573f504002335d4523` was an ancestor of the effective base. The existing workflow selected the effective base controller. The catalog on that base covers four other repositoryinspect paths. The trusted planner left `capability_detection_runtime.go`, `compose_analysis.go`, `compose_detection.go`, and `w399_provider_discovery_repro_test.go` unresolved. The existing candidate rows select Atomic Docker and Podman data-capabilities and lack the bindings for both intended Native gates. The reviewed four-file product candidate has a conflict-free local projection; the public PR still needs a normal update and a resolved tested integration tree. The original Hosted and red-first evidence requirements still apply.
