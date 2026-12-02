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
kanban_status: blocked
kanban_lane: blocked
kanban_summary: "J-Commerce has productdb (MongoDB), vectordb (pgvector Postgres), floci (local S3-compatible emulator); Wizard proposed six…"
kanban_title: 0428-289 · Detect mixed Compose providers
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1880]
sources: []
blocker: "PR #1880 remains OPEN at 8c7f54b679bc75a258040b5d38c6e84533add7f2 and is BEHIND. Required PR Selected Checks failed in run 46011641329 because the CI migration controller is pinned to 85965486154284d4ae7974573f504002335d4523, whose pr-gate-coverage.json lacks the repositoryinspect mapping; the workflow selects tests from this pinned content, not the candidate catalog. The exact catalog write set is also reserved by 0428-351. Trigger: Owner fixes the controller pin/selection on develop and 0428-351 releases the shared catalog; then resume same PR with normal develop merge and exact-head Hosted qualification. The tmp-cov-fix branch b280787c is one commit ahead but 616 behind develop and modifies only the shared catalog; do not merge it."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46011641329"]
---

- [ ] t-20261116-r28-bug-provider-discovery · Detect mixed Compose providers #task #release/v0-4-28 #status/blocked #view/blocked #area/wizard #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1880](https://github.com/mcpdev80/baseharbor/pull/1880)  
    **Blocker:** PR \#1880 remains OPEN at 8c7f54b679bc75a258040b5d38c6e84533add7f2 and is BEHIND. Required PR Selected Checks failed in run 46011641329 because the CI migration controller is pinned to 85965486154284d4ae7974573f504002335d4523, whose pr-gate…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46011641329)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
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
- Out of scope: `scripts/pr-gate-coverage.json` while 0428-351 owns that shared file, `.github/**`, consent/auth/authorization changes, unrelated provider or wizard refactors, and bypassing Trusted Plan or required CI. Record any exact gate-map delta for integration into the existing PR #1880 after 0428-351 releases the file; if a workflow-owned change is required, report its exact delta without editing it. Continue only the four product/test paths listed above; preserve any existing candidate delta in the shared file without editing it.

## Dependencies and file ownership

- PR #1880 is the existing candidate; there is no product-code dependency. 0428-351 exclusively owns the shared gate-map file during its active correction; the required mapping contribution is integrated into this same PR after that file is released. Live claim/session reconciliation found no active owner for the stale w399 claim; the current live owner is w605.
- Coordinate any discovered shared CLI, wizard, lifecycle or provider-file overlap before touching files outside the exact owned list above.

## Handoff

- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.

2026-12-02 PO disposition from Flash 2854/2859/2860: w605 is END_DONE and released; product/test files are persisted. Root cause is the Owner-controlled MIGRATION_CONTROLLER pin, not a missing product test. The lane-created tmp-cov-fix branch is not an Owner-authored correction; preserve it but do not merge/integrate it. PR #1880 awaits the Owner controller fix and 0428-351 catalog release.
