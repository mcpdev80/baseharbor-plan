---
id: t-20261129-pr-union-gate-execution
card_number: "0428-356"
card_short_title: "execute focused PR gates"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "For the changed files in Draft PR #1894, select only the focused tests and required checks that cover the changed behavior and…"
kanban_title: 0428-356 · execute focused PR gates
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894]
sources: []
merge_heads: ["mcpdev80/baseharbor#1894@93c7d15625639fbdc7e52d056b4efb4cbad2368c", "mcpdev80/baseharbor#1964@b1284ed06625c3b3b79daf88238b222867c51e27"]
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1894", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46307028736", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/1894-merge-review-reconcile.md", "https://github.com/mcpdev80/baseharbor/pull/1964", "https://github.com/mcpdev80/baseharbor/actions/runs/47682156234", "https://github.com/mcpdev80/baseharbor/commit/b1284ed06625c3b3b79daf88238b222867c51e27", "https://github.com/mcpdev80/baseharbor/commit/e2da6d91bf57b4706901f3a40e578d83de14973e"]
---

- [x] t-20261129-pr-union-gate-execution · 0428-356 CI: execute focused union gates on PRs #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46307028736), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/1894-merge-review-reconcile.md), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1964), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47682156234), [proof 7](https://github.com/mcpdev80/baseharbor/commit/b1284ed06625c3b3b79daf88238b222867c51e27), [proof 8](https://github.com/mcpdev80/baseharbor/commit/e2da6d91bf57b4706901f3a40e578d83de14973e)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
**Source:** 
<!-- /generated:links -->

## Goal

For the changed files in Draft PR #1894, select only the focused tests and required checks that cover the changed behavior and its actual dependencies. Each selected check must have a real blocking PR execution path and inspectable exact-head evidence; do not apply a blanket 58 Area + 15 Native fallback.

## Scope

- In scope, in existing Draft PR #1894: inventory the exact changed paths and behavior at the current PR head; map each changed product/tooling surface to its directly affected focused tests and genuine required PR checks, including only dependencies that the changed behavior exercises. Identify the trusted source of each requirement and record the path-to-test-to-check mapping before selecting or implementing executors.
- Add `scripts/pr-union-impact-map.py` as the machine-readable, reviewable map for the exact #1894 diff; include Owner-owned workflow/final-check paths for analysis without taking ownership of or editing them.
- The current PR changes `.github/workflows/ci.yml`, PR selection/final-check scripts, focused executor and registry scripts, and their regression tests. The worker documents the affected tests and checks for each changed group; the Owner confirms workflow-owned and repository-required contexts. Do not infer a global fallback from catalog membership, unknown-source status, or the prior 58 Area + 15 Native experiment.
- Implement or retain concrete blocking PR executors only for the focused checks selected by that impact map. A newly affected surface must receive its selected test/check mapping in this same PR. If a changed surface lacks an authoritative mapping or execution route, fail closed and report that specific gap; do not broaden to unrelated areas to mask it.
- Gate IDs remain claims, not executor authority: any selected gate must resolve through trusted source mapping, exact gate ID, exact executor descriptor, concrete PR job/input, and required final check. Prefix or pattern matches never authorize an unmapped ID. Candidate data cannot supply shell commands or override trusted mappings.
- Executors accept only validated trusted descriptors and bounded parameters, run the concrete selected focused check, and report its real result. No placeholder, skipped, advisory, release, journey, deployment, tag, or productive action counts as a passing PR check.
- Preserve existing `scripts/pr-gate-coverage.json` rows and rows owned by cards 0428-326 and 0428-348. Do not add unrelated source coverage rows or claim release-only gates as PR evidence.
- Out of scope for this worker: `.github/**`, `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, `scripts/pr-native-gate-plan.py`, `scripts/pr-required-final.py`, and other Owner-owned workflow/final-verifier files. The Owner integrates and verifies these paths on the same PR head.
- No broad 58+15 fallback, automatic all-area/all-native runs, release-wide matrix, separate PR, coverage-row expansion, or CI bypass. Preserve the existing candidate and its work/evidence pending this re-scope; do not merge until the targeted checks and required contexts pass.

## Acceptance

- `scripts/pr-union-impact-map.py` lists every changed path at the inspected PR head grouped by behavior, the directly affected test IDs, actual required check/context, trusted requirement source, trigger, and rationale. The inventory matches the complete PR file list; unrelated area, native, release, and journey checks are excluded.
- The candidate emits exactly the checks justified by that map; missing, unsupported, skipped, duplicate, red, or nonblocking evidence for a selected required check fails closed. An unresolved mapping blocks acceptance and is reported with the exact path and missing authority.
- Regression tests cover the changed selector, executor, and final-check behavior, including positive selection for affected paths and no unnecessary selection for unrelated paths. Exact tests and paths are named in the impact map after inspecting the current diff.
- Every selected executor is exact-ID, trusted, bounded, and PR-safe. Candidate input cannot inject commands or remove requirements established by the trusted impact map; no catalog-wide fallback is used.
- Owner confirms `.github/workflows/ci.yml`, final-check behavior, and the actual required contexts against live repository policy. The integrated same-PR workflow runs every mapped check on the exact non-Draft head and missing, skipped, or failed mapped evidence blocks.
- Record exact candidate SHA, test ID, mapped check, trigger, and terminal Hosted CI run URL/outcome. No acceptance while any mapped required evidence is missing, skipped, red, or not connected to a real PR execution path.

## Required checks

- Implementer performs only non-test format/vet/build prechecks locally; tests run in Hosted CI.
- Hosted `PR · Focused Python`, `PR · Validation · pr-planner-tests`, and other contexts only when the impact map establishes they are required execute the named regression tests on the integrated exact head.
- Hosted PR jobs expose every impact-map check as a blocking result; no broad catalog-wide matrix is required by default.
- Preserve proof-run evidence; do not cancel a run required for qualification.

## Dependencies and file ownership

- Owned files: `scripts/pr-selected-runtime-matrix.py`, `scripts/pr-stage-boundary.py`, `scripts/pr-focused-union-gate.sh`, `scripts/pr-union-impact-map.py`, new `scripts/pr-union-executors.py` trusted executor registry, new `scripts/pr-union-adoption-legacy-guard.sh` trusted gate helper, and dedicated regression tests for affected selector/executor behavior.
- Shared-file integration: preserve all existing `scripts/pr-gate-coverage.json` rows; this card owns no coverage-row additions for the three currently inactive release requirements.
- Owner-owned shared files: `.github/**`, trusted planners/validators/native and final verifiers. Owner integrates and controls PR #1894; this task must not modify those paths.

## Handoff

- Independent review: `coordinator/evidence/reviews/review-1894-gate-selection.md`, section `HA-Adoption-Integration`; five required regressions and exact code points are listed there.
- Independent review section `Kandidaten-Gates` specifies the trusted ID chain, exact output fields, fail-closed cases, and `test_candidate_gate_requires_trusted_executor_and_blocks_final_check`.
- Latest observation after Owner changes: Draft #1894 head `85e261468615bc760750b25e12e2fca5b250cdd2`; run 46287786419 completed success on that SHA, but `PR Selected Checks`, `PR · Focused Python`, `PR · Trusted Plan`, `PR · Native gate plan`, and `PR · Public Contracts` all skip. Focused diagnostic run 46285872269 on temporary #1896 head `efe10103c27889ebe3292b129ca3c917a91adc3d` failed as expected on the missing-executor path. Neither run is acceptance evidence for the final integrated candidate.
- No acceptance, merge, or release is implied by this card.

Run 46291058743 auf SHA 98d583a7e293503d90a78cebc31e9078a08a4014 meldet completed/failure: 127 Tests, 2 Fehler, 3 Ausnahmen, 1 übersprungen. PR #1894 steht auf SHA c90a67f8334542e2f73891221e21e0a11110f29c; hierfür fehlt noch ein Hosted CI Ergebnis. w411 ist idle. Keine Abnahme.

w411 END r5 verified; contribution abf649b44 is an ancestor of current PR #1894 head 76c614c3. Current qualification evidence: run 46292041014 queued on matching #1896 tree; canary #1897 run 46291361290 reports consent failures in atomic/docker/full-destroy and atomic/podman/observability. Review may begin, but acceptance is blocked pending terminal exact-head Hosted CI and consent-path correction; no green claim.

Current PR #1894 head is d1f3c3233b65d4babe38c326e029c0d5928a1097 (Draft). Owner correction supersedes rollout of a broad 58 Area + 15 Native fallback as an assumed policy. Keep the candidate and prior evidence; targeted gate duties must be re-established from changed paths and actual required checks before more qualification. Canary run 46291361290 cancellation requested; it is still queued at last observation.

Owner-Entscheid impact-only umgesetzt. w411 setzt dieselbe Karte im bestehenden sauberen Worktree fort; keine 58+15-Auswahl, keine breiten Läufe. Aktueller PR #1894 bleibt Draft/ungemerged; gezielte Impact-Map und Owner-bestätigte Pflichtchecks sind noch offen.

w411 hat die Arbeit auf Stand 5f6a47e350 mit Zuordnung aller 21 geänderten Pfade beendet. #1894 ist noch ein Entwurf; Run 46292609924 hat PR Selected Checks und Trusted Plan übersprungen. Wir warten auf die Owner-Integration und den erforderlichen Run nach Aufhebung des Entwurfsstatus.

Zusatzbeleg von Flash: w411s Stand 5f6a47e350 ist kein Vorfahr von #1894 auf d1f3c3233. Die Pfadzuordnung ist daher noch nicht im Kandidaten; Owner-Integration bleibt Voraussetzung. Run 46292609924 übersprang PR Selected Checks und Trusted Plan. Keine Abnahme.



## Earlier Review-lane check — 2026-12-04

PR #1894 is merged from exact head `93c7d15625639fbdc7e52d056b4efb4cbad2368c` at merge `5d7386ffed4531afe264a4195271cd19f9c5cb73`; run [46307028736](https://github.com/mcpdev80/baseharbor/actions/runs/46307028736) succeeded at that exact head, including PR Selected Checks, Native gate plan, Focused Python, planner/executor tests and candidate workflow results. GitHub reported no PR reviews. At that checkpoint, the card remained in Review pending independent exact-head review and Maintainer disposition. Keep selection focused on checks justified by changed behavior. 0428-422’s owner-owned bindings apply to its named candidates.

## Earlier Develop follow-up — 2026-12-04

Read-only review is bound to Core Develop `67b33edca4d39848231b30fe68dcf632d52f5367` and published Plan main `2e572721e1223dd1ffd25f63477eceba835a3ea0`. The #1894 positive Hosted witness above remains exact and valid, but does not close either source-completeness requirement below.

- #1924 merged as `df7b974c0a3c4dc67d7595465f27bc710509acb8` from head `d34ea3fff7f4ce462c4b279d159c94a9d9024a11`; exact run [46620765200](https://github.com/mcpdev80/baseharbor/actions/runs/46620765200) passed. It fixes trusted-base/candidate-only gate classification; its candidate gate job passed 18 tests, including trusted-base retention and candidate-authored catalog rows not granting trust. This resolves that distinct classifier defect only.
- #1952 merged as `9805f259044f00843f787fea3874c2a1f0009d25` from head `6aa6e3d24f148bceee9700c6d9dd7ebec6a76cc0`; exact run [47276996814](https://github.com/mcpdev80/baseharbor/actions/runs/47276996814) passed. It adds a fixed two-surface route only for `cmd/baha/application_destroy_authorization.go`.
- #1953 merged as current Develop from head `908422024ddcfb86e491986be0a5b45181679d61`; exact run [47296553842](https://github.com/mcpdev80/baseharbor/actions/runs/47296553842) passed. It admits exact added/modified ordinary Go `_test.go` mappings after same-PR path and candidate-tree checks; it does not define a minimum for production Go sources.

Same-PR coverage for a newly unowned production Go source can still declare only a subset of its required Native surfaces. A trusted per-source minimum is missing. The #1894 merge also lacks `scripts/pr-union-impact-map.py` and the complete required path → behavior → test → blocking check map. The current disposition below gives the verified file count.

The card remained in Review at this checkpoint. The missing evidence was a trusted minimum mapping for new production-source Native surfaces, a regression that proves an omitted required runtime stays required or fails closed, and the complete impact map bound to blocking Hosted results. Preserve focused-only selection and Owner-owned workflow/planner boundaries.

## Current disposition — 2026-12-04

Return to Planned pending new assigned work. The merged #1894 PR actually changes 52 files ([GitHub file list](https://github.com/mcpdev80/baseharbor/pull/1894)); it does not contain `scripts/pr-union-impact-map.py`, so the required complete path → behavior → test → blocking-check map is still absent. The map must cover all 52 paths, including Owner-owned paths as analysis only. A trusted minimum for Native surfaces of newly changed production Go sources and a regression proving an omitted required runtime remains selected or fails closed are also missing. #1940 supplies only its specifically declared runtime routes, and #1960 changes planner-fixture isolation; neither closes these 0428-356 requirements. Keep the existing Owner workflow boundary and focused-only policy.

## PO disposition — 2026-11-30

Owner integration and exact-head Hosted checks are complete: PR #1894 merged from head `93c7d15625639fbdc7e52d056b4efb4cbad2368c` as `5d7386ffed4531afe264a4195271cd19f9c5cb73`; `PR Selected Checks`, candidate-only checks, focused Python, planner tests, and candidate workflow results were successful on that head. The older written independent review is blocked/request-changes on head `1662f4a3e70d236dba1994f054bae90d2c571844`; I found no inspectable final-head review record, and the live PR API reports no reviews. Do not accept from merge/green CI alone. Await Maintainer disposition after an independent exact-final-candidate review record is available.

## PR/Review stand — 2026-12-06 (0428-356 review publication)

The REVISE correction against merged PR #1894 is implemented in corrective PR [#1964](https://github.com/mcpdev80/baseharbor/pull/1964) and the card moved to Review; acceptance is a separate validated publication.

- Corrective PR #1964 merged into `develop` at `2026-12-06T19:15:53Z`; merge commit `e2da6d91bf57b4706901f3a40e578d83de14973e`; exact reviewed head `b1284ed06625c3b3b79daf88238b222867c51e27` (rebased onto `develop 5e792d18`, patch byte-identical to prior head `65b32ea7`).
- Mandatory checks: run [47682156234](https://github.com/mcpdev80/baseharbor/actions/runs/47682156234) — completed success on exact head `b1284ed0` (trusted plan `coverage_status=resolved`, focused gate selection `atomic/docker/data-capabilities`, no fallback).
- Independent review completed with approve on exact head `b1284ed0`.
- Result: `scripts/pr-union-impact-map.py` maps all 52 paths of the #1894 diff (behavior grouping, affected test IDs, blocking checks, trusted requirement source, trigger, rationale; Owner-owned paths analyzed only). `scripts/pr-native-source-minima.json` plus fail-closed enforcement in the additive-coverage path establish the trusted per-source Native minimum that candidates cannot shrink. `scripts/test_pr_gate_coverage.py::TrustedNativeMinimumTests` (including the review repro) proves an omitted required Native surface or binding fails closed. Focused-only policy preserved; existing `scripts/pr-gate-coverage.json` rows and `.github/**` untouched.
- #1894 remains the corrected historical target with unchanged captured witness; #1964 is the reviewed and merged corrective PR. Both reviewed heads are published in `merge_heads` so the acceptance commit validates against this published review state without changing the reviewed PR set.

## Acceptance record — 2026-12-06 (0428-356 closure)

The 2026-12-04 disposition's open items are closed by PR #1964 at exact head `b1284ed06625c3b3b79daf88238b222867c51e27`:

- `scripts/pr-union-impact-map.py` exists and maps all 52 paths of the #1894 diff to behavior groups, affected test IDs, blocking checks, trusted requirement source, trigger and rationale; Owner-owned paths are analyzed only. Self-checks (`--diff-file`, `--verify-git`, `--verify-head-tests`) pass.
- `scripts/pr-native-source-minima.json` plus fail-closed enforcement in `validate-pr-gate-coverage.py:additive_candidate_coverage` establish the trusted per-source Native minimum; candidate data cannot shrink it.
- `scripts/test_pr_gate_coverage.py::TrustedNativeMinimumTests` (12 methods, including the review repro) proves an omitted required Native surface or binding fails closed.
- Focused-only policy preserved; existing `scripts/pr-gate-coverage.json` rows untouched; `.github/**` unchanged.

Independent review completed on the exact head `b1284ed0` with approve; merge into `develop` and public closure are authorized by the owner direction of 2026-12-06. PR #1964 is the reviewed and merged corrective PR; #1894 remains the corrected historical target and its captured witness record is unchanged.

## Merge witness — 2026-12-06

PR #1964 merged into `develop` at `2026-12-06T19:15:53Z`, closing all three REVISE findings against merged PR #1894.

- **Reviewed head:** `b1284ed06625c3b3b79daf88238b222867c51e27` (rebased onto `develop 5e792d18`; patch byte-identical to prior head `65b32ea7`)
- **Merge commit:** `e2da6d91bf57b4706901f3a40e578d83de14973e`
- **CI run:** [47682156234](https://github.com/mcpdev80/baseharbor/actions/runs/47682156234) — completed success on exact head `b1284ed0` (trusted plan `coverage_status=resolved`, focused gate selection `atomic/docker/data-capabilities`, no fallback)
- **Independent review:** completed on exact head `b1284ed0` (approve); this closure is authorized by the owner direction of 2026-12-06.

Acceptance result: `scripts/pr-union-impact-map.py` covers all 52 paths of the #1894 diff with behavior grouping, affected test IDs, blocking checks, trusted requirement source, trigger and rationale; the trusted per-source Native minimum (`scripts/pr-native-source-minima.json`) is enforced fail-closed in the additive-coverage path and candidates cannot shrink it; the omission regression suite fails closed. Focused-only policy and the Owner workflow boundary were preserved.
