---
id: t-20261125-hunt43-env-leak-disk
card_number: "0428-316"
card_short_title: "hunt43-env-leak-disk"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w396-0428-306-goldenhelp
kanban_status: wait
kanban_lane: wait
kanban_summary: "One or two sentences: the observable outcome."
kanban_title: 0428-316 · hunt43-env-leak-disk
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1883"]
sources: []
blocker: ""
wait_reason: "post-lift: #1884 muss landen (native consent-recording fix), dann rebase auf develop + pair-rerun auf neuem head"
resolution: ""
evidence: []
---

- [ ] t-20261125-hunt43-env-leak-disk · 0428 hunt H-V43: hunt43-env-leak-disk #task #release/v0-4-28 #status/wait #view/wait #kind/task
    <!-- generated:card -->
    **Owner:** w396-0428-306-goldenhelp  
    **PR:** [baseharbor#1883](https://github.com/mcpdev80/baseharbor/pull/1883)  
    **Waiting:** post-lift: \#1884 muss landen (native consent-recording fix), dann rebase auf develop + pair-rerun auf neuem head  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w396-0428-306-goldenhelp  
**Priority:** not set  
**PRs:** [baseharbor#1883](https://github.com/mcpdev80/baseharbor/pull/1883)  
**Source:** 
<!-- /generated:links -->

## Goal

One or two sentences: the observable outcome.

## Scope

- In scope:
- Out of scope:

## Acceptance

- Each criterion as a plain bullet. Do not use checkboxes here: only the card line above is a checkbox.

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

- Owned files or areas:
- Shared files: coordinate through the owning task.

## Handoff

- 2026-11-27 w396-0428-306-goldenhelp: candidate published. Branch lane-0428-316-envleak-disk, head 66ed3680343b36d6dfff855892867d3c99f349c8 (single commit on develop 6944e8761a, ancestry-proven), PR https://github.com/mcpdev80/baseharbor/pull/1883 (ready, non-draft). Fix: ambient-resolved service-environment entries no longer persist in the on-disk Quadlet {service}.env file; they project as valueless Environment=KEY unit lines (podman resolves from the systemd unit environment; verified via quadlet generator dryrun + `podman run --env`). Guard tests: TestRenderComposeProjectQuadletsKeepsAmbientSecretOutOfEnvFile, TestComposeEnvSequenceFormKeepsAmbientReference (package auto-discovery; sources map to atomic/podman/lifecycle BASE rows, no catalog change).
- Test -> check -> trigger: podman package unit tests -> PR · Validation · runtime-provider-package-tests + Go unit shards -> draft/ready PR + pushes -> run 46026622055 SUCCESS (draft-routing witness), 46027591218 + 46029743268 (full selected, same exact head, second via authorized close+reopen) green on ALL unit/contract/validation gates; both fail ONLY the native podman lifecycle gate.
- Known external blocker for the native gate: identical failure signature in the demo-fixture candidate-consent recording step (Error: record deployment before mutation: ... --confirm-candidate); this lane's diff is confined to internal/providers/runtime/podman (zero overlap with cmd/baha consent code). Open PR #1884 (card 0428-292, head 734707abf4) is the consent-path fix. Plan: after #1884 merges, merge origin/develop into the lane branch and rerun the pair on the new exact head.
- Evidence: evidence/2026-11-27/0428-316/akte.md (full run witnesses, failure triage, runtime-semantics probes, path-hygiene note).

- Current state, branch, PR and evidence links. Newest first.

run-zeugen: 46027591218 + 46029743268 (same-head pair) scheitern identisch am native atomic/podman/lifecycle gate (consent-recording, #1884); alle unit/validation gates gruen auf exact head 66ed368034; Preedenz: rotes Pflicht-Gate = wait mit run-zeugen

## Historical evidence disposition — 2026-11-30

Historical evidence [Plan PR #272](https://github.com/mcpdev80/baseharbor-plan/pull/272) was independently reviewed and merged as `afe4e074041c75ae404da0c1c35fb69a9db99704`; its Plan validation passed. It records the earlier failure on product PR #1883 and the #1884 dependency; it does not qualify or merge the product change. Keep the product card open until its own acceptance is met.
