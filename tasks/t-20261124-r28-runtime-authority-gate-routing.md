---
id: t-20261124-r28-runtime-authority-gate-routing
card_number: 0428-272
card_short_title: authority seam no runtime gate
type: task
areas: [ci, testing, security]
release: v0.4.28
version: ""
parent: v0.4.28
owner: luna-quality
kanban_status: review
kanban_lane: review
kanban_summary: A PR that changes the local-runtime / trusted-authority seam is qualified by at least one native runtime gate (Docker and…
kanban_title: 0428-272 · authority seam no runtime gate
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1936"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1936", "https://github.com/mcpdev80/baseharbor/actions/runs/46910391649", "https://github.com/mcpdev80/baseharbor/actions/runs/46919012008"]
active_pr: 1936
head_sha: 2b8b0ac9850118490eb92841d8cea4dd8a8a5064
kanban_scope: [scripts/test_pr_gate_plan.py]
kanban_acceptance: [Correct test_same_basename_outside_operatorauth_is_not_the_seam in scripts/test_pr_gate_plan.py to assert an empty intersection with the Docker and Podman lifecycle gate IDs., "Retain the resolved metrics-only negative case, positive operatorauth lifecycle pair and ordinary Go fallback assertions.", "Continue only PR #1936 from the published exact head. Recheck the live head before editing and before updating the existing branch. If it moved, report the exact new head and stop for reassignment.", Use the existing affected planner test route and await ordinary selected PR checks after a forward-only candidate update. Manual dispatch and wide gate runs are outside this task. Independent exact-head review is required before integration.]
codeman_claim: 61542de3-efb6-44f6-a5e8-ab7654bae22f
merge_heads: ["mcpdev80/baseharbor#1936@2b8b0ac9850118490eb92841d8cea4dd8a8a5064"]
---

- [ ] t-20261124-r28-runtime-authority-gate-routing · PR-Gate-Plan routes the runtime-authority seam to package checks only, so a fail-open regression there is never qualified by a native runtime gate. #task #release/v0-4-28 #status/review #view/review #area/ci #area/security #area/testing #kind/task
    <!-- generated:card -->
    **Owner:** luna-quality · **Priority:** normal  
    **PR:** [baseharbor#1936](https://github.com/mcpdev80/baseharbor/pull/1936)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1936), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46910391649), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46919012008)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** review  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** luna-quality  
**Priority:** normal  
**PRs:** [baseharbor#1936](https://github.com/mcpdev80/baseharbor/pull/1936)  
**Source:** 
<!-- /generated:links -->

## Goal

A PR that changes the local-runtime / trusted-authority seam is qualified by at least one native runtime gate (Docker and rootless Podman) in addition to its package checks. Witnessed on develop 3ebfb90d (bughunt-hv26 F5):

- `scripts/pr-gate-plan.py:1643-1647`: any path in `OPERATORAUTH_POLICY_FILES` (declared at `scripts/pr-gate-plan.py:85-92`, which includes `internal/operatorauth/config.go`, `internal/operatorauth/local_runtime.go` and their tests) resolves to `area = 'operatorauth-explicit-policy'` and calls `require(AUTHORITY_PACKAGE_CHECKS + CODE_CHECKS)` only.
- Consequence: no `atomic/{docker,podman}/<gate>` is added, so `scripts/pr-selected-runtime-matrix.py` reports `runtime_required=false` and the `pr_candidate` job that builds `baha-ci-operator-testonly` (`ci.yml:1141-1153`) is never dispatched for such a PR.
- The engine-owner plus grant boundary the seam depends on lives in `cmd/baha/local_workload_authority.go:49-157`; a fail-open regression there passes CI on unit coverage alone with no native acceptance.

## Scope

- In scope: the routing decision in `scripts/pr-gate-plan.py` (extend the operatorauth branch so it also requires a bounded native runtime gate, or move `internal/operatorauth/local_runtime.go` into the rule that already escalates), plus the registration that keeps the gate map self-consistent.
- Out of scope: changing product code, inventing a new gate, adding a CI framework, or editing `.github/workflows/**` beyond what the existing PR-gate jobs already consume.

## Acceptance

1. For a trusted-catalog-covered change to `internal/operatorauth/authorization.go`, the final planner output (after catalog overlay) includes both `atomic/docker/lifecycle` and `atomic/podman/lifecycle`.
2. A catalog-resolved unrelated path, using the existing `internal/metrics/perses_dashboards.go` mapping as the negative case, remains `resolved` and does not acquire either authority lifecycle gate; its own observability gates may remain selected. An unresolved fixture is not valid negative evidence.
3. Regression tests in this PR assert both final routes and run in the existing planner validation job. Record test -> job -> trigger -> exact-head result and run URL (AGENTS 5.3).

## Dependencies and file ownership

- Owned files or areas: `scripts/pr-gate-plan.py`, `scripts/test_pr_gate_plan.py` (this correction only). Do not edit `scripts/pr-gate-coverage.json` or workflow files; enforce the required route in the final planner result after catalog overlay. Report any necessary additional write-set to Luna first.
- Shared files: `.github/workflows/ci.yml` only if a dispatch wiring change is unavoidable — that file is Owner scope and must be reported as a finding with file:line, not edited by a lane.

## Handoff

- OWNER SCOPE: `scripts/pr-gate-plan.py` is the trusted gate planner (Owner-adjacent per the H-V26 dossier note, and a `scripts/**` routing change binds later PRs under CI policy). The Owner implements; this card documents the need with file:line.
- Pairs with [0428-270](t-20261124-r28-trusted-local-failopen-seam-dead.md), which fixes the seam itself: neither card substitutes for the other, and 0428-270's regression is only as strong as the gate that actually executes it.
- Source: bughunt-hv26 F5 dossier `evidence/r28-welle6-2026-11-24/bughunt-hv26-candidate-consent-gate/round-1.md` (develop 3ebfb90d).

## Handoff to Codeman (2026-11-29)

LobeHub BHR-7 is paused. Existing workspace: /home/marcel/lobehub-work/agents/flash-worker-1/core on baha-runner-docker; branch lane-0428-272-authority-gate. Before dispatch inspect branch, dirty changes, current develop, and task instructions. This overlaps planner files with 0428-278; avoid concurrent writes. Data-capabilities routing policy must be checked against the task and repository rules before implementation. No product PR is recorded.

2026-12-02 Flash dispatch-Runde 2984: Live-Lane w614-0428-272-272gateplanroute arbeitet bereits am neuen Kandidaten von develop; Write-Set scripts/pr-gate-plan.py plus Planner-Tests. Mission verlangt Abort/STOP bei Konflikt mit offenem #1901; keine parallele Aenderung desselben Planner-Skripts.

2026-12-02 Luna disposition after independent Codex BLOCK at exact head 89917d15aaf881b0225739060258813a0e4fd8f3: w614 is released; return card to planned and resume the same PR #1936 on a fresh isolated worker lane. Fix both review findings only: route authorization.go to Docker and rootless Podman lifecycle gates; add metrics-only negative planner regression. Local LLM worker implements; no Codex implementation session. Preserve no-merge/no-accept until independent review and exact-head Hosted checks pass.

## Independent review handoff — 2026-12-02

Codex returned BLOCK on PR #1936 at `89917d15aaf881b0225739060258813a0e4fd8f3`; no merge occurred. Finding 1: `internal/operatorauth/authorization.go` is absent from `OPERATORAUTH_POLICY_FILES`, so it does not select both `atomic/docker/lifecycle` and `atomic/podman/lifecycle`. Finding 2: add the metrics-only negative case asserting `selected_gates == []`. Existing hosted Run 46864149317 is green but does not close either gap. Correction must stay on PR #1936, use a fresh isolated worker lane and these two exact files, then run Hosted checks on the new exact head to terminal. Independent review and all required gates remain mandatory.


## PO disposition — independent re-review round 2 (2026-12-02)

Independent Codex re-review of PR #1936 at exact head `d1060938e65625ab64b25c74643608c3e2ba3a9d` returned **BLOCK**; PR remains OPEN and unmerged. Run `46874978268` is green on that SHA, including `PR Selected Checks`, `PR · Native gate plan`, `PR · Candidate-added checks`, and `PR · Focused Python`, but does not close the findings. The trusted coverage catalog overrides the intermediate planner route: the actual `authorization.go` input resolves only to Docker `data-capabilities` and omits the required Podman route. The metrics-only regression fixture is uncataloged/unresolved and returns an empty gate list even on the pre-fix planner, so it does not prove a resolved no-gate route.

PO decision: use the scope-preserving correction on the same PR. Keep `scripts/pr-gate-coverage.json` out of this card because it is a shared write-set with other open catalog work. Make the final planner result retain both required lifecycle gates after catalog overlay, and replace the negative fixture with a catalog-resolved unrelated source path that asserts the authority lifecycle gates are absent. This correction stays in `scripts/pr-gate-plan.py` and `scripts/test_pr_gate_plan.py`.

The card is planned and unassigned for correction. After correction, run required Hosted checks at the exact new head to terminal and obtain a fresh independent review. No approval or merge is authorized by this disposition.


## Process contamination record — V2 3262 (2026-12-02)

Flash reported w624 working in the shared product checkout `/home/marcel/dev/baseharbor-ecosystem/baseharbor` on branch `_w624-catalogfix`, HEAD `d1060938e`, with uncommitted changes to the task-owned `scripts/pr-gate-plan.py` and `scripts/test_pr_gate_plan.py`. The complete observed delta was preserved at `coordinator/evidence/handoff-2026-12-02/w624-shared-checkpoint-delta/w624-diff.patch` before relocation. This violates the isolated-worktree requirement. Keep the published w624 claim and task scope; no reset, restore, stash, or overwrite of the shared checkout until Flash verifies the preserved patch against the exact two-file diff and confirms the fresh isolated worktree. No push or CI from the relocation. Untracked `workers/` and `worktrees/` remain untouched.


## Contamination follow-up — V2 3263 (2026-12-02)

Flash verified the 4,621-byte patch was carried into isolated `/home/marcel/dev/baseharbor-ecosystem/workers/w624-0428-272-catalogfix-fix` at base `d1060938e65625ab64b25c74643608c3e2ba3a9d`; the shared `/home/marcel/dev/baseharbor-ecosystem/baseharbor` checkout has no modified tracked files. The 51,512 untracked files across preserved `lane-*`, `workers/`, and `worktrees/` were inventoried and left in place. Direct read-only inspection confirms the isolated worktree currently has the two intended modified files but reports detached `HEAD`; before commit, verify or establish the correct task branch in that isolated tree and preserve its diff. No push/CI until the task contract and lane identity are confirmed. No `/tmp/opencode` or foreign worktree cleanup is authorized from this incident; report only lane-owned paths if a bounded cleanup becomes necessary.

## PO-Nachtrag nach 3303 — Planner-Regression im Kandidatenlauf

Der terminale Run `46899020963` auf PR #1918 Head `77095487e6b173c776e2f77a3747a553bd16da4b` meldet `PR · Validation · pr-planner-tests`, Job `143523326213`, FAILURE: `test_unowned_ordinary_go_product_source_uses_affected_package_checks` erwartet `cmd/baha/app_remote_lifecycle.go` in `trusted_package_fallback_sources`, erhielt aber `[]`. Die Dateien `scripts/pr-gate-plan.py` und `scripts/test_pr_gate_plan.py` sind bereits exklusiv 0428-272 / PR #1936 w624 zugewiesen. PO dispositioniert dies als in-scope Triage im existierenden #1936-Write-Set; keine zweite Lane und keine Scope-Erweiterung. Der Owner soll feststellen, ob der Pfad nach trusted-catalog-Overlay tatsächlich unowned ist oder die Fixture durch neu klassifizierten Pfad stale wurde; weder Assertion noch Coverage-Regel pauschal abschwächen. Kein Acceptance von 0428-272 bis der zutreffende Planner-Test auf dem exakten neuen Head grün ist. 0428-351 bleibt getrennt wegen seines Owner-only `.github/**`-Blockers.

## PO-Klarstellung nach 3305 — Planner-/Coverage-Failure

Die PR-Validation `pr-planner-tests` Job `143523326213` im terminalen Run `46899020963` auf Head `77095487e6b173c776e2f77a3747a553bd16da4b` erwartet für `cmd/baha/app_remote_lifecycle.go` den ordinary-Go package fallback, erhält aber `[]`; der Planner-Aggregator ist deswegen ebenfalls rot. w624/0428-272 triagiert dies ausschließlich innerhalb seines aktiven `scripts/pr-gate-plan.py`/`scripts/test_pr_gate_plan.py` Write-Sets: korrekte Planner-Klassifikation erhalten, keine Assertion/Abdeckung pauschal abschwächen. Ergibt die Diagnose, dass ein neuer `scripts/pr-gate-coverage.json`-Row erforderlich wäre, dort stoppen und genaue Quelle/fehlende Zuordnung an Luna melden; keine Änderung an reservierten/unrelated Catalog-Rows und kein zusätzlicher Worker. 0428-351 bleibt in seinem eigenen Scope/Blocker.

## PO-Nachtrag nach 3321 — wiederholter Planner-Fehler

Run `46902167319`, Head `7e6060ec2cb745f376c15371c1a5755ea1c480b4`, wiederholt denselben Fehler in `pr-planner-tests` Job `143534618269`: `test_unowned_ordinary_go_product_source_uses_affected_package_checks` erwartet Fallback für `cmd/baha/app_remote_lifecycle.go`, erhält aber `[]`. 0428-272/w624 soll die Ursache im bestehenden Planner-/Test-Write-Set nachweisen; eine Catalog-Row-Änderung bleibt ausdrücklich außerhalb dieses Scopes und braucht eigene PO-Disposition. Zusätzlich scheitern in demselben PR-1918-Lauf die ausgewählten Docker runtime Jobs `143535716025`, `143535716045` und `143535716360`; Ursache nicht aus dem Planner-Fehler ableiten. Flash soll die exakten Fehlerzeilen/Artefakte dem jeweiligen bestehenden Owner zuordnen, bevor weitere Claims/Slices entstehen. Kein Acceptance auf Basis der grünen Candidate-added Checks.

## PO-Evidence-Update — 2026-12-02

PR #1936 is open at exact head `3a4dbe0b6cc07a0545839b00d405d7b6787aca44`; Hosted Run `46910391649` completed successfully for `PR Selected Checks`, `PR · Native gate plan`, `PR · Candidate-added checks`, `PR · Validation · pr-planner-tests`, `PR · Focused Python`, `PR · Validation · ci-executor-tests`, and `PR · Validation · receipt-execution-tests`. The active card remains unaccepted pending the two independent Codex decisions and the worker's terminal handoff.

## PO disposition after independent Codex review round 3 — 2026-12-02

Codex returned `CODEX-BLOCK` at unchanged PR #1936 head `3a4dbe0b6cc07a0545839b00d405d7b6787aca44`; report: `coordinator/evidence/handoff-2026-12-02/0428-272-codex-review-1936-round3.md`. B1 and B2 pass, but the new retention guard at `scripts/pr-gate-plan.py:2236-2238` matches seam files by basename and unions all trusted package fallback paths into the seam set. This can classify an unrelated same-basename path as a seam and replace catalog selection. Keep the existing 0428-272 owner, status, and two-file write set active. Correct the match to qualified operatorauth paths (or prove each fallback belongs to the exact seam) and add a negative same-basename path outside `internal/operatorauth` regression in `scripts/test_pr_gate_plan.py`. Preserve the positive B1 lifecycle pair, resolved B2 metrics negative case, and the ordinary Go fallback assertion. Re-run the required Hosted checks at the exact corrected head and obtain a fresh independent review; no merge or acceptance before both.


## Handoff nach Run 46919012008 / Auto-Finish 3408 — 2026-12-02

PR #1936 ist OPEN und CLEAN auf `d20bb0fcab6510c752d9e418ec1e27d3192dd634`; der Kandidat ändert weiterhin ausschließlich `scripts/pr-gate-plan.py` und `scripts/test_pr_gate_plan.py`. Hosted Run 46919012008 ist am identischen Head terminal SUCCESS: `PR · Trusted Plan`, `PR · Native gate plan`, `PR · Candidate-added checks`, `PR · Validation · pr-planner-tests`, `PR · Validation · ci-executor-tests` und `PR Selected Checks` erfolgreich. Auto-Finish hat die Implementierungslane w624 freigegeben. Unabhängige Codex-Runde 4 prüft den exakten Head read-only in Session `codex-r1936d`, Mission `coordinator/missions/codex-r1936d-272review4.txt`; deshalb bleibt die Karte `active` und der Live-Owner ist auf den Reviewer gesetzt. Kein Merge oder Acceptance vor Review-Urteil.


## PO-Disposition nach CODEX-BLOCK Runde 4 — 2026-12-02

Der exakte Kandidat `d20bb0fcab6510c752d9e418ec1e27d3192dd634` ist unverändert geprüft. Befund 1 blockiert Acceptance 2: `test_same_basename_outside_operatorauth_is_not_the_seam` verwendet `assertNotEqual` gegen exakt das Gate-Paar; dadurch kann ein einzelnes Seam-Lifecycle-Gate bestehen bleiben. Korrektur im bestehenden Testfile: die Schnittmenge der ausgewählten Gates mit `{atomic/docker/lifecycle, atomic/podman/lifecycle}` muss leer sein; den separaten metrics-only Negativfall weiterhin als `resolved` mit exakt leerer `selected_gates` prüfen. Positiver Operatorauth-Fall muss nach Overlay beide Lifecycle-Gates behalten; ordinary-Go-Fallback-Assertions unverändert lassen. Write-Set bleibt `scripts/pr-gate-plan.py` und `scripts/test_pr_gate_plan.py`; Run 46919012008 ist nur Evidence für den alten Head und qualifiziert keine Korrektur.

Codex-Reviewer `codex-r1936d` hat sein Urteil persistiert und ist freigegeben; der Worker w624 ist ebenfalls freigegeben. Der alte Owner ist entfernt. Wegen der ausdrücklichen PO-Vorgabe werden bis zu einem gemeinsamen Plan-Publish mit sieben geprüften ELIGIBLE keine weiteren Karten in Ready entlassen: derzeit zählen 0428-221 und 0428-326, diese Korrekturrunde 0428-272 sowie vier neue unabhängige Karten. 0428-422 bleibt unveröffentlicht. Danach erfolgt die Besetzung ausschließlich über Auto-Dispatch; kein manuelles GO und keine CI-Ausführung in dieser Disposition.

## Ready correction — 2026-12-02

The current Codeman policy admits an independently executable card as soon as a suitable slot is free. The earlier batch threshold of seven served the retired reserve policy and does not apply to this correction. The round-four independent review is binding. Correct only the negative assertion in the existing test file on the exact current PR #1936 head. Keep the planner behavior, prior evidence and other assertions. The previously selected pull-request run 46919012008 executed the affected validation jobs and skipped 23 other jobs; its green result belongs to the old head. Use the existing normal selected PR path for the new head without a manual workflow dispatch. Require fresh exact-head checks and independent review before integration.
