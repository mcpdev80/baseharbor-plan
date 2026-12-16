---
id: t-20261216-hotfix-ci-integration-efficiency
card_number: ""
card_short_title: "Hotfix CI efficiency"
type: maintenance
areas: [ci]
release: v0.4.28.1
version: ""
parent: v0.4.28.1
owner: mcpdev80
kanban_status: closed
kanban_lane: closed
kanban_summary: "Reduce avoidable hosted CI executions and serial merge refreshes during the current v0.4.28.1 hotfix, not in v0.4.29. Keep…"
kanban_title: "CI: stop redundant hotfix validation and qualify exact integration candidates"
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#2101", "mcpdev80/baseharbor#2102", "mcpdev80/baseharbor#2103", "mcpdev80/baseharbor#2104", "mcpdev80/baseharbor#2105", "mcpdev80/baseharbor#2106", "mcpdev80/baseharbor#2159", "mcpdev80/baseharbor#2158", "mcpdev80/baseharbor-demo#216"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/49700813159", "https://github.com/mcpdev80/baseharbor/commit/38a75d15b47d49dcc171c4ab930673a394d898a9", "https://github.com/mcpdev80/baseharbor/actions/runs/49844319338", "https://github.com/mcpdev80/baseharbor/actions/runs/49844283158", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49844288155"]
early: true
---

- [x] t-20261216-hotfix-ci-integration-efficiency · CI: stop redundant hotfix validation and qualify exact integration candidates #task #release/v0-4-28-1 #status/closed #view/closed #board/planned #area/ci #kind/maintenance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** critical  
    **PR:** [baseharbor#2101](https://github.com/mcpdev80/baseharbor/pull/2101), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102), [baseharbor#2103](https://github.com/mcpdev80/baseharbor/pull/2103), [baseharbor#2104](https://github.com/mcpdev80/baseharbor/pull/2104), [baseharbor#2105](https://github.com/mcpdev80/baseharbor/pull/2105), [baseharbor#2106](https://github.com/mcpdev80/baseharbor/pull/2106), [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158), [baseharbor-demo#216](https://github.com/mcpdev80/baseharbor-demo/pull/216)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159), [proof 2](https://github.com/mcpdev80/baseharbor/commit/38a75d15b47d49dcc171c4ab930673a394d898a9), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49844319338), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49844283158), [proof 5](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49844288155)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md)  
**Depends on:** none  
**Owner:** mcpdev80  
**Priority:** critical  
**PRs:** [baseharbor#2101](https://github.com/mcpdev80/baseharbor/pull/2101), [baseharbor#2102](https://github.com/mcpdev80/baseharbor/pull/2102), [baseharbor#2103](https://github.com/mcpdev80/baseharbor/pull/2103), [baseharbor#2104](https://github.com/mcpdev80/baseharbor/pull/2104), [baseharbor#2105](https://github.com/mcpdev80/baseharbor/pull/2105), [baseharbor#2106](https://github.com/mcpdev80/baseharbor/pull/2106), [baseharbor#2159](https://github.com/mcpdev80/baseharbor/pull/2159), [baseharbor#2158](https://github.com/mcpdev80/baseharbor/pull/2158), [baseharbor-demo#216](https://github.com/mcpdev80/baseharbor-demo/pull/216)  
**Source:** 
<!-- /generated:links -->

## Goal

Reduce avoidable hosted CI executions and serial merge refreshes during the current v0.4.28.1 hotfix, not in v0.4.29. Keep independent product regressions and exact integrated-source qualification mandatory; eliminate duplicated execution, not coverage.

## Observed baseline and boundaries

- On 2026-12-16, 14 open PRs target the hotfix line and three target develop. Both lines require strict up-to-date `PR Selected Checks` ([release ruleset](https://github.com/mcpdev80/baseharbor/rules/28350695), [develop ruleset](https://github.com/mcpdev80/baseharbor/rules/25223521)); every target advance can invalidate a previously green candidate. Do not refresh all remaining PRs on every merge.
- The existing [incremental controller](https://github.com/mcpdev80/baseharbor/blob/release/v0.4.28.1/scripts/pr-incremental-reuse.py) only trusts authenticated same-PR results, and falls back conservatively for changed integration inputs. Native and atomic Demo lanes must not be assumed equivalent simply because their labels overlap.
- [#2092](https://github.com/mcpdev80/baseharbor/pull/2092), [#2096](https://github.com/mcpdev80/baseharbor/pull/2096), [#2101](https://github.com/mcpdev80/baseharbor/pull/2101) demonstrate the exact-source binding churn; #2101 also repairs the trusted planner's missing resolver. Coordinate with the current hotfix implementation; do not duplicate or supersede #2093/#2101 blindly.
- Follow-up to historical [Go shard reuse](t-20261109-r27-ci-go-shard-reuse.md), not a duplicate implementation of that accepted scope. The current issue is actual refresh and integration cost across this patch line.

## Scope and execution order

- Immediately reconcile existing PR heads, trusted CI prerequisite PRs and active runs. Stop launching avoidably obsolete checks; retain valid green evidence. Merge actual CI prerequisites first, update only the candidate selected for integration, never all remaining PRs.
- Inspect `.github/workflows/ci.yml`, `scripts/pr-incremental-reuse.py`, `scripts/pr-gate-plan.py`, `scripts/pr-native-gate-plan.py`, `scripts/pr-unit-database.sh`, existing runtime workflow and gate catalog. Use the existing workflow and one CI authority; no replacement framework.
- Make the smallest tested change that removes demonstrated duplicate executions or repeated exact-source helper PRs. Prefer trusted, stable scoped mappings with conservative check requirements over new per-head source exceptions. An unrecognized input must still block or execute the necessary checks; no automatic blanket matrix.
- Treat ordinary PR checks as focused package/build/contract regressions; retain native gates that uniquely prove the changed risk. Consolidate demonstrably equivalent work only with exact coverage and fixture parity. Cross-repository and expensive shared journeys belong in the existing exact integrated/release candidate lane when policy permits; do not mark a native acceptance invariant passed by a unit test.
- For a batch of compatible fixes, evaluate an exact shared integration candidate and its union of required checks, using existing workflows. Preserve individual card/PR traceability and verify each fix's regression; if strict protection or policy cannot admit a shared candidate without a bypass, use ordered individual merges with incremental reuse instead. Do not open a speculative batch PR that just adds another expensive CI matrix.
- Preserve strict required status checks on the live hotfix until an equally strong, tested exact-candidate mechanism exists. No disabling required checks, no synthetic green, no skipped-as-pass, no direct push/force push to protected branches, no relaxed main/release publication policy, no changes to unrelated develop work. No release/tag authorization.

## Acceptance

- Record baseline and after-change executed job counts and wall-clock evidence from real hotfix PR runs; distinguish skipped, reused with authenticated proof, and executed jobs. Explain why any remaining expensive native gate is required.
- A clean target refresh on a disjoint change reuses only applicable unchanged successful inputs; an overlapping source, changed fixture/toolchain/Demo/controller, missing/expired/cancelled/failed prior proof, or unknown impact invalidates reuse. Exact final integration candidate must be verified before merge.
- Show a representative HF-04/HF-12-style edit can select the appropriate current trusted checks without an additional per-edit source-binding helper PR if safe, and an unrelated change does not add a heavyweight gate. Preserve every applicable original native Docker and rootless Podman obligation and the required selected-check aggregate.
- Demonstrate a compatible multi-fix integration candidate has all required regressions and an explicit union of checks; conflicting or changed candidates cannot inherit evidence. Report whether batching is supported by current rules, and use the safe ordered fallback if not.
- All existing hotfix regression cards remain individually accountable; release qualification remains a separate mandatory exact-source stage. No claim of completed acceptance from a plan change.

## Required checks

- **Test binding:** new/changed existing CI planner check/catalog; route through the existing `pr-planner-tests` / focused CI-policy lane. Update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR when required by the changed validation files/catalog; no separate helper PR.
- Run the existing `scripts/test_pr_incremental_reuse.py`, `scripts/test_pr_gate_plan.py`, `scripts/test_pr_gate_coverage.py`, `scripts/test_pr_ci_fallback.py` and appropriate native planner/CI policy regressions. Add exact named positive/negative cases in the owning existing suites for any changed behavior, and ensure the hosted workflow actually executes them.
- Verify affected and unrelated path selection, branch/head/integration identity, same-PR evidence authentication, trusted mapping, merge refresh and protected-branch behavior. Record exact candidate SHA → test → check/gate → trigger → actual run/outcome. Missing, skipped or failing required checks block acceptance.

## Public status history and evidence

- 2026-12-16: Owner requested immediate hotfix scheduling to reduce redundant CI; current live rules and open PRs reviewed. No CI scope has yet been removed or accepted.

- 2026-12-16: Implementation begun in existing CI prerequisite [#2101](https://github.com/mcpdev80/baseharbor/pull/2101); coalesced with its necessary target refresh instead of opening a second product PR. Candidate c597d225fea552f9af9ac93623e655507d04c7ed extends exact refresh reuse to individually successful, unique checks from a completed partially failing run; cancelled/unknown runs, failed/duplicate jobs, overlapping input changes and whole-shard aggregate requirements remain fail closed. Local focused suite: 27 tests passed. Hosted selected checks pending. Wider duplicate-gate and stable mapping audit remains open.

- 2026-12-16: [Incremental reuse and trusted resolver](https://github.com/mcpdev80/baseharbor/pull/2101) and [documentation routing](https://github.com/mcpdev80/baseharbor/pull/2103) merged. [#2102](https://github.com/mcpdev80/baseharbor/pull/2102) covered all 30 distinct successful checks from the three original PRs, with all three focused regression ledgers and five required native and atomic runtime jobs green. The [exact shared integration](https://github.com/mcpdev80/baseharbor/actions/runs/49700813159) executed 30 successful jobs in 22m 41s, with 22 skipped and zero reused. The three original successful runs executed 26, 24 and 22 jobs in 34m 52s, 42m 46s and 38m 33s respectively. These are elapsed times for separate runs and a shared run, with runner variance and possible overlap between the three originals. The [merge witness](https://github.com/mcpdev80/baseharbor/commit/38a75d15b47d49dcc171c4ab930673a394d898a9) preserves all three original PR heads and the tested tree.
- The scoped follow-up audit retains both Core native data-capabilities and Demo atomic data-capabilities. The native lane tests registry authority, digest-bound consent, capability retention and owned/foreign recovery volumes. The Demo lane drives stock application-facing HTTPS SQL, cache, S3, secret and mTLS broker operations. Native onboarding and guided aliases execute the same Go tests and proof verifier within one runtime. Native data-capabilities and Core-less lifecycle overlap on the same two existing-Core capability and consent fixtures. In the pilot those two fixtures together took 634.62s on Docker and 640.74s on Podman. Check other potentially equivalent executions for identical inputs and required gate proof before consolidation.
- Keep this card active while the hotfix replaces unnecessary commit-specific bindings with trusted source scopes and verifies measured savings. The separate [mixed operator-auth coverage defect](t-20261216-hotfix-ci-operatorauth-mixed-runtime-coverage.md) must be corrected before combining the affected identity fixes.

- 2026-12-16: [Core #2104](https://github.com/mcpdev80/baseharbor/pull/2104) passed 18 executed checks in 20m 27s with 23 skipped on the exact CI-policy candidate. Its native Docker and Podman data checks and both atomic Demo data checks passed. This run measures the policy change on its own affected scope. The three-product pilot above is the comparable shared-versus-original baseline. [Protected run](https://github.com/mcpdev80/baseharbor/actions/runs/49705045990) · [merge witness](https://github.com/mcpdev80/baseharbor/commit/481a33cf01e033eb271b7d4ef04d75fcb9b663ca)
- The new planner selects six native jobs from a representative eight-job combined native route, retaining the standalone jobs where there is no equivalent companion. Both existing-Core capability tests execute once per engine when selected together. The dedicated mocked Podman service-stop unit test is delegated only when the exact trusted atomic follow-up executes it. Release provenance pins and historical independent exact-source approvals remain explicit.
- An [additional metadata policy correction](https://github.com/mcpdev80/baseharbor/pull/2105) prepares the first hotfix pin and checks an independently scoped HF-04/HF-12 pair in one integration. The [develop CI forward-port](https://github.com/mcpdev80/baseharbor/pull/2106) retains its own catalog and release scope. The card remains active pending protected product integration evidence.

- 2026-12-16: The [scoped product integration](https://github.com/mcpdev80/baseharbor/pull/2094) passed 30 required/executed jobs on one exact candidate with both original corrections. The source-only develop forward-port is [#2108](https://github.com/mcpdev80/baseharbor/pull/2108). The verified [develop CI prerequisite #2106](https://github.com/mcpdev80/baseharbor/pull/2106) is already integrated at `f8bc980025f92de57d46eeb6a7817b30d58befdd`.

- 2026-12-16: The shared inspection candidate [#2107](https://github.com/mcpdev80/baseharbor/pull/2107) executed 29 successful jobs in 8m 36s, with 24 skipped and zero reused. The four original green runs executed 25, 21, 21 and 20 jobs in 19m 39s, 19m 12s, 19m 55s and 21m 03s. The shared run executed both affected atomic connectivity gates once each, compared with eight executions across the original runs. All four original heads remain ancestors and the tested tree is unchanged in the protected merge. [Shared run](https://github.com/mcpdev80/baseharbor/actions/runs/49712718159) · [merge witness](https://github.com/mcpdev80/baseharbor/commit/20b7607bccf722d718a865679ad7e4efbf4c47a3)

- On 2026-12-16, shared [Core #2109](https://github.com/mcpdev80/baseharbor/pull/2109) passed 42 executed jobs in 26m 59s, with 20 skipped and zero reused. Four original green runs executed 23, 31, 22 and 16 jobs in 19m 22s, 37m 46s, 19m 23s and 18m 01s. The shared run retained all independent runtime obligations. The previously separate guided CLI subset was discovered by the full CLI package shards, with 77 passing Guided test events and zero skipped or failed Guided tests in the ledgers. Both native Keycloak/Core jobs and the independent Docker identity gate passed. [Exact run](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457) · [merge witness](https://github.com/mcpdev80/baseharbor/commit/2ddfce5d60f283882570e77be209733b4d31d81c)

- On 2026-12-16, the first metadata pin exposed a lossy incremental validation matrix. The [scope preservation task](t-20261216-hotfix-ci-validation-matrix-scope.md) tracks the correction through the existing trusted runner. Broad CI, exact-source exceptions for ordinary edits and runtime reruns for metadata remain outside the selected scopes.

- On 2026-12-16, the new stable catalog path and validation metadata were verified in the protected [exact metadata run](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232). The explicitly scoped Demo pin and bilingual documentation jobs passed. The shared inspection and runtime integration runs above measure executed jobs and elapsed CI, while the paired-fixture audit records only proven duplicate executions. Branch protection and the original distinct regression and runtime obligations remained mandatory.

- 2026-12-16: The independent unattended-cleanup develop candidate passed. The protected base advanced with the new permanent Prometheus source mapping. GitHub required a selected result on the current integration tree. The existing hotfix and develop PRs now combine the disjoint cleanup and metrics changes, preserving the original heads and selecting the union once on each protected target. Only this affected PR pair was updated. [Earlier develop proof](https://github.com/mcpdev80/baseharbor/actions/runs/49741116310) · [New hotfix verification](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [New develop verification](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226)

- 2026-12-16: The shared cleanup and Prometheus integration passed 38 executed jobs on the hotfix in 30m 30s and 34 on develop in 26m 19s. Both exact trees merged with original cleanup commit ancestry intact. The durable source registration added the two affected atomic observability jobs. The one-file Demo pin passed eight selected source jobs with no runtime scope. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226) · [Demo pin](https://github.com/mcpdev80/baseharbor/actions/runs/49749834963)

## Terminal Demo cleanup scope and shared native fixes

The VM diagnostics reproduced the first failing path and continued from the original application state after each correction. Docker completed the SQL New/Edit and teardown sequence. Podman verified the corrected Quadlet build, managed OpenBao recovery, and a fresh same-owner session before the existing idempotent confirmation. The native SQL removal then passed after protecting the lab's existing Quadlet source directory from group writes. The remaining Podman checks continue on that Target.

The local selector for the combined Core and Demo trees retains all 40 existing release scopes and adds the affected Failure group on Docker and Podman. Its scoped rule compares the protected cleanup source with the reviewed status predicate and leaves the terminal Full Destroy state and ownership checks in place. Both protected Core candidate previews select six existing atomic jobs, along with their package and CI policy checks. The hotfix and develop candidates share all seven product and regression source blobs. The protected jobs will provide the executed-job counts and elapsed-time comparison. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49844319338) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49844283158) · [Demo](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49844288155)

The shared Core hotfix run succeeded with 28 executed checks and 23 skipped in 22m 50s in the normal protected workflow. Its selected runtime checks passed on both engines and the protected merge retained the candidate ancestry and tree. The Demo protection workflow ran one aggregate job for 18m 14s. The later Keycloak client-policy correction scopes its isolated hotfix preview to Docker Identity and the affected Go and CLI validations. The develop update retains the existing shared PR. Its prior run cannot attest incremental reuse because the integrated candidate also modifies CI policy sources. [Shared hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49844319338) · [Demo tests](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49844288155) · [Protected merge](https://github.com/mcpdev80/baseharbor/commit/d0751069c3af95d2f733ed49d2c5eab3bf091e97) · [Focused Keycloak follow-up](https://github.com/mcpdev80/baseharbor/pull/2160)

## Trusted OpenBao recovery scope

Core [#2164](https://github.com/mcpdev80/baseharbor/pull/2164) and develop [#2165](https://github.com/mcpdev80/baseharbor/pull/2165) registered the exact existing OpenBao application scope files against both runtimes' Data Capabilities and Backup/Restore. The protected catalog runs passed with no container jobs selected. The legacy OpenBao gate then still required a per-change source binding. [#2167](https://github.com/mcpdev80/baseharbor/pull/2167) and [#2166](https://github.com/mcpdev80/baseharbor/pull/2166) consult the protected catalog for these existing modified files, require all four existing gates and keep OpenBao package verification. Missing, unrelated or unsupported source changes still fail closed.


## Local MCP startup scope

The existing planner now compares the immutable base and integration contents of the mixed MCP source outside its local stdio startup. The recorded scope retains the MCP contract and both Core-less lifecycle gates and still rejects other mixed registration changes. The protected policy-only runs each executed 10 successful checks and no runtime jobs, in 2m 16s on the hotfix and 2m 41s on develop. Their focused scope is separate from the shared-candidate measurements above. The hotfix and develop policy commits are protected. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49803390123) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49803394226)
