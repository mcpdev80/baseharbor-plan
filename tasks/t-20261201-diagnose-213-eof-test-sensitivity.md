---
id: t-20261201-diagnose-213-eof-test-sensitivity
card_number: "0428-366"
card_short_title: "prove trust EOF test"
type: task
areas: [cli]
release: v0.4.28
version: ""
parent: ""
owner: "Luna (Owner decision)"
kanban_status: blocked
kanban_lane: blocked
kanban_summary: Satisfy the explicit failing-before criterion for the three prompt-path tests named by 0428-213 by proving in Hosted CI that…
kanban_title: 0428-366 · prove trust EOF test
priority: "high"
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1920]
sources: []
blocker: "Run 46546104957 failed before the cli-0 shard because cmd/baha/trust.go is uncatalogued; job 142297214575 was skipped and no target tests ran. Required hosted fail-before evidence remains absent. Owner decision needed on the source-catalog/trigger route or an explicit acceptance change; no waiver or merge."
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-366-mutation-run.md"]
---

- [ ] t-20261201-diagnose-213-eof-test-sensitivity · CLI: prove trust EOF test sensitivity #task #release/v0-4-28 #status/blocked #view/blocked #area/cli #kind/task
    <!-- generated:card -->
    **Owner:** Luna (Owner decision) · **Priority:** high  
    **PR:** [baseharbor#1920](https://github.com/mcpdev80/baseharbor/pull/1920)  
    **Blocker:** Run 46546104957 failed before the cli-0 shard because cmd/baha/trust.go is uncatalogued; job 142297214575 was skipped and no target tests ran. Required hosted fail-before evidence remains absent. Owner decision needed on the source-catalog…  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-366-mutation-run.md)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** blocked  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Luna (Owner decision)  
**Priority:** high  
**PRs:** [baseharbor#1920](https://github.com/mcpdev80/baseharbor/pull/1920)  
**Source:** 
<!-- /generated:links -->

## Goal

Satisfy the explicit failing-before criterion for the three prompt-path tests named by 0428-213 by proving in Hosted CI that they fail when the interactive EOF guard is broken. This is a separate, evidence-only mutation candidate; PR #1920 and its source remain unchanged. The additional JSON-mode EOF test in #1920 is outside 0428-213 acceptance and is explicitly not covered by this one-shard proof.


## Scope

- In scope: one temporary mutation to `cmd/baha/trust.go` on a unique evidence-only branch based on candidate `0cf0e3aaf3a88b249532c71b680340b523711085`; break only the interactive EOF guard so `TestTrustUninstallPromptEOFRejects`, `TestTrustUninstallPromptUnterminatedAffirmativeEOFRejects`, and `TestTrustUninstallPromptEOFAbortsCleanly` fail. Route these three named tests through exactly one existing Hosted CLI shard. Exclude `TestTrustStatusUninstallJSONModeEOFRequiresApproval`, which routes to cli-2 and is not one of the 0428-213 prompt-path acceptance tests. Use an existing supported PR/CI route to execute that shard and observe it to terminal.
- Out of scope: any change to PR #1920, other source/test/workflow/catalog files, local test execution, broad/full CI matrix, new CI infrastructure, merge, or product acceptance. Do not reuse/overwrite a branch. Close the temporary PR after the run is recorded, without merge.
- Execution: temporary mutation in a separately isolated branch only; no candidate/product branch edits.

## Acceptance

- Before dispatch, prove from the existing shard planner that cli-0 owns all three named 0428-213 prompt-path tests; record the separate cli-2 route for the excluded JSON-mode test.
- The Hosted run is tied to the exact temporary mutation SHA; its terminal job log names the targeted test and shows the expected failure caused by the broken EOF guard, with no unrelated failure used as proof.
- Record run ID, exact SHA, selected shard, named test(s), failure lines, trigger and PR link.
- Confirm PR #1920 remains unchanged at `0cf0e3aaf3a88b249532c71b680340b523711085`; close the temporary PR without merging after evidence is captured.
- If all three prompt-path tests do not route to cli-0 in the refreshed planner, stop and report; do not broaden to a second shard, full CI, or workflow edits.
- Save the evidence at `evidence/2026-12-01/0428-366-mutation-run.md` in baseharbor-plan.

## Required checks

- One narrowly selected Hosted CLI shard only, after proving test-to-shard routing from current trusted code.
- No local tests, no broad matrix, no changes to CI selectors or workflows, no rerun of already-green PR #1920 checks. The intentionally failed mutation run is supplemental evidence only and cannot qualify or fail PR #1920.


## Dependencies and file ownership

- Owned file: `cmd/baha/trust.go`, only on a temporary evidence-only branch/PR; never modify PR #1920.
- Evidence output: one report at `evidence/2026-12-01/0428-366-mutation-run.md` in baseharbor-plan.
- Shared files: none; this card provides a proof artifact for [0428-213](t-20261121-trust-uninstall-false-green.md) and must not alter that candidate.


## Handoff

- **Luna-authorized bounded exception:** one non-mergeable temporary mutation branch/PR and one existing Hosted CLI shard to create the requested fail-before witness. This is necessary evidence for 0428-213 acceptance, not permission to change candidate #1920 or CI policy.
- Dispatch only after publication and a unique verified claim; hold until a worker seat is genuinely free. No merge or acceptance.



## Luna-Disposition nach Handoff 1256 — 2026-12-01

Die gemessene Shard-Zuordnung zeigt die drei von 0428-213 ausdrücklich genannten Prompt-Tests gemeinsam auf `cli-0`; `TestTrustStatusUninstallJSONModeEOFRequiresApproval` liegt separat auf `cli-2` und gehört nicht zur Prompt-Pfad-Abnahme der Karte 0428-213. Entscheidung: Option A. Der eine Hosted-Proof beschränkt sich transparent auf die drei Prompt-Tests und beansprucht keine JSON-Mode-Abdeckung. Keine Zwei-Shard-Ausnahme und keine CI-Ausweitung.


## Luna-Disposition nach Handoff 1328 — 2026-12-01

Der Hosted-Mutationslauf `46546104957` scheiterte am Trusted-Plan-Katalogtor; Job `142297214575` für `cli-0` wurde übersprungen. Es gibt keinen Hosted-FAIL-Nachweis für die Zieltests. Die bereits dokumentierte Kartenakzeptanz verlangt diesen Nachweis, daher wird sie nicht auf Basis einer Inferenz geändert oder abgenommen. Eine Wiederholung braucht eine explizite Owner-Entscheidung zur katalogisierten Quelle `source.cmd_baha_trust_go` und zu den dadurch erforderlichen Gates; bis dahin bleibt die Karte blocked. #1920 und sein Kandidaten-Head bleiben unverändert.
