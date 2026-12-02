---
id: t-20261129-pr-union-gate-execution
card_number: "0428-356"
card_short_title: "execute focused PR gates"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: "Quality (independent review)"
kanban_status: review
kanban_lane: review
kanban_summary: "For PR #1894, focused gates and required Hosted checks are complete on merged head 93c7d15625639fbdc7e52d056b4efb4cbad2368c; no…"
kanban_title: 0428-356 · execute focused PR gates
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1894", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46307028736", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/1894-merge-review-reconcile.md"]
---

- [ ] t-20261129-pr-union-gate-execution · 0428-356 CI: execute focused union gates on PRs #task #release/v0-4-28 #status/review #view/review #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** Quality (independent review) · **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46307028736), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/1894-merge-review-reconcile.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261129-trusted-plan-additive-coverage](t-20261129-trusted-plan-additive-coverage.md)  
**Owner:** Quality (independent review)  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
**Source:** 
<!-- /generated:links -->

## Goal

For PR #1894, focused gates and required Hosted checks are complete on merged head `93c7d15625639fbdc7e52d056b4efb4cbad2368c`; no independent final-head review is exposed by GitHub. Quality must inspect the exact diff and record its verdict before this card closes.

## Outcome and acceptance

PR #1894 merged from exact head `93c7d15625639fbdc7e52d056b4efb4cbad2368c` and required Hosted checks passed. GitHub exposes no independent review on that head. Quality must inspect the final diff and trusted/candidate boundary and record an exact-head verdict before this card and dependent 0428-355 can close.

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

## PO disposition — 2026-11-30

Owner integration and exact-head Hosted checks are complete: PR #1894 merged from head `93c7d15625639fbdc7e52d056b4efb4cbad2368c` as `5d7386ffed4531afe264a4195271cd19f9c5cb73`; `PR Selected Checks`, candidate-only checks, focused Python, planner tests, and candidate workflow results were successful on that head. The older written independent review is blocked/request-changes on head `1662f4a3e70d236dba1994f054bae90d2c571844`; I found no inspectable final-head review record, and the live PR API reports no reviews. Do not accept from merge/green CI alone. Await Maintainer disposition after an independent exact-final-candidate review record is available.


## Planning reconciliation — 2026-12-02

Review candidate: merged PR #1894 final head `93c7d15625639fbdc7e52d056b4efb4cbad2368c`. Required Hosted checks were successful on that head, but the previous written review requests changes on `1662f4a3e70d236dba1994f054bae90d2c571844`; GitHub review submissions are absent. Next action is an independent review of the final diff and trusted/candidate boundary, with a specific final-head verdict. Do not infer completion from merge or green CI.
