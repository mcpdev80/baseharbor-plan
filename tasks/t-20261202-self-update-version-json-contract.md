---
id: t-20261202-self-update-version-json-contract
card_number: 0428-418
card_short_title: candidate version JSON
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Self-update verifies the candidate's actual release version from baha version -o json, so harmless changes to human-readable…"
kanban_title: 0428-418 · candidate version JSON
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1932"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/tasks/t-20261125-hunt47-write-stamp-json-version.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46832186386"]
blocked_by: []
merge_heads: ["mcpdev80/baseharbor#1932@4e75206095fa6c24f970e1677b27a7c8fbd3b2fb"]
---

- [x] t-20261202-self-update-version-json-contract · 0428-418: self-update candidate verification uses machine-readable version JSON #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1932](https://github.com/mcpdev80/baseharbor/pull/1932)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/tasks/t-20261125-hunt47-write-stamp-json-version.md), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46832186386)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1932](https://github.com/mcpdev80/baseharbor/pull/1932)  
**Source:** 
<!-- /generated:links -->

## Goal

Self-update verifies the candidate's actual release version from `baha version -o json`, so harmless changes to human-readable output cannot reject a valid candidate or admit an unexpected version.

## Scope

- In scope: `cmd/baha/update_mutation.go` and `cmd/baha/update_mutation_test.go`; call the candidate with `version -o json`, decode its machine-readable `version` field, normalize it against the requested target, and reject malformed, absent, or mismatching values. Update the existing candidate-script fixtures and add focused positive/negative regressions.
- Out of scope: writer-release stamps and version-gate remediation text (remain under 0428-347); unrelated update/install behavior; `.github/**` changes.
- Same-PR coverage: use the existing trusted CLI package route for both scoped Go files and confirm execution on the exact candidate. The version-gate remediation work in 0428-351 covers a separate behavior.

## Acceptance

- The candidate invocation uses `version -o json` and accepts a candidate only when its decoded version matches the normalized requested target.
- Human-readable output wording is not parsed; changing or localizing that line does not affect verification.
- Missing/empty version, malformed JSON, command failure, and a mismatching version fail closed with a useful error.
- Focused regression covers exact match, mismatch, malformed/missing JSON, and human-output variation using an executable test fixture; no real runtime is needed.
- The same PR records exact changed-path coverage selected by the trusted planner and runs the required `cmd/baha` unit gate on the exact candidate SHA. No Docker/Podman journey is added unless the current planner demonstrates it is required.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding:** ☒ normal (auto-discovered Go tests in `cmd/baha`) · ☐ contract · ☐ new check.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/update_mutation.go`, `cmd/baha/update_mutation_test.go`.
- Shared files: coordinate through the owning task.

## Handoff

- Source: current develop `cmd/baha/update_mutation.go` calls candidate `version` and parses the human line `baha <target> ...`; `versionCommand` already exposes JSON with a `version` field. Relevant broader finding: 0428-347.
- Active-claim check: PR #1901 is owned by 0428-351 and changes neither owned file; its shared catalog edit is deferred to same-PR integration after that card releases the catalog.
- Current state: no product branch or PR yet. Implement and test in one isolated branch; create one product PR for this card, then add its exact coverage rows to that same PR when the catalog write set is available.

2026-12-02 PO assignment: w603 reservation and task worktree/branch verified by Flash. PO confirms implementation may proceed immediately on the two scoped paths. Use the existing tracked cmd/baha/update_mutation_test.go as specified by this card; the proposed new test filename is not approved because no conflicting writer was found. Verify and correct the worktree Git identity before commit, recording git config --show-origin user.name/email; no commit/push until that evidence is correct. Trusted Plan catalog rows remain deferred until #351 releases scripts/pr-gate-coverage.json, then add them to this card’s same PR.

2026-12-02: w603 completed and persisted code/tests in PR #1932 at head 63ef9f34e7136b2bcdc2d51c3d6789c4a5dd0f71 with the exact two owned files and correct lane identity; its session/reservation is released. The only remaining implementation is catalog integration/qualification, which explicitly waits for 0428-351. Flash must reconcile new w604 same-card session and observe run 46832186386 to terminal. No local test run, acceptance, or merge.

2026-12-02 PO reconciliation of Flash handoffs 2806/2813: PR-ready and exact-head unit/native/Selected Checks evidence confirmed; Candidate-added checks are actually SKIPPED in GitHub API, despite Flash handoff saying green. Keep waiting for catalog integration and full applicable qualification.

## Preserved dependency record

PR #1932 is OPEN, non-draft at exact head 63ef9f34e7136b2bcdc2d51c3d6789c4a5dd0f71. Run 46832186386 is terminal SUCCESS with PR Selected Checks and Native gate plan green, but Candidate-added checks and PR · Exact Candidate are SKIPPED. The required same-PR Trusted Plan coverage rows remain unadded because 0428-351 holds the shared scripts/pr-gate-coverage.json write set and is blocked on an Owner-scope .github/workflows/ci.yml fix. Resume this same PR after that blocker is resolved; no acceptance or merge.

## Follow-up disposition — 2026-12-02

The prepared handoff for claim `1564bbb5-da03-46fe-b859-c7d49efd33e5` is resolved by existing follow-up card 0428-351, which owns the shared coverage-catalog dependency needed by PR #1932. Current PR #1932 is OPEN at `63ef9f34e7136b2bcdc2d51c3d6789c4a5dd0f71`; exact-head run 46832186386 is terminal SUCCESS, but Candidate-added checks and PR Exact Candidate were SKIPPED and required coverage rows remain absent. Card 0428-351 is Blocked by existing 0428-422. No duplicate follow-up is needed. Keep this card Blocked by 0428-351 until it is accepted; then add the rows to this same PR and obtain exact-head qualification.

## Current qualification

At [Core #1932](https://github.com/mcpdev80/baseharbor/pull/1932) head `abf1e01aa805415d404208de271475b1ae98c9d4`, the trusted plan resolves both scoped files through CLI package discovery. The [exact pull-request run](https://github.com/mcpdev80/baseharbor/actions/runs/47222018374) passed all four CLI test shards and PR Selected Checks. The plan selects no native gates for this change. The earlier catalog reservation does not block the ordinary Go-package route. The corrected candidate was independently reviewed and synchronized with current develop. The [exact new-base run](https://github.com/mcpdev80/baseharbor/actions/runs/47224910975) verified all four CLI shards and PR Selected Checks at `4e75206095fa6c24f970e1677b27a7c8fbd3b2fb`. The resulting development merge is `2daff52a9d6f9afc3a353e272eecdaa023074c50`.

## Acceptance record

Independent review confirmed the exact `version -o json` invocation and the strict JSON checks before binary replacement. The affected Go job and all four CLI shards passed on the integrated head. [Run 47224910975](https://github.com/mcpdev80/baseharbor/actions/runs/47224910975).
