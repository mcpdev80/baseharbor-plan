---
id: t-20261116-r28-bug-failed-apply-destroy
card_number: 0428-286
card_short_title: Recover failed apply destroy
type: bug
areas: [deployment]
release: v0.4.28
version: ""
parent: v0.4.28
owner: Quality (independent review after 0428-422)
kanban_status: blocked
kanban_lane: blocked
kanban_summary: "Recover failed baha app destroy without creating new runtime state. Existing PR #1929 is blocked by its exact Native gate plan…"
kanban_title: 0428-286 · Recover failed apply destroy
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1929"]
sources: []
blocker: "PR #1929 cannot be qualified because run 46697287939 failed the shared Native gate plan and selected-check summary; 0428-422 owns the integration-SHA binding and executable lifecycle-route correction."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46697287939"]
active_pr: 1929
head_sha: f748037466ea0f98b0c60cafe085aacfc67f32f3
blocked_by: [t-20261202-r28-ci-pr-integration-binding]
---

- [ ] t-20261116-r28-bug-failed-apply-destroy · Recover failed apply destroy #task #release/v0-4-28 #status/blocked #view/blocked #area/deployment #kind/bug
    <!-- generated:card -->
    **Owner:** Quality (independent review after 0428-422) · **Priority:** critical  
    **PR:** [baseharbor#1929](https://github.com/mcpdev80/baseharbor/pull/1929)  
    **Blocker:** PR \#1929 cannot be qualified because run 46697287939 failed the shared Native gate plan and selected-check summary; 0428-422 owns the integration-SHA binding and executable lifecycle-route correction.  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46697287939)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Blocker follow-ups:** [t-20261202-r28-ci-pr-integration-binding](t-20261202-r28-ci-pr-integration-binding.md)  
**Owner:** Quality (independent review after 0428-422)  
**Priority:** critical  
**PRs:** [baseharbor#1929](https://github.com/mcpdev80/baseharbor/pull/1929)  
**Source:** 
<!-- /generated:links -->

## Goal

Recover failed `baha app destroy` without creating new runtime state. Existing PR #1929 is blocked by its exact Native gate plan and Selected Checks failures at head `f748037466ea0f98b0c60cafe085aacfc67f32f3`; wait for shared Owner correction 0428-422, then sync and qualify the exact new head before independent review.

A failed `baha app apply` may register a DEGRADED deployment without a materialized application runtime; `baha app destroy --yes` then fails `retained provider ownership could not be verified through its canonical deployment and native renderer`. `baha app list` reports DEGRADED while `baha app status` reports NOT APPLIED.

## Reproduction (2026-11-16 J-Commerce live test)

Run `baha app init` in J-Commerce, select SQL/cache/queue/metrics, confirm candidate, allow preflight to reject privileged `cadvisor` and docker.sock-mounted `floci`, then run `baha app destroy --yes`. A deployment record persists although no app runtime exists.

## Acceptance

- Destroy safely reconciles partial provider registration and removes verified exclusively app-owned records/resources. Shared/foreign/ambiguous resources remain protected and are reported. A second destroy is idempotent; app list no longer contains the failed app. Regression reproduces exact ownership error on baseline and passes on fix. Link historical v0.4.27 `t-20261104-r27-destroy-after-aborted-apply` but do not reopen that accepted card.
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

## Dependencies and file ownership

- Coordinate shared CLI, wizard, lifecycle and provider files with existing v0.4.28 CLI redesign owners; no competing writes or blanket permissions.
- Historical related accepted card: `t-20261104-r27-destroy-after-aborted-apply` (different abort state; do not duplicate or reopen).

## Handoff

- Follow-up tracked: #1834 CLOSED_UNMERGED (in-branch catalog edit violated trusted-base rule); work continues on #1835 (fresh branch, no scripts delta) - see installation-reset card prs link.


- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.

- Rows-PR #1836 MERGED (9d7e22902) - trusted-base unblock for all catalog-blocked candidates.

2026-12-01 Luna-PO-Entscheidung: Historischer Ghost-Claim/Reaktivierungsvorbehalt nach direkter Owner-Vorgabe zur Belegung freier Ready-Arbeit aufgehoben. Neue Lane w528-0428-286-applydest. PR #1834 bleibt geschlossen/unmerged und wird nicht wiederverwendet; Arbeit startet auf frischem isoliertem Branch.

2026-12-01 Luna-PO-Korrektur: Der historische Handoff-Verweis auf #1835 ist überholt. #1834 bleibt CLOSED_UNMERGED; weder Alt-PR noch Alt-Branch werden fortgeführt. w528 implementiert auf dem frischen Branch aus der Mission.

Flash verifizierte w528 END_DONE und Branch lane-0428-286-recovery-w528. PR #1929 ist OPEN am exakten Head f748037466ea0f98b0c60cafe085aacfc67f32f3; Hosted Run 46697287939 ist FAILURE. Die separate read-only Diagnose 0428-383 auf demselben Head ordnet den Native-gate-plan/Selected-Checks-Fehler als inherited ein und lässt CI-Host-Artefakte UNKNOWN. Keine Acceptance/Merge; Kandidat bleibt review, Requalifikation nach Klärung des CI-Host-Blockers.
