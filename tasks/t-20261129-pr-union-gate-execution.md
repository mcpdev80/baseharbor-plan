---
id: t-20261129-pr-union-gate-execution
card_number: "0428-356"
card_short_title: "execute focused PR gates"
type: task
areas: [ci]
release: v0.4.28
version: ""
parent: ""
owner: w411-0428-356-unionexec
kanban_status: wait
kanban_lane: wait
kanban_summary: "Make the selected trusted union real PR evidence: every PR-focused Area gate and Native check selected for an unknown new source…"
kanban_title: 0428-356 · execute focused PR gates
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1894]
sources: []
blocker: ""
wait_reason: "Owner correction 2026-11-29: pause broad 58 Area + 15 Native fallback rollout. Re-scope to affected changed-path checks and verify actual required gates before further dispatch or qualification; preserve candidate, no acceptance."
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1894", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46291058743"]
---

- [ ] t-20261129-pr-union-gate-execution · 0428-356 CI: execute focused union gates on PRs #task #release/v0-4-28 #status/wait #view/wait #area/ci #kind/task
    <!-- generated:card -->
    **Owner:** w411-0428-356-unionexec · **Priority:** high  
    **PR:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
    **Waiting:** Owner correction 2026-11-29: pause broad 58 Area + 15 Native fallback rollout. Re-scope to affected changed-path checks and verify actual required gates before further dispatch or qualification; preserve candidate, no acceptance.  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1894), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle10-2026-11-29/0428-355/review-1894-gate-selection.md), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46291058743)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w411-0428-356-unionexec  
**Priority:** high  
**PRs:** [baseharbor#1894](https://github.com/mcpdev80/baseharbor/pull/1894)  
**Source:** 
<!-- /generated:links -->

## Goal

Make the selected trusted union real PR evidence: every PR-focused Area gate and Native check selected for an unknown new source has a supported executor, produces an inspectable result, and blocks final acceptance when absent. Keep release-only gates outside the union.

## Scope

- In scope, in the existing Draft PR #1894 only: extend `scripts/pr-selected-runtime-matrix.py` and `scripts/pr-stage-boundary.py` so all 19 currently unsupported focused Area gates identified in the independent review map to explicit trusted executor descriptors; implement `scripts/pr-focused-union-gate.sh` to run the PR-safe focused check named by each descriptor and return its real result; add `scripts/pr-union-executors.py` as the purpose-bound registry mapping trusted gate IDs to executor descriptors/commands and `scripts/pr-union-adoption-legacy-guard.sh` as the trusted legacy-pattern guard required by the adoption/conformance executor; add focused regression tests in a new dedicated test file. This card does not add coverage rows for `integration/{docker,podman}/remote-target` or `integration/static/live-console`: the trusted `release-requirements.json` on `origin/develop` lists these only through v0.4.26, not for v0.4.27 or v0.4.28.
- The trusted PR union has 58 Area IDs plus 15 Native IDs. The coverage file has 60 Area rows labeled `selection_scope: focused`, but `atomic/static/mcp` and `atomic/static/shell-ux` are expressly release-only in `pr-stage-boundary.py` and must be excluded. Three more IDs are already `selection_scope: release-only`: `atomic/static/ci-fast-check`, `journey/docker`, and `journey/podman`. Thus five gates are release-only in total; never claim any of these five passed in a PR.
- The 19 currently unsupported PR-focused Area gates are Adoption (4), HA (8), Integration (4), and `atomic/static/{config-matrix,init,agent}` (3). Ensure every one of the 58 PR-union IDs has a blocking PR executor; none may silently become `unsupported`, deferred, advisory, or skipped.
- `integration/static/public-contracts` remains inside the focused PR union: remove its current stage-boundary deferral and route it through the existing `pr_public_contracts` executor. Require it when the trusted original plan selected/deferred it or when unknown-source union selection adds it; do not make it required for an ordinary PR whose original plan did not select it. Owner derives `public_contracts_required` from that trusted selected/deferred plan state; hardcoded false for an actually selected gate and global requirement from catalog membership alone are both incorrect.
- Matrix handoff contract to Owner CI: emit `extra_include` as an array of `{id, runtime, gate}` for additional union-runner jobs only, where `id` is the trusted gate ID, `runtime` is exactly `static`, `docker`, or `podman`, and `gate` is the trusted executor command key; emit `extra_required` as a boolean that is true exactly when this extra blocking matrix is nonempty. Do not duplicate IDs already covered by existing matrices or derive any field from candidate-supplied text. `integration/static/public-contracts` stays on its existing `pr_public_contracts` job, required from the trusted plan.
- Candidate-referenced gate IDs are also claims, never executor authority: accept them only through the trusted `component.path -> surface -> gate.covers -> gate.id -> exact executor-registry entry -> concrete PR job/input -> required final check` chain. Registry lookup is exact by complete gate ID; prefix/pattern matches such as `adoption/*`, `ha/*`, or `atomic/runtime/*` never authorize an unmapped ID. The registry is read only from the trusted controller path provided by `BASEHARBOR_TRUSTED_REGISTRY`; the adoption legacy-pattern guard is likewise supplied from the trusted controller path via `BASEHARBOR_TRUSTED_ADOPTION_GUARD`. The runner must fail closed when either required path is absent or invalid and must never fall back to a helper from the PR checkout. Missing/unknown IDs, missing exact executors, invalid inputs, or advisory executors fail before a green plan is emitted.
- The runner accepts only a validated trusted executor descriptor and a bounded gate ID/runtime/parameter tuple; it must not evaluate candidate-provided shell text or execute release, tag, deployment, or other productive actions. Each emitted result identifies the exact gate ID and exits with the real focused check status; no placeholder or skipped result counts as execution.
- Preserve `scripts/pr-gate-coverage.json` as-is; this card owns no source-row additions. Do not edit rows owned by cards 0428-326 and 0428-348.
- Out of scope for this worker: `.github/**`, `scripts/pr-gate-plan.py`, `scripts/validate-pr-gate-coverage.py`, `scripts/pr-native-gate-plan.py`, `scripts/pr-required-final.py`, candidate/final-verifier logic, `scripts/release-requirements.json`, or edits to cards 0428-326/348. These remain Owner or existing-card scope. Owner supplies the same-PR workflow wiring and trusted planner/final-verifier changes required to run and enforce these outputs.
- No new PR, separate catalog PR, release execution, gate deferral, advisory conversion, or CI bypass. This contribution is integrated into existing Draft #1894 by its Owner.

## Acceptance

- `pr-stage-boundary.py` accepts an Area ID for PR execution only when a concrete executor ID is present; all 19 newly unsupported IDs have explicit supported paths and unknown IDs fail closed.
- `scripts/pr-focused-union-gate.sh` executes each supported trusted descriptor using a concrete existing PR-safe focused check. For every emitted ID, demonstrate the expected command path and real terminal outcome; an unmapped gate or unsafe/unavailable prerequisite returns failure before any green result. No no-op, `true`, fake success, or suite deferral is accepted.
- Each runner invocation accepts exactly one positional trusted gate ID; the runner resolves it through the trusted descriptor and rejects unknown IDs, malformed/unsafe inputs, and missing required inputs before executing a command. The descriptor-to-executor-ID-to-check-command-to-result-path mapping is recorded with exact file:line references and an example before Owner workflow wiring is declared complete.
- The runtime mapper and stage-boundary outputs account for exactly the complete trusted focused PR-union Area IDs; derive this set dynamically from the validated trusted catalog and release-only classification, without hardcoded cardinality assertions (58 Area and 15 Native are current observations only). `integration/static/public-contracts` uses its existing blocking PR executor. `atomic/static/mcp`, `atomic/static/shell-ux`, `atomic/static/ci-fast-check`, `journey/docker`, and `journey/podman` stay outside the PR union and are never claimed as PR-passed.
- Regression tests cover the 19 previously unsupported IDs, exact dynamic Area/Native ID preservation, rejection of unknown IDs and prefix-only executor matches, proof that a focused gate without an exact executor cannot be treated as passed or deferred, and runner dispatch/result behavior for every trusted descriptor. A catalog mutation test adds a new trusted focused ID and proves the expected set changes dynamically; without an exact executor it fails closed, and when registered it is required in the matrix and final check. A malicious PR-checkout registry cannot override trusted mappings; absent/invalid `BASEHARBOR_TRUSTED_REGISTRY` fails closed.
- Preserve the full semantics of each original gate owner. The adoption/conformance executor must include both `TestWorkloadSourceCrossSourceSemanticParity` and `TestWorkloadSourceResolution` from `.github/workflows/pre-release.yml`; the focused PR path and regression prove these exact required checks run, rather than substituting a weaker adoption-only command.
- Required-final selection is plan-specific: regression cases prove an ordinary PR plan without `integration/static/public-contracts` does not require its job, while unknown-source union selection includes it as blocking; when selected, skipped or failed job evidence blocks.
- Preserve the original adoption legacy-pattern guard from `.github/workflows/pre-release.yml` as part of that same gate. Record its exact source lines and check semantics, run the trusted helper from the controller path, and include a regression proving a violating candidate fails; a PR-checkout helper cannot replace it.
- Do not invent active release requirements or add coverage rows for `remote-target` or `live-console` under this card. Reconsider only if the trusted release requirements for the target release explicitly include them; preserve all existing catalog rows.
- The same Draft #1894 supplies blocking workflow jobs for every emitted executor ID. Owner changes to `.github/workflows/ci.yml` provide `BASEHARBOR_TRUSTED_REGISTRY` from the trusted controller revision (for example, `git show "$controller:scripts/pr-union-executors.py"`) before runner invocation; the candidate checkout is never the registry source. Owner changes to final-verifier files are integrated; skipped, missing, or merely Boolean-required jobs do not satisfy acceptance.
- The complete unknown-source result contains exactly all dynamically derived trusted focused Area and Native IDs (currently 58 and 15 respectively); Native planner/final-check implementation remains Owner scope, but its actual outputs and missing-member rejection are proven in the integrated candidate.
- Stage output carries exact selected gate IDs and trusted expected-executor descriptors; the final verifier (Owner scope) compares expected IDs, matrix items, actual workflow jobs, and required successful results exactly. Missing, skipped, duplicate, or nonblocking jobs fail.
- Five named regressions from the independent review are present in #1894 and Hosted CI executes them: `test_stage_boundary_accepts_focused_area_union_only_with_executors`, `test_unknown_source_native_union_is_all_15_trusted_checks`, `test_candidate_coverage_cannot_reduce_unknown_native_or_area_union`, `test_pr_selected_checks_reject_missing_union_matrix_member`, and `test_candidate_gate_requires_trusted_executor_and_blocks_final_check`. The last test proves an unknown/unmapped candidate gate fails, a known ID maps to a concrete blocking job, a missing/skipped job blocks final acceptance, and a valid extra gate remains required.
- Add `test_public_contracts_keeps_existing_blocking_pr_executor`: `integration/static/public-contracts` is selected from trusted input, mapped to the existing `pr_public_contracts` job, and missing/skipped job output blocks final acceptance.
- Add `test_public_contracts_required_only_when_selected_or_union_added`: an ordinary trusted plan that omits this gate does not expect its job; unknown-source union selection adds it and requires a non-skipped successful result.
- Add `test_union_executor_matrix_emits_extra_include_schema`: each extra item has exactly the trusted `{id,runtime,gate}` values and `extra_required` matches whether the blocking matrix is nonempty.
- Add `test_union_executor_registry_rejects_prefix_only_entries`: prefix-level fallback cannot authorize an unknown gate ID even when sibling IDs have valid executors.
- Runner regressions prove each executor descriptor calls its concrete PR-safe check and reports the gate-specific result; unknown descriptors, unsafe parameters, unavailable required inputs, nonzero commands, and skipped jobs never yield success. The stage-boundary regression confirms `public-contracts` is selected, while all five release-only gates are excluded.
- Record exact candidate SHA, test ID, selected gate/executor ID, trigger, and terminal Hosted CI run URL/outcome. No acceptance while any required test or focused gate is missing, skipped, red, or not mapped to a real PR executor.

## Required checks

- Implementer performs only non-test format/vet/build prechecks locally; tests run in Hosted CI.
- Hosted `PR · Focused Python` and `PR · Validation · pr-planner-tests` execute the named regression tests on the integrated exact head.
- Hosted PR matrix exposes every expected focused Area and Native ID as a blocking job/result; verify both a valid unknown-source case and rejection of a missing union member.
- Preserve proof-run evidence; do not cancel a run required for qualification.

## Dependencies and file ownership

- Owned files: `scripts/pr-selected-runtime-matrix.py`, `scripts/pr-stage-boundary.py`, `scripts/pr-focused-union-gate.sh`, new `scripts/pr-union-executors.py` trusted executor registry, new `scripts/pr-union-adoption-legacy-guard.sh` trusted gate helper, and one new dedicated test file for union executor behavior.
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
