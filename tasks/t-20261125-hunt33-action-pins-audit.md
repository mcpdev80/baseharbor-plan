---
id: t-20261125-hunt33-action-pins-audit
card_number: "0428-298"
card_short_title: "hunt33-action-pins-audit"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: Luna (Maintainer disposition)
kanban_status: closed
kanban_lane: closed
kanban_summary: "Deliver a current, evidence-backed inventory of third-party GitHub Actions references used by BaseHarbor workflows and identify…"
kanban_title: 0428-298 · hunt33-action-pins-audit
priority: "normal"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: []
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-298-actionpins.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-298-actionpins-refresh.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-298-actionpins-inventory.tsv", "https://github.com/mcpdev80/baseharbor/tree/df7b974c0a3c4dc67d7595465f27bc710509acb8/.github/workflows"]
kanban_owner_hold: false
kanban_followup_needed: ""
---

- [x] t-20261125-hunt33-action-pins-audit · 0428 hunt H-V33: hunt33-action-pins-audit #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** Luna (Maintainer disposition) · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-298-actionpins.md), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-298-actionpins-refresh.md), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-298-actionpins-inventory.tsv), [proof 4](https://github.com/mcpdev80/baseharbor/tree/df7b974c0a3c4dc67d7595465f27bc710509acb8/.github/workflows)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (Maintainer disposition)  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Deliver a current, evidence-backed inventory of third-party GitHub Actions references used by BaseHarbor workflows and identify references that are mutable tags or branches instead of immutable full-SHA pins.

## Scope

- In scope: read-only inspection of tracked `.github/workflows/**` on the current `develop` SHA; every third-party `uses: owner/action@ref` reference, its workflow file and line, and whether `ref` is an immutable 40-character commit SHA or a mutable tag/branch. Distinguish local workflow/action references (`./...`) from third-party Actions.
- Out of scope: edits to workflow or action files, pin changes, CI runs, runtime tests, PR creation, or changes to release/gate policy.
- Execution: read-only

## Acceptance

- Record the exact `develop` SHA and inventory each third-party action reference as `file:line`, action name, ref, and SHA-pinned or mutable classification.
- Summarize counts and list mutable references as findings; do not infer a tag's immutability from its name.
- Record any unavailable or ambiguous reference text as UNKNOWN with its location; do not silently omit it.
- No edits, tests, CI runs or PR operations.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas: none; read-only workflow inventory.
- Shared files: none; no workflow changes are authorized by this audit.

## Handoff

- Read-only audit complete on develop `59205b274d004dc7c71bd6e114660e9c73440267`; evidence: [0428-298 action pins inventory](../evidence/2026-11-30/0428-298-actionpins.md).
- Inventory: 265 `uses:` references; 248 external immutable full-SHA refs, 7 external mutable version tags, 0 external branches, 0 unknown refs, and 10 internal workflow references. Seven mutable refs are listed with file/line in the evidence; the two `targeted-integration.yml` refs were checked against GitHub API and resolve to namespaced tags.
- Scope remained read-only; no workflow edits, tests, CI runs, or PR operations. This is a completed handoff in `review`; only the Maintainer may mark it accepted/closed.

- Handoff includes the exact develop SHA, complete reference table, counts, and evidence path. No code change or CI is expected.

## Task

Hunt H-V33 fund: consolidated action-pinning audit across workflows (which uses: are tag-only vs SHA). Produce the pinning table; fixes need owner scope.


## Luna-Claim-Disposition — 2026-11-30

CLAIM_READY w462 geprüft: Read-only Inventar auf `develop` `59205b274d004dc7c71bd6e114660e9c73440267`, kein Write-Set, Session live. Active Owner ist `w462-0428-298-actionpins`; Flash kann nach Veröffentlichung das Read-only-GO erteilen.


## Luna refresh dispatch — 2026-12-01

The previous inventory measured develop `59205b274d004dc7c71bd6e114660e9c73440267`; current develop has advanced to `96f18baafd6cf25705a6c6c13324ca5de06324a9`. The prior owner `w462-0428-298-actionpins` is no longer live. Ready this existing read-only audit for a refreshed inventory at the live develop SHA. Keep all workflow/action files read-only, no CI/tests/PR actions; publish complete table and counts at `evidence/2026-12-01/0428-298-actionpins-refresh.md`.


## Luna-Disposition — refreshed inventory 2026-12-01

The full read-only inventory and TSV are preserved at [report](../evidence/2026-12-01/0428-298-actionpins-refresh.md) and [line inventory](../evidence/2026-12-01/0428-298-actionpins-inventory.tsv). It contains 265 actual `uses:` references (248 full-SHA pins, 7 mutable version tags, 10 internal refs, 0 branches/unknown); the TSV also has one separator/comment row. The measured develop `96f18baafd6cf25705a6c6c13324ca5de06324a9` is a direct parent of current develop merge commit `64a16557d2a1493a15acbb8dffb464866c2471ee`. PR #1925 changed only `cmd/baha/app_perses_cli_test.go`, so the workflow inventory is unchanged at current develop. The seven mutable tags and corrected classification are reported as Owner-scope findings only; no workflow edit is authorized by this read-only card. Handoff is complete; await Maintainer acceptance/closure.

2026-12-01 refresh: 265 refs, 248 immutable SHA pins, 7 mutable version tags, 10 internal, zero branches/unknown; exact inventory TSV linked. Findings are Owner-scope recommendations only.

## Maintainer acceptance — 2026-12-02

Independent Plan-only validation at Plan base `21a73da597bc0cb254b8abe62be452ac2176c6e2` confirms the refresh evidence is complete. At measured develop `96f18baafd6cf25705a6c6c13324ca5de06324a9`, all 20 workflow files contain 265 `uses:` references, and the published TSV matches every reference by file, line, action, ref, and class: 248 immutable SHA pins, 7 mutable tags, 10 internal workflow refs, and zero branch or unknown refs. Current develop `df7b974c0a3c4dc67d7595465f27bc710509acb8` descends from that measured SHA; a fresh inventory there returns the same 20 files and counts. No workflow files changed between those SHAs.

This accepts the read-only inventory only. The seven mutable tags remain Owner-scope findings; this card authorizes no pin repair, and no repair is included in this acceptance. Current Plan main `91cfa7b8e02e83e6ceeb1ed47510b5c78e269f0b` carries the Maintainer disposition hold as `planned` plus `kanban_owner_hold`; this acceptance resolves that hold and its follow-up notice. The repository's linked-follow-up policy remains applicable to future Blocked cards; this completed card is accepted/Closed and creates no follow-up work.
