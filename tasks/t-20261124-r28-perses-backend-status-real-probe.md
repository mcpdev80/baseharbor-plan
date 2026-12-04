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

## Historical handoffs — superseded by Stage A/B (2026-12-04)

Earlier notes describe #1887 at incomplete, behind heads `a2810924bf389a180a4714c620ec3aad263bb78f` and `835b9106ca804dbdbfd2550d1da5f456b520ca7d`, with missing executable evidence or a failed runner. Those are historical candidate states, not the accepted delivery. Run [46670885564](https://github.com/mcpdev80/baseharbor/actions/runs/46670885564) failed because the affected-package runner lacked zsh; that shared owner-scope prerequisite was resolved by accepted 0428-420: #1939 head `20e3e043cea1ba94333271eabdacb39cea485b3b` merged as `653b909a4141a8923caa966bf6ef3b8853330c03` (run 47231245530); successor affected-Go jobs 144700501909 and 144700574391 confirmed the shell-wrapper package, while #1891’s separate native-route failure remains under 0428-422. The superseded wait on 0428-327 and the withdrawn separate hosted-RED requirement do not add gates to this card. The later exact #1887 merge, tests, independent review, and successful selected gates are recorded in Stage A/B below.

Owner boundary remains unchanged: the verified-only predicate in `internal/capability/perses_selection.go` is closed to this work by accepted 0428-186; #1887 changed no authorization or status-classification boundary. Card 0428-264 remains the direct sequel and continues to depend on this card; #1887 acceptance does not accept 0428-264.

## Stage A — exact evidence bound for acceptance review

The sole delivery PR is #1887 at head `43c5c792b66cf80b79df3de327eb621599817419`, based on `451db75f28fbf729016013025fddb2d473cf6138` and merged as `f47240869dbb4dd86ba36768429454ea320cbf5d`. The independent exact-head code review approved this revision. On the exact PR run 47251365694, `PR · Affected Go packages` job 144767739793 completed successfully; its unfiltered affected-package command passed `cmd/baha` and `internal/metrics`, which contains `TestPersesBackendAnswersStatusVerifierFailsClosedOnDeniedPerSeriesQuery` (TLS test server returns HTTP 401) and `TestPersesBackendAnswersStatusVerifierVerifiedOverPerSeriesProbe` (answering positive case with all four exact panel queries). The same run completed the selected `atomic/docker/data-capabilities` gate (job 144768410372), Docker observability gate (144768410405), and Podman observability gate (144768410479) with `RESULT PASS`. Run 47251365694 is terminal success. The separate #1890/#1891 runs recorded on 0428-420 prove the runner prerequisite; #1891's unrelated native route issue remains with 0428-422.

## Stage B — acceptance

Accepted after exact merge witness #1887 head `43c5c792b66cf80b79df3de327eb621599817419` → merge `f47240869dbb4dd86ba36768429454ea320cbf5d`, successful exact-head Affected Go run, independent code approval, and successful selected Docker data-capabilities, Docker observability, and Podman observability gates. Prerequisites 0428-186 and 0428-420 are accepted. No verified-only predicate, status classification, or authorization boundary was changed by this PR.
