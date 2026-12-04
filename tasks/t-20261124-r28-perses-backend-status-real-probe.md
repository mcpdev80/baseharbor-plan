---
id: t-20261124-r28-perses-backend-status-real-probe
card_number: 0428-263
card_short_title: status probe not the verifier
type: bug
areas: [metrics, observability, cli]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "One definition of the \"real HTTP probe\" behind the Perses three-state status. Witnessed on develop 3ebfb90d:"
kanban_title: 0428-263 · status probe not the verifier
priority: high
depends_on: [t-20261120-r28-perses-status-never-verified, t-20261202-affected-go-shells]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1887"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-381-followup-qualification-diagnosis.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46670885564", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-263-v2-disposition.md", "https://github.com/mcpdev80/baseharbor/pull/1887", "https://github.com/mcpdev80/baseharbor/actions/runs/47251365694", "https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144767739793", "https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144768410372", "https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144768410405", "https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144768410479", "https://github.com/mcpdev80/baseharbor/actions/runs/47231766053/job/144700501909", "https://github.com/mcpdev80/baseharbor/actions/runs/47231776794/job/144700574391"]
merge_heads: ["mcpdev80/baseharbor#1887@43c5c792b66cf80b79df3de327eb621599817419"]
---

- [x] t-20261124-r28-perses-backend-status-real-probe · PersesBackendAnswersStatusNow runs the dashboard build while the app-status comment names VerifyPersesInfraDashboard as the real probe. #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/metrics #area/observability #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1887](https://github.com/mcpdev80/baseharbor/pull/1887)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-381-followup-qualification-diagnosis.md), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46670885564), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-354-263-v2-disposition.md), [proof 4](https://github.com/mcpdev80/baseharbor/pull/1887), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/47251365694), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144767739793), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144768410372), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144768410405), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47251365694/job/144768410479), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47231766053/job/144700501909), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47231776794/job/144700574391)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261120-r28-perses-status-never-verified](t-20261120-r28-perses-status-never-verified.md), [t-20261202-affected-go-shells](t-20261202-affected-go-shells.md)  
**Required by:** [t-20261124-r28-perses-state-spelling-drift](t-20261124-r28-perses-state-spelling-drift.md), [t-20261124-r28-perses-two-status-faces-disagree](t-20261124-r28-perses-two-status-faces-disagree.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1887](https://github.com/mcpdev80/baseharbor/pull/1887)  
**Source:** 
<!-- /generated:links -->

Source: bughunt-hv25 F1 dossier adc07163d (akte `evidence/r28-welle6-2026-11-24/bughunt-hv25-status-obs-desk/round-1.md`, develop 3ebfb90d)

## Goal

One definition of the "real HTTP probe" behind the Perses three-state status. Witnessed on develop 3ebfb90d:

- `internal/metrics/perses_backend_status.go:49-60` documents "the established per-target instrument: the production path runs real HTTP round trips" and then calls `BuildPersesInfraDashboardWithProbe` (line 81) with `httpClientSeriesProbe`.
- `cmd/baha/app_status_result.go:306-307` states the opposite contract for the same surface: "only the real per-target health probe (metrics VerifyPersesInfraDashboard) can" promote to verified — and `PersesInfraDashboardAvailability` uses `VerifyPersesInfraDashboard` (`internal/metrics/perses_infra_dashboards.go:208`).

The three-state `perses.status` must be derived from exactly the one documented verifier path (or the doc/comment is corrected to one named path). Two coexisting "real probe" definitions for the same surface are the defect.

## Acceptance

1. One probe definition: either `PersesBackendAnswersStatusNow` routes through `VerifyPersesInfraDashboard` semantics (per-panel live verification, fail-closed on missing datasource/endpoint/authorization) or the comments in `internal/metrics/perses_backend_status.go` and `cmd/baha/app_status_result.go` name the single build-with-probe path as authoritative. No third definition stays in the codebase.
2. One executable regression in the package that owns the status entry point (wired into the CI group that covers `internal/metrics` — "PR · Go unit"): with a scripted probe whose endpoint/datasource is denied, `PersesBackendAnswersStatusNow` fails closed to `configured_unverified`, never `verified`; with an answering backend it reports `verified`.
3. Evidence names the CI job and trigger that run the test (AGENTS 5.3).

## Boundaries

- Owned files or areas: `internal/metrics/perses_backend_status.go`, `internal/metrics/perses_backend_status_test.go`, `internal/metrics/perses_infra_dashboards.go`, `cmd/baha/app_status_result.go`.
- No changes to the verified-only predicate in `internal/capability/perses_selection.go` (owner-closed per 0428-186).

## Related

- F1 verified real on develop 3ebfb90d (see goal).
- F8 (stale symbol name `metrics.PersesBackendAnswers` in docs, dossier's 0428-186 ref): verified real on develop 3ebfb90d; the complete fix list (three comment sites) and the card that owns it are in card 0428-267 acceptance item 2 — one comment-only sweep, not a second card.
- F2 (same probe family, two faces disagreeing) is card [0428-264](t-20261124-r28-perses-two-status-faces-disagree.md), a sequel that depends on this card.

## Handoff to Codeman (2026-11-29)

PR https://github.com/mcpdev80/baseharbor/pull/1887 is open at a2810924bf389a180a4714c620ec3aad263bb78f. BHR-6 states the candidate changes comments only; the required executable fail-closed/verified regression and CI binding are still missing. Resume the existing branch lane-0428-263-perses-probe after inspecting its workspace and current remote; then obtain an independent review. A green status alone is not acceptance.

PO-Disposition 2026-12-01: current read-only evidence shows PR #1887 OPEN@a2810924, BEHIND develop 64a16557d2 (1 ahead/42 behind), with one successful exact-head Required run 46207953962 / PR Selected Checks 141180571464 (Integration 15368), but no independent review. Existing acceptance still requires the executable fail-closed/verified regression and its Hosted CI binding; the comment-only candidate is incomplete. Ready for fresh lane on the existing PR after verifying all existing worktrees and the exact remote branch: normal merge origin/develop, implement the existing task regression within the owned paths above, observe exact-head Hosted checks and independent review. No acceptance or merge.

## Luna-PO-Entscheidung (2026-12-01)

Run 46670885564 ist am exakten Head `835b9106ca804dbdbfd2550d1da5f456b520ca7d` terminal fehlgeschlagen: `PR · Affected Go packages` scheitert in `TestEndToEndInstalledZshAndFishWrappers`, weil zsh in der Runner-Zelle fehlt; `PR Selected Checks` ist dadurch rot. Die zwei neuen `internal/metrics`-Regressionen liefen grün, aber ein Hosted-RED-Lauf für sie fehlt. Daher keine Abnahme und noch kein Review-Auftrag. Die unabhängige Prüfung folgt erst nach Erfüllung der Red-/Green-Evidence und erfolgreicher Pflichtchecks am finalen exakten Head.

Die Karte hängt für die Runner-Korrektur von 0428-327 ab, die denselben Owner-scope zsh/fish-Blocker enthält. Keine Änderung an `.github/**` in diesem Kartenscope. Die Lane wird nicht allein für ein ausstehendes Review belegt gehalten: Flash gleicht den widersprüchlichen Live-Status ab und sichert Handoff/Evidence; falls w521 noch aktiv die erforderliche Evidence nachliefert, bleibt dieselbe Lane dafür zuständig, andernfalls wird sie freigegeben und diese Karte wartet auf 0428-327.


## PO correction and wait disposition (2026-12-01)

The additional hosted RED requirement stated in the earlier PO note is withdrawn: it is not part of this card's acceptance contract, and w532's evidence establishes that both regression tests pass against the pre-existing develop semantics. The required regression tests, CI binding, final exact-head Hosted checks, independent review, and all merge gates remain mandatory. Card 0428-263 is now `wait` on its explicit dependency 0428-327; w532 is released. The current #1887 run is red due to the zsh E2E runner failure and `PR Selected Checks` failure, so no acceptance or merge.

## Preserved dependency record

Depends on blocked card 0428-327 for the Owner-scope zsh/fish runner correction. w532 forensic evidence confirms both added verifier tests run GREEN against the existing develop implementation; the card acceptance contract does not require a separate hosted RED. PR #1887 remains OPEN@835b9106ca804dbdbfd2550d1da5f456b520ca7d, BEHIND develop; run 46670885564 failed in Affected Go packages (zsh unavailable) and PR Selected Checks. After 0428-327 resolves: merge origin/develop normally, refresh exact head, obtain applicable Hosted checks including PR Selected Checks and independent review before acceptance.

## Current CI dependency

The [exact #1887 run](https://github.com/mcpdev80/baseharbor/actions/runs/46670885564) failed in Affected Go packages because its runner lacked zsh. Track that prerequisite directly as [0428-420](t-20261202-affected-go-shells.md). The separate 0428-327 orphan-collection change shares this CI requirement and supplies no behavior used by the Perses probe. Keep the existing probe acceptance criteria and Owner workflow scope.

## Stage A — exact evidence bound for acceptance review

The sole delivery PR is #1887 at head `43c5c792b66cf80b79df3de327eb621599817419`, based on `451db75f28fbf729016013025fddb2d473cf6138` and merged as `f47240869dbb4dd86ba36768429454ea320cbf5d`. The independent exact-head code review approved this revision. On the exact PR run 47251365694, `PR · Affected Go packages` job 144767739793 completed successfully; its unfiltered affected-package command passed `cmd/baha` and `internal/metrics`, which contains `TestPersesBackendAnswersStatusVerifierFailsClosedOnDeniedPerSeriesQuery` (TLS test server returns HTTP 401) and `TestPersesBackendAnswersStatusVerifierVerifiedOverPerSeriesProbe` (answering positive case with all four exact panel queries). The same run completed the selected `atomic/docker/data-capabilities` gate (job 144768410372), Docker observability gate (144768410405), and Podman observability gate (144768410479) with `RESULT PASS`. Run 47251365694 is terminal success. The separate #1890/#1891 runs recorded on 0428-420 prove the runner prerequisite; #1891's unrelated native route issue remains with 0428-422.

## Stage B — acceptance

Accepted after exact merge witness #1887 head `43c5c792b66cf80b79df3de327eb621599817419` → merge `f47240869dbb4dd86ba36768429454ea320cbf5d`, successful exact-head Affected Go run, independent code approval, and successful selected Docker data-capabilities, Docker observability, and Podman observability gates. Prerequisites 0428-186 and 0428-420 are accepted. No verified-only predicate, status classification, or authorization boundary was changed by this PR.
