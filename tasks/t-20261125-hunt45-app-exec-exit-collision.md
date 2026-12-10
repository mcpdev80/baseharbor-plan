---
id: t-20261125-hunt45-app-exec-exit-collision
card_number: 0428-322
card_short_title: decide app exec exit-status
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Decide and enforce the baha app exec exit-status passthrough contract so a child process exit code is not confusable with baha's…"
kanban_title: 0428-322 · decide app exec exit-status
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1906"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46310802994", "https://github.com/mcpdev80/baseharbor/actions/runs/46321310200", "https://github.com/mcpdev80/baseharbor/actions/runs/46512207915", "https://github.com/mcpdev80/baseharbor/actions/runs/46520770770", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-322-run-46512207915.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-322-codex-verdict-r2.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-welle6-2026-11-30/0428-322-codex-final/luna-evidence-output-disposition.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46751579236", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-322-review-1930-r1.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46832869549", "https://github.com/mcpdev80/baseharbor/actions/runs/46832989294", "https://github.com/mcpdev80/baseharbor/actions/runs/46843408302"]
kanban_scope: [cmd/baha/app_exec.go, cmd/baha/app_interact_test.go, docs/cli/applications.md, docs/de/cli/applications.md, docs/reference/cli.md, docs/de/reference/cli.md, scripts/pr-go-unit-shard.py, scripts/test_pr_go_unit_shard.py]
kanban_acceptance: ["Preserve the child exit status, including 1 and 2, and distinguish command invocation failures through their diagnostics.", "Keep the English and German command contract aligned, including the distinction between an invocation error and a child failure.", "Prove TestGuidedExecExit2Passthrough through the existing CLI shard and record all required checks on the exact integrated head."]
merge_heads: ["mcpdev80/baseharbor#1906@0726a40cae8b6a7dfeb14c46fff81781b3244d28"]
---

- [x] t-20261125-hunt45-app-exec-exit-collision · CLI: decide app exec exit-status passthrough collision with reserved codes #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1906](https://github.com/mcpdev80/baseharbor/pull/1906)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46310802994), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46321310200), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46512207915), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46520770770), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-322-run-46512207915.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-322-codex-verdict-r2.md), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-welle6-2026-11-30/0428-322-codex-final/luna-evidence-output-disposition.md), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46751579236), [proof 9](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-02/0428-322-review-1930-r1.md), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/46832869549), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/46832989294), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/46843408302)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1906](https://github.com/mcpdev80/baseharbor/pull/1906)  
**Source:** 
<!-- /generated:links -->

## Goal

Decide and enforce the `baha app exec` exit-status passthrough contract so a child process exit code is not confusable with baha's reserved exit codes 1 and 2 from the process status alone. Hunt H-V45 F3.

## Scope

- In scope: cmd/baha/app_exec.go (preserveWorkloadExitStatus, cli.WithExitCode site), internal/cli/cli.go ExitCode interaction, docs/reference/cli.md app exec section (owned jointly with 0428-321 - coordinate the same docs file, 0428-321 adds the taxonomy section this card extends), and the same-PR English/German application pages `docs/cli/applications.md` and `docs/de/cli/applications.md` for consistent user-facing wording, a regression case for a child exiting 2.
- Out of scope: weakening the Presented double-render guard (F10 positive control holds); changing machine contract membership for app exec (docs/reference/cli-machine-coverage.md:27 keeps it excluded unless the decision says otherwise).

## Acceptance

- `baha app exec` passes through the child process exit code unchanged, including 1 and 2; CLI invocation failures remain separately described by their command context and diagnostics.
- Document this contract in `docs/reference/cli.md` and correct the comment that claims the child can never return a reserved usage code.
- Add a regression for a child returning exit code 2 and assert the exact passthrough result.
- Use the existing CLI Go test check; no new CI pipeline.


## Owner decision — 2026-11-25

The child process exit code is passed through unchanged. Exit values 1 and 2 may therefore also originate from the child; document that fact and keep BaseHarbor invocation failures distinguishable by their diagnostic/context rather than changing the child status.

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

- Owned files or areas: `docs/de/reference/cli.md` (strictly the German mirror of the canonical app-exec section). The product behavior, regression test, and English canonical section are carried by current PR #1933 (from the original PR #1930 candidate) and must not be rewritten in this correction. Do not modify bilingual application pages, scripts, or workflow files.
- Shared files: docs/reference/cli.md and docs/reference/errors.md are shared with the sibling H-V45 cards (0428-321/322/323) - coordinate to avoid overlapping rewrites.

## Handoff

- Cast from bug hunt H-V45 (Funde->Karte-Pflicht), intake akte evidence/r28-welle6-2026-11-27/bughunt-hv45-cli-errors/intake-1.md, anchor develop 2a141387dbbaf24f52501a0f66f1abf61cf8fcda (verified live at intake). Unassigned; no branch or PR yet.

## Handoff disposition — 2026-11-29\n\nFlash confirmed Lane was released with its worktree preserved at PR #1900 head `04808134dec277ed5130854444dace295d7e34da`; the Coordinator owns observation of Hosted run [46310802994](https://github.com/mcpdev80/baseharbor/actions/runs/46310802994). The run is still in progress, with both selected Docker and Podman `data-capabilities` gates running. The PR is behind current `develop`; do not accept or merge this head. After the run reaches terminal state, synchronize only by `git merge origin/develop` and a normal push, then qualify the new exact head and complete independent review.

## Terminal run and develop-sync disposition — 2026-11-29\n\nVerified directly: Hosted run [46310802994](https://github.com/mcpdev80/baseharbor/actions/runs/46310802994) completed SUCCESS on exact PR head `04808134dec277ed5130854444dace295d7e34da`. PR #1900 remains OPEN, base `develop`, and GitHub reports `mergeStateStatus=BEHIND`. Current develop is `5d7386ffed4531afe264a4195271cd19f9c5cb73`; compare `develop...04808134dec277ed5130854444dace295d7e34da` reports `diverged`, 11 commits ahead and 1 behind, with merge base `6944e8761af6f07b801f55e39bb9a5409226c10b`. The earlier Coordinator note reversed ahead/behind counts. Do not accept or merge this head. Next action: after a worker seat is available, assign the same card to a fresh lane for normal `git merge origin/develop`, resolve only in-scope conflicts, push normally, and qualify the resulting exact head with applicable Hosted checks and independent review. No new card is needed; this is synchronization of the existing 0428-322 candidate.

Same-card develop-sync round: PR #1900 is OPEN/BEHIND at 04808134de (11 ahead, 1 behind); Lane is reserved on the exact candidate for git merge origin/develop + normal push and new exact-head Hosted checks. Product changes remain blocked until Coordinator verifies this published owner claim and sends GO.

## Fresh develop candidate — 2026-11-30

Coordinator verified PR #1906 OPEN against develop at exact head c34ecc1ddc38569b513d3a95952b225930c3bb87 and Hosted run 46321310200 in progress on the same SHA. The worker handoff and session-only release are secured; Coordinator owns run observation. This is a review candidate only. Do not accept until the run is terminal, required evidence is reviewed, and independent review is complete. Historical PR #1900 and its worktrees remain preserved.

## Hosted qualification receipt — 2026-11-30

Run 46321310200 completed SUCCESS on exact PR head c34ecc1ddc38569b513d3a95952b225930c3bb87. PR Selected Checks (GitHub Actions integration 15368), PR Affected Go packages, cli-0 through cli-3, Docker and Podman data-capabilities, Trusted Plan, and applicable validation jobs passed; unrelated runtime/release jobs were skipped. PR #1906 remains OPEN against develop. GitHub currently reports no review decision and no latest reviews, so independent review is outstanding; no acceptance or merge.

## Independent review worker final review — 2026-11-30

review worker final review of PR #1906 at exact head `c34ecc1ddc38569b513d3a95952b225930c3bb87` returned **REQUEST-CHANGES**. Points 1, 3, 4 and 5 passed; acceptance point 2 (`TestGuidedExecExit2Passthrough`) is **UNVERIFIED / OPEN**. Both cli-2 log fetch attempts returned exit 0 with 0 bytes, and no test-list/Go-output artifact was available to the reviewer. The successful job status alone does not prove the exact test executed. See `evidence/r29-welle6-2026-11-30/0428-322-codex-final/verdict.md` and `luna-disposition.md`.

PR #1906 remains OPEN at this exact head. No acceptance or merge. Do not run local tests or rerun the unchanged Hosted job. Check only existing run artifacts/evidence for a test-specific record; if none exists, report an evidence-path QUESTION because CI workflow changes are Owner scope. A changed head requires new exact-head Hosted qualification and independent review.

## PO evidence-output correction — 2026-11-30

Coordinator authorizes a narrow, purpose-bound same-PR extension for #1906: `scripts/pr-go-unit-shard.py` plus focused tests in `scripts/test_pr_go_unit_shard.py` may emit deterministic per-test executed/pass/skip results from the existing Go JSON events. This is needed to prove acceptance point 2 for `TestGuidedExecExit2Passthrough`; it does not alter gate selection or shard routing. `.github/**`, workflow triggers, and unrelated CI behavior remain out of scope. The helper is not explicitly in the current Owner-reserved file set; see `evidence/r29-welle6-2026-11-30/0428-322-codex-final/luna-evidence-output-disposition.md` for the evidence basis and exact limits. The Owner reactivated regular coordination on 2026-11-30; this evidence-output correction may proceed after a fresh CLAIM_READY and published active claim. No local tests, unchanged reruns, acceptance, or merge.

Coordinator must obtain a fresh live CLAIM_READY before publishing active/GO. After implementation, required Hosted checks must run on the changed exact head and be observed to terminal by the worker; a fresh independent review is required. No local tests, unchanged reruns, acceptance, or merge.

## Independent comparison and existing test evidence — 2026-11-30

A separate read-only review session compared the complete diffs of #1900 (`04808134dec277ed5130854444dace295d7e34da`) and #1906 (`c34ecc1ddc38569b513d3a95952b225930c3bb87`). #1906 covers the card’s app-exec exit-2 contract, but #1900 additionally contains shell-specific help, shared-path tests and an explicit comparison with a plain usage error. Its hook documentation is additional scope. Preserve #1900 until those differences are deliberately dispositioned; the branches are not identical.

For #1906, Hosted [run 46321310200, cli-2 job 141529884347](https://github.com/mcpdev80/baseharbor/actions/runs/46321310200/job/141529884347) succeeded on synthetic merge `7421c999aca883bfce610587fada228c9547cb54` from head `c34ecc1ddc38569b513d3a95952b225930c3bb87` and base `5d7386ffed4531afe264a4195271cd19f9c5cb73`. The job log does not name `TestGuidedExecExit2Passthrough`. Independent review found that the trusted shard runner assigns that name to cli-2, fails on missing/incomplete selected tests, and that test and its real-shell helper contain no skip path; together these support an inference that it ran and passed. This is inferred from code and the successful job, not a direct named-test log or artifact. Both candidates now lag develop `939dc6a9c3e49a0530309facbd9360aff9e22ea1`; no merge or acceptance is implied. Respect the Owner’s small, affected-only CI constraint when arranging a current integration.


## Coordinator-Disposition zur Evidence-Ausgabe — 2026-11-30

Fresh CLAIM_READY für Lane ist geprüft: exakt PR #1906 Head `c34ecc1ddc38569b513d3a95952b225930c3bb87`, sauberer isolierter Branch/Worktree, Write-Set nur `scripts/pr-go-unit-shard.py` und `scripts/test_pr_go_unit_shard.py`. GO ist nach dieser aktiven Claim-Publikation zulässig. Die bereits genehmigte Ergänzung erzeugt deterministische per-Test executed/pass/skip-Werte aus vorhandenen Go-JSON-Events; keine Änderung an Gate-Selektion/Routing, kein `.github/**`, keine lokalen Tests oder unveränderten Reruns. Geänderte exakte Kandidaten-SHA benötigt vorgeschriebene Hosted Evidence und unabhängiges Review.


## Handoff receipt — 2026-11-30, Run 46512207915

the coordinator's report is verified against GitHub: PR #1906 is OPEN at exact head `a622c6673b360a4d0bb90c201429e229d8d91775`; run 46512207915 completed SUCCESS with PR Selected Checks, affected Go packages, cli shards, Docker/Podman data-capabilities and applicable validation jobs green. The worker lane is released. Evidence: [Hosted run receipt](../evidence/2026-11-30/0428-322-run-46512207915.md).

The worker also reports a local unittest invocation despite the task's Hosted-only test rule; recorded as a process deviation, not acceptance evidence. PR #1906 is currently BEHIND develop, and independent review remains outstanding. Move to `review`; do not accept or merge. Any develop integration or changed-head qualification requires the existing normal-merge and exact-head Hosted-CI rules.


## Coordinator disposition — Independent review r1, 2026-11-30

Independent review of PR #1906 at `a622c6673b360a4d0bb90c201429e229d8d91775` returned REQUEST-CHANGES. The sole finding is a contradiction in the English and German application documentation: after stating that child exit statuses 1/2 overlap BaseHarbor failure codes, each page says the child status “never collides.” Evidence: [Independent review r1](../evidence/2026-11-30/0428-322-codex-review-r1.md), lines 119-120 EN and 105-107 DE at the reviewed head.

Authorize one same-PR wording correction in `docs/cli/applications.md` and `docs/de/cli/applications.md`: state that numeric statuses can overlap, while BaseHarbor invocation failures are distinguished by command context and diagnostics. Do not change numeric exit behavior or unrelated wording. Then integrate current `origin/develop` with a normal merge; if a real conflict occurs, abort and stop for Coordinator. Push normally. The new exact head needs the applicable Hosted checks, with the run observed through terminal status, followed by independent review r2 (reuse `codex-1906-r1` where possible). No local tests, acceptance or merge. PR #1906 is currently BEHIND develop.


## Coordinator disposition — refreshed worker handoff, 2026-11-30

Worker Lane reports PR #1906 at `7765125bd` with the requested Docs-only correction and successful exact-head Hosted checks; its lane has been released. The available independent review r1 is REQUEST-CHANGES on the earlier head `a622c667`, while independent review r2 remains in progress. Keep this task in review under Coordinator handoff. No acceptance or merge until the exact current candidate receives independent review and all required evidence is complete.


## Coordinator disposition — independent review r2, 2026-11-30

Independent review r2 **APPROVE** at exact head `7765125bd2519106c3289a8500ab8e28308ff3d9`; the prior bilingual documentation finding is corrected and no new blocker was found. Hosted run 46520770770 and `PR Selected Checks` succeeded on that head, with Docker and rootless Podman data-capabilities also green. PR #1906 is a valid review candidate; keep this task in `review` because PR #1900 remains open/behind with non-identical extra scope and no merge has occurred. No acceptance/closure or merge is recorded. Full review evidence: [review worker r2 verdict](../evidence/2026-11-30/0428-322-codex-verdict-r2.md).


## Coordinator-Disposition nach 0428-364 — 2026-12-01

#1906 wird als Primärkandidat weitergeführt: es enthält den geforderten Exit-2-Regressionstest und die bilingualen Anwendungstexte; Run 46520770770 ist am Head `7765125bd2519106c3289a8500ab8e28308ff3d9` erfolgreich und review worker r2 hat genau diesen Head APPROVE erteilt. Die Diagnose bestätigt jedoch zwei offene Vertragslücken: der erforderliche Kommentar in `cmd/baha/app_exec.go` fehlt in #1906 und der vorgeschriebene Abschnitt in `docs/reference/cli.md` fehlt (beide Kandidaten änderten stattdessen `docs/cli/applications.md`). #1900 liefert nur den Kommentar als einzigartigen vertragsrelevanten Beitrag; seine übrigen Änderungen sind durch #1906 abgedeckt.

PO-Auftrag für diese Runde: #1906 auf demselben PR um genau den Kommentar und den kanonischen `app exec`-Abschnitt in `docs/reference/cli.md` ergänzen. Shared-doc-Koordination mit 0428-321 beachten, dessen Karte ist wartend und nicht aktiv; nur den `app exec`-Abschnitt ergänzen und fremde Abschnitte erhalten. Keine Änderung an Verhalten, Tests, Workflows oder Gate-Routing. Danach normalen Develop-Merge gemäß Karten-/Ketten-Gates, Hosted-CI am endgültigen exakten Head und frische unabhängige review worker-Review. #1900 offen halten, bis diese Änderungen in einem qualifizierten #1906-Kandidaten nachweisbar sind; danach als Duplikat dispositionieren. Kein Accept oder Merge in dieser Runde.

Read-only Entscheidungsbeleg: [0428-364 PR-Vergleich](../evidence/2026-12-01/0428-364-pr1900-diagnosis.md).


## Coordinator-Klarstellung zur aktuellen Korrekturrunde — 2026-12-01

Nach Live-Prüfung des PR-Diffs von #1906 am exakten Head `7765125bd2519106c3289a8500ab8e28308ff3d9` sind `cmd/baha/app_exec.go`, der Exit-2-Regressionstest und die EN/DE-Anwendungsseiten bereits enthalten. `docs/reference/cli.md` fehlt weiterhin. Coordinator meldet in Übergabe 2366, dass The lane freigegeben wurde; PR #1906 ist weiterhin OPEN auf diesem Head, und Run 46520770770 ist die vorhandene erfolgreiche Exakt-Head-Evidence. Der Kandidat enthält keinen neuen Lauf für die noch ausstehende Änderung.

Die Korrekturlane ist ausdrücklich autorisiert, auf PR #1930 genau diese vier nicht freigegebenen Pfade aus dem PR-Kandidaten zu entfernen/zurückzunehmen: `cmd/baha/app_init_detection.go`, `cmd/baha/app_init_selection.go`, `cmd/baha/app_init_runtime_permission_scope_test.go` und `evidence/2026-12-01/w542/PLAN-CHECKLIST.md`. Diese Arbeit nicht löschen; im bestehenden autorisierten 0428-291-Arbeitsstand/PR erhalten. Zusätzlich darf nur der kanonische `app exec`-Abschnitt in `docs/reference/cli.md` bearbeitet werden; den 0428-321-Taxonomieabschnitt erhalten. Coordinator prüft vor Dispatch Konflikte an `docs/reference/cli.md` und reserviert #1930. Danach neuen exakten Head mit den erforderlichen Hosted Checks und unabhängiger Review qualifizieren. Kein Accept oder Merge in dieser Runde.

- Owned files or areas: `cmd/baha/app_init_detection.go`, `cmd/baha/app_init_selection.go`, `cmd/baha/app_init_runtime_permission_scope_test.go`, `evidence/2026-12-01/w542/PLAN-CHECKLIST.md` (nur aus PR #1930 entfernen; Inhalt erhalten), `docs/reference/cli.md` (nur app exec-Abschnitt).

## Coordinator-Disposition — #1930 scope correction — 2026-12-01

Coordinator/handoff 2371 verifies PR #1930 at `a5421ba1438428a35db9c8eb4df3e8c7e0d3095c`: the four declared files for 0428-322 pass their exact-head Hosted checks (run 46751579236, including PR Selected Checks, mkdocs-en-strict, source-contracts, Docker and Podman data-capabilities). The report's claim of incomplete CI is rejected. Independent review BLOCKs solely because four additional files are outside this card's declared write set: `cmd/baha/app_init_detection.go`, `cmd/baha/app_init_selection.go`, `cmd/baha/app_init_runtime_permission_scope_test.go`, and `evidence/2026-12-01/w542/PLAN-CHECKLIST.md`.

0428-291 separately authorizes the app-init behavior/files for its own work, but does not authorize grafting that work into #1930/0428-322; #1930's body and checklist also describe only the exit-status scope. Keep 0428-322 in review. Correction: remove the four extra files from #1930 while preserving their work in its existing authorized owner/PR; do not broaden 0428-322 or accept/merge. Requalify the resulting exact head with required Hosted checks and independent review. Evidence: `../evidence/2026-12-01/1930-codex-verdict.md`.

Handoff 2371 verified: CI passes on exact head; only scope violation blocks. Correction must remove app_init detection/selection/runtime-permission test and Lane checklist from #1930; preserve under authorized owner/PR. See evidence/2026-12-01/1930-codex-verdict.md.

Authorized correction write-set explicitly lists the four out-of-scope PR paths to remove while preserving content under 0428-291, plus only the app exec section in docs/reference/cli.md. Coordinator must check docs conflict and current live reservations before dispatch; requalify exact resulting head. No acceptance or merge.


## Coordinator-Disposition — Independent review r1 of #1930 — 2026-12-02

Independent review returned REQUEST-CHANGES for exact head `50bd504849fa29214238113947156182839fe4c0`. The four formerly out-of-scope app-init/evidence paths are gone, and the exact-head Run `46766890831` passes selected checks, CLI shards, affected packages, docs/source checks and Docker/Podman data-capabilities. Remaining blocker: `docs/de/reference/cli.md:20-38` is outside the explicit correction authorization, which permits only the canonical app-exec section in `docs/reference/cli.md`; remove the German reference path from the PR. Keep the candidate unaccepted and unmerged. Rework the same PR, normal develop merge/push as needed, new exact-head Hosted CI and a fresh independent review are required. Reviewer identity unavailable (model reported GPT-6); complete evidence: `evidence/2026-12-02/0428-322-review-1930-r1.md`.


## Coordinator-Disposition — #1930 review r1 / translation-integrity scope — 2026-12-02

PR #1930 is OPEN at `50bd504849fa29214238113947156182839fe4c0`; exact-head Run `46766890831` succeeded, while independent review r1 returned REQUEST-CHANGES because `docs/de/reference/cli.md` was outside the previously published correction write-set. That finding was correct against the old scope.

PO authorizes a narrow same-PR extension to `docs/de/reference/cli.md`, limited to the exact German mirror of the canonical app-exec section. Source inspection of `scripts/check_de_translation_integrity.py` confirms the required documentation audit compares paired EN/DE fenced examples and technical literals. Removing only the German section while retaining the English section would make the paired code-fence lists differ and fail the required gate. The mirror is therefore necessary to fulfill this card and its required checks; it does not change product behavior or broaden the feature contract. Keep wording semantically aligned, remove redundant/awkward German prose, and preserve all other sections.

The active lane has been released and the head is unqualified after review. Return 0428-322 to Ready. Dispatch the same-PR correction when a healthy worker seat is available: only the authorized files above; normal develop merge/push if needed; no local tests; observe the required Hosted CI on the exact new head and obtain fresh independent review. Do not accept or merge. Evidence: `evidence/2026-12-02/0428-322-review-1930-r1.md` and source `scripts/check_de_translation_integrity.py`.

## Ready-Korrekturauftrag — PR #1930 — 2026-12-02

PR #1930 ist weiterhin offen auf `50bd504849fa29214238113947156182839fe4c0`. Die unabhängige Review r1 beanstandet ausschließlich `docs/de/reference/cli.md:20-38`; die PO hat diese enge Spiegelung am 2026-12-02 autorisiert, weil der bestehende EN/DE-Integritätscheck gepaarte technische Beispiele vergleicht. Der Worker bearbeitet nur den deutschen App-Exec-Abschnitt und gleicht ihn semantisch mit dem bereits vorhandenen englischen Abschnitt ab. Danach normale Develop-Synchronisierung/Push nur falls nötig, Hosted-Pflichtchecks auf dem neuen exakten Head und frische unabhängige Review; kein Accept/Merge.

2026-12-02 live claim reconcile: Coordinator verified Lane released and the lane as the sole busy writer on this card; exact task worktree is mapped to PR #1930 head 55d8470ba4a1ff6bb7e074881cc84fbdb9d3677e. Updated owner to the live lane to prevent duplicate dispatch. Its worktree is detached and still carries inherited Lane identity; before any commit/push, bind an isolated branch to the authorized #1930 correction, set lane-local identity, and verify git config --show-origin. Preserve exact card write-set and all foreign changes; no local tests, accept or merge.

2026-12-02 PO disposition after Coordinator 2845/2847: PR #1930 was closed unmerged; retain OPEN PR #1933 as the current candidate at 8f2eb2194015c15b5498bf6b0463f21efb89b836. The force-update and closure were a process deviation; record it, do not repeat or rewrite history. Commit c87c7c60 and 8f2eb219 are sibling children of 55d8470; their only diff is docs/de/reference/cli.md, within this card scope. Run 46832869549 is pull_request SUCCESS at the exact current head, including PR Selected Checks. Run 46832989294 is workflow_dispatch, not PR qualification; its broad validate job failed two app_perses tests because target company-dev is not configured. Candidate branch is BEHIND current develop. Ready for fresh lane: normal merge origin/develop, no force/cherry-pick, then applicable Hosted checks on the new exact head and fresh independent review. No acceptance or merge.

2026-12-02 worker handoff 2914 and Coordinator live verification: PR #1933 is OPEN/CLEAN at exact head f10be2df650bdc6197347f72d55f892429d65725; run 46843408302 is pull_request SUCCESS on that SHA, and every applicable selected check including documentation, Go shards, Docker and Podman data-capabilities passed. Lane handoff evidence is persisted and the lane was released. Await independent review of this exact head; no acceptance or merge.

## Diagnose-Konsolidierung — 2026-12-04

Die frühere direkte Named-Test-Evidence-Lücke aus 0428-361 ist für den späteren #1906-Kandidaten geschlossen: Run [46520770770](https://github.com/mcpdev80/baseharbor/actions/runs/46520770770), `PR · Go unit · cli-2` Job `142219000053`, enthält `shard-test-out TestGuidedExecExit2Passthrough pass` am exakten Head `7765125bd2519106c3289a8500ab8e28308ff3d9`. Das ersetzt den älteren, nur indirekten Befund am Head `c34ecc1ddc38569b513d3a95952b225930c3bb87`; es belegt weder Merge noch Gesamt-Acceptance.

0428-364s einziger zusätzlicher vertragsrelevanter Beitrag aus #1900 — der Kommentar in `cmd/baha/app_exec.go` — ist ebenfalls im #1906-Diff dieses Heads enthalten. Run 46520770770 und review worker-Review r2 binden die damalige Kandidatenqualifikation an genau diesen Head. #1900 bleibt eine offene Remote-PR; diese Notiz schließt sie nicht. #1906 bleibt Kandidat, nicht integriert.

## Current exact integration

The Owner approved the consolidated #1906 route. Core merged head `0726a40cae8b6a7dfeb14c46fff81781b3244d28` to `develop` as `5f2bd235c01be22556397719bd94d45b0d336a11` after an independent source review. The exact pull-request run passed all four CLI shards, Docker and rootless Podman data-capabilities, and PR Selected Checks. The `cli-2` log records `TestGuidedExecExit2Passthrough` as passed. An independent file-by-file comparison confirmed the necessary documentation and regression contributions are integrated. The German navigation links resolve on `develop`, and the unused signal-code and Exec-hook claims were excluded from this contract. The three superseded PRs were closed and their source branches retained. [Core #1933](https://github.com/mcpdev80/baseharbor/pull/1933), [Core #1922](https://github.com/mcpdev80/baseharbor/pull/1922), [Core #1900](https://github.com/mcpdev80/baseharbor/pull/1900). [Core #1906](https://github.com/mcpdev80/baseharbor/pull/1906), [run 47227290386](https://github.com/mcpdev80/baseharbor/actions/runs/47227290386), [cli-2 job 144684951606](https://github.com/mcpdev80/baseharbor/actions/runs/47227290386/job/144684951606).

## Acceptance record

Independent review approved the integrated exit-status contract and the precise regression result. The remaining duplicate PRs are closed, and their source branches retain the reviewed heads. [Core #1906](https://github.com/mcpdev80/baseharbor/pull/1906), [required PR run](https://github.com/mcpdev80/baseharbor/actions/runs/47227290386).
