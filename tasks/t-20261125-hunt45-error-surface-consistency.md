---
id: t-20261125-hunt45-error-surface-consistency
card_number: 0428-323
card_short_title: centralize error
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: "Consistent, actionable machine error surface: every machine ErrorCode has one canonical remediation vocabulary (starting with…"
kanban_title: 0428-323 · centralize error
priority: ""
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1905"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46323060446", "https://github.com/mcpdev80/baseharbor/actions/runs/46326951586", "https://github.com/mcpdev80/baseharbor/pull/1901", "https://github.com/mcpdev80/baseharbor/pull/1905", "https://github.com/mcpdev80/baseharbor/actions/runs/47408155404", "https://github.com/mcpdev80/baseharbor/actions/runs/47410309623"]
active_pr: 1905
head_sha: bef895e4d254fb36c1d4ccb3440e58156a5a1632
---

- [ ] t-20261125-hunt45-error-surface-consistency · CLI: centralize error classification, canonical auth hints and Next/Remediation discipline #task #release/v0-4-28 #status/active #view/active #kind/bug
    <!-- generated:card -->
    **PR:** [baseharbor#1905](https://github.com/mcpdev80/baseharbor/pull/1905)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46323060446), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46326951586), [proof 3](https://github.com/mcpdev80/baseharbor/pull/1901), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1905), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47408155404), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47410309623)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Priority:** not set  
**PRs:** [baseharbor#1905](https://github.com/mcpdev80/baseharbor/pull/1905)  
**Source:** 
<!-- /generated:links -->

## Goal

Consistent, actionable machine error surface: every machine ErrorCode has one canonical remediation vocabulary (starting with authentication_failed naming the concrete command), every partial-completion/ownership conflict error carries a non-empty Next, and the Remediation class enum is declared. Cluster of hunt H-V45 F2, F4, F7, F8.

## Scope

- In scope: internal/machine/contract.go (Classify registry / registration seam for internal sentinels), cmd/baha/main.go classifyMachineCLIError, cmd/baha/mcp.go:331-334, cmd/baha/node_owner_context.go:26, cmd/baha/node_disconnect_client.go:29,216, cmd/baha/node.go:414, internal/operatorauth/authorization.go:204-206, the nine Next-less machine.Error literals listed in the akte F7 table, docs/reference/errors.md (remediation enum declaration).
- Out of scope: auth/consent SEMANTICS (no guard is weakened; hints only), exit-code documentation (0428-321), app exec envelope (0428-322).

## Acceptance

- One canonical Next string per authentication-denial site for the same error class, naming `baha login` with its Target/environment argument; the akte F2 variant list is resolved to it.
- All nine F7 machine.Error literals (plus CauseCode at cmd/baha/node_disconnect_client.go:216) carry a concrete Next.
- A test asserts every exported internal sentinel reachable from the CLI JSON surface classifies to a non-internal_error code, or a central registration table maps it (F4).
- Remediation values are restricted to the declared enum in docs/reference/errors.md; snake_case `operator_review` and the three free-sentence sites are normalized, their sentences moved to Next (F8).

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding:** ☑ normal (auto-discovered) — the existing selected Go unit shards run `cmd/baha` tests, and `PR · Affected Go packages` runs the affected `internal/machine` package. The focused `cmd/baha` regressions include `TestErrorSurfaceRegistryDefaultRemainsNonRetryablePolicyDenial` on `cli-2`, `TestErrorSurfaceClassifiesEveryMachineSurfaceSentinel`, `TestErrorSurfaceMachineSurfaceSentinelMapMatchesRegistry`, `TestErrorSurfaceAuthenticationSitesShareOneCanonicalVocabulary`, `TestErrorSurfaceCanonicalizesMCPAuthenticationAtBoundary`, `TestErrorSurfacePartialCompletionSitesCarryConcreteNext`, `TestErrorSurfaceRemediationVocabularyIsRestrictedToTheEnum`, `TestErrorSurfaceMachineJSONEnvelopeUnchanged`, and `TestErrorSurfaceUnauthorizedAPIErrorKeepsCanonicalNext`. The changed `internal/machine/contract_test.go` cases are `TestClassifyExpectedMachinePreconditions` and `TestClassifyKeepsConfigMessage`. No `REQUIRED_CLIENT_TESTS` contract registration or new check is needed. The seven added source-catalog rows reference the Atomic Docker and Podman data-capabilities surfaces. Verify the actual runtime job selection from the trusted plan for the exact integration candidate. The Go test binding uses the existing package and shard checks above.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/main.go`, `cmd/baha/mcp.go`, `cmd/baha/node_owner_context.go`, `cmd/baha/node_disconnect_client.go`, `cmd/baha/node.go`, `cmd/baha/control_plane_destroy.go`, `cmd/baha/control_plane_stop.go`, `cmd/baha/node_disconnect_lifecycle.go`, `cmd/baha/target_definition_change.go`, `cmd/baha/application_stop_impact.go`, `cmd/baha/target_definition_change_plan.go`, `cmd/baha/runtime_explorer_authority.go`, `cmd/baha/provider_external_removal.go`, `cmd/baha/application_provider_plan.go`, `internal/machine/contract.go`, `internal/machine/contract_test.go`, `internal/operatorauth/authorization.go`, `cmd/baha/error_surface_sentinel_test.go`, `docs/reference/errors.md`. Shared `scripts/pr-gate-coverage.json` remains reserved to 0428-351 and is not owned by this card.
- Shared files: docs/reference/cli.md and docs/reference/errors.md are shared with the sibling H-V45 cards (0428-321/322/323) - coordinate to avoid overlapping rewrites.

## Handoff

- Cast from bug hunt H-V45 (Funde->Karte-Pflicht), intake akte evidence/r28-welle6-2026-11-27/bughunt-hv45-cli-errors/intake-1.md, anchor develop 2a141387dbbaf24f52501a0f66f1abf61cf8fcda (verified live at intake). Unassigned; no branch or PR yet.

## Candidate handoff — 2026-11-30

PR #1905 is OPEN against develop at exact head 76ec44f87b2d309957c9ca59eacdc43344b93650. Hosted run 46323060446 is in_progress on the exact head; Flash owns observation through terminal status and will return the exact gate results and run evidence. The worker session is released with its worktree and PR preserved. This is a review candidate only; acceptance awaits terminal required checks and independent review.

## Luna disposition — 2026-11-30

Hosted run [46323060446](https://github.com/mcpdev80/baseharbor/actions/runs/46323060446) terminated `failure` on exact PR head `76ec44f87b2d309957c9ca59eacdc43344b93650`; PR #1905 remains OPEN and merge-blocked. `PR Selected Checks`, `PR · Candidate-added checks`, and `PR · Validation · ci-executor-tests` failed. The Plan output reports unresolved coverage for `cmd/baha/mcp.go`, `cmd/baha/mcp_tools.go`, `internal/repositoryinspect/compose_detection.go`, and legacy runtime impact without declared gate coverage for docs/errors plus the coverage catalog.

The candidate also changes `scripts/pr-gate-coverage.json`, whose row ownership is reserved to w417 until #1901 lands, and contains `scripts/w421-add-coverage-rows.py`, a lane helper that does not belong in the product branch. No acceptance or merge. Correct the same PR on a verified isolated lane: remove the helper artifact from the product candidate; revert only unauthorized catalog edits; coordinate any required mapping with w417 without changing reserved rows; then run and observe the required Hosted CI on the changed exact head. Keep this card in review until a corrective live CLAIM_READY is verified; then Luna will publish active before GO.

2026-11-30: w428 CLAIM_READY v3 independently verified at worktree workers/w421-0428-323-errsurface-wt, branch lane-0428-323-errsurface, HEAD and ls-remote 76ec44f87b2d309957c9ca59eacdc43344b93650, worktree-only name/email identify w428. No tracked pre-GO changes; untracked runtime artifacts are preserved and outside correction paths. PR HEAD still contains the helper and unauthorized coverage edits by design; remove/reset them only after Flash GO, keeping the 49 product files unchanged.

2026-11-30 Luna disposition h554: choose wait path (c), preserving the no-self-edit coverage ownership rule. Verified #1905 exact head and failed Hosted run 46326951586; no acceptance. w428 remains read-only; no GO until blocker resolution.

## Historical catalog hold — 2026-12-02 (superseded)

The 2026-12-02 notes below recorded that PR #1905 was open at `3ac151a818a40d73e82a7641cdcd899d69b56902`, with a shared `scripts/pr-gate-coverage.json` edit reserved to 0428-351, and required a fresh scope/head review after that reservation. This hold is superseded: 0428-351 is accepted and #1901 merged as `e2d6abec6ee343a7acb40c553b129eba4c58620b`. That resolves only the reservation; it does not approve any #1905 catalog content or satisfy its failed required checks.

## Current disposition — 2026-12-04

PR #1905 remains open and unmerged. Preserve its recorded correction scope: remove the lane helper from the product candidate, limit any mapping to the authorized exact paths, and refresh the exact PR head and required Hosted checks. The old head `3ac151a…` and failed runs remain historical evidence; they do not establish current qualification. No acceptance or merge is claimed.

## In-Progress milestone — 2026-12-04

Core PR [#1905](https://github.com/mcpdev80/baseharbor/pull/1905) is open at exact head `c509eb9863dba16cc6165245842d3ffa077d1eab`. This normal update incorporates live Develop `0a2b59af8e65226556ca8a120799508af3f51af4`; the head commit parents are the preceding PR candidate `affa78b70328b3d42ac2fa819bd7ad3e0dc2cffb` and that exact Develop commit. Official pull-request run [47408155404](https://github.com/mcpdev80/baseharbor/actions/runs/47408155404) was created for this exact head and was in progress at the latest check. No terminal outcome or test result is asserted. Earlier successful run `47277017976` is on old head `585162089bdda0bff6430ebff4d64151252007f4` and does not qualify this candidate. This milestone records only the existing 0428-323 scope and current PR/run identity; no product or CI work is authorized by it.

## Candidate update — 2026-12-04

The previous candidate `c509eb9863dba16cc6165245842d3ffa077d1eab` has a terminal RED result in official run [47408155404](https://github.com/mcpdev80/baseharbor/actions/runs/47408155404): targeted CLI-2 job `145304255538` failed because the Registry default used `provider_unavailable`/retryable instead of the expected non-retryable policy denial. That result is retained as historical evidence. The independently reviewed narrow correction is now live in PR #1905 at exact head `bef895e4d254fb36c1d4ccb3440e58156a5a1632`, on unchanged Develop `0a2b59af8e65226556ca8a120799508af3f51af4`. Official pull-request run [47410309623](https://github.com/mcpdev80/baseharbor/actions/runs/47410309623) is in progress with no terminal outcome observed; no success or test result is claimed. The card remains Active and keeps the existing scope.
