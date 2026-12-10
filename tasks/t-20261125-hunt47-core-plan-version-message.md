---
id: t-20261125-hunt47-core-plan-version-message
card_number: "0428-348"
card_short_title: "provider version message"
type: bug
areas: [cli]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "The Core update plan tells the truth about why a provider transition is unsupported: unknown ≠ downgrade, and a suffix that…"
kanban_title: 0428-348 · provider version message
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1891, mcpdev80/baseharbor#1954]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
kanban_followup_needed: ""
evidence: ["https://github.com/mcpdev80/baseharbor/blob/develop/internal/coreupdate/plan.go", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-348/akte.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46274039224", "https://github.com/mcpdev80/baseharbor/actions/runs/46287158224", "https://github.com/mcpdev80/baseharbor/actions/runs/46289553446", "https://github.com/mcpdev80/baseharbor/actions/runs/46534740754", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-348-sync.md", "https://github.com/mcpdev80/baseharbor/pull/1891", "https://github.com/mcpdev80/baseharbor/actions/runs/47275470543", "https://github.com/mcpdev80/baseharbor/pull/1951", "https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088423", "https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088599", "https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088655", "https://github.com/mcpdev80/baseharbor/pull/1954", "https://github.com/mcpdev80/baseharbor/commit/fa0a281c433331f05b68f0534e65006c0616c584", "https://github.com/mcpdev80/baseharbor/actions/runs/47280214030", "https://github.com/mcpdev80/baseharbor/commit/7f32c0cc472c6bdd1e188c55b20c9063735f7342", "https://github.com/mcpdev80/baseharbor/actions/runs/47287773752", "https://github.com/mcpdev80/baseharbor/actions/runs/47366948084", "https://github.com/mcpdev80/baseharbor/commit/b560e2b12d39dbc75a352495cbebc6e0e5911383", "https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145159346907", "https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145160622188", "https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145160622312", "https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145174054217", "https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145159207703", "https://github.com/mcpdev80/baseharbor/actions/runs/47291338555", "https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900585968", "https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900585982", "https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900586034", "https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144901159879", "https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144907455348", "https://github.com/mcpdev80/baseharbor/commit/aba7d39c42822d1f66ab0711cbe6f446cbb742da"]
  - https://github.com/mcpdev80/baseharbor/blob/develop/internal/coreupdate/plan.go
merge_heads: ["mcpdev80/baseharbor#1891@eae11c49eb26023d54f08700f381497ebf61662c", "mcpdev80/baseharbor#1954@ece01af1d16f58c33d51caff3df5eb6d147bad43"]
---

- [x] t-20261125-hunt47-core-plan-version-message · 0428 hunt H-V47: uncomparable prerelease suffix + downgrade-mislabeling in coreupdate version classification #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** low  
    **PR:** [baseharbor#1891](https://github.com/mcpdev80/baseharbor/pull/1891), [baseharbor#1954](https://github.com/mcpdev80/baseharbor/pull/1954)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/develop/internal/coreupdate/plan.go), [proof 2](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r28-welle9-2026-11-29/0428-348/akte.md), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46274039224), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46287158224), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/46289553446), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46534740754), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-348-sync.md), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1891), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543), [proof 10](https://github.com/mcpdev80/baseharbor/pull/1951), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088423), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088599), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088655), [proof 14](https://github.com/mcpdev80/baseharbor/pull/1954), [proof 15](https://github.com/mcpdev80/baseharbor/commit/fa0a281c433331f05b68f0534e65006c0616c584), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47280214030), [proof 17](https://github.com/mcpdev80/baseharbor/commit/7f32c0cc472c6bdd1e188c55b20c9063735f7342), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47287773752), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084), [proof 20](https://github.com/mcpdev80/baseharbor/commit/b560e2b12d39dbc75a352495cbebc6e0e5911383), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145159346907), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145160622188), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145160622312), [proof 24](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145174054217), [proof 25](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145159207703), [proof 26](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555), [proof 27](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900585968), [proof 28](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900585982), [proof 29](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900586034), [proof 30](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144901159879), [proof 31](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144907455348), [proof 32](https://github.com/mcpdev80/baseharbor/commit/aba7d39c42822d1f66ab0711cbe6f446cbb742da), [proof 33](https://github.com/mcpdev80/baseharbor/blob/develop/internal/coreupdate/plan.go)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** low  
**PRs:** [baseharbor#1891](https://github.com/mcpdev80/baseharbor/pull/1891), [baseharbor#1954](https://github.com/mcpdev80/baseharbor/pull/1954)  
**Source:** 
<!-- /generated:links -->

## Summary

The Core update plan tells the truth about why a provider transition is unsupported: unknown ≠ downgrade, and a suffix that carries no comparison meaning does not veto an otherwise strictly-newer numeric upgrade.

## Scope

- In scope:
  - `internal/coreupdate/plan.go:76-119` `compareProviderVersions`: its parser rejects every non-numeric component (e.g. `26.8.0-rc1`) with "unverifiable provider version", but the comparison loop never uses prerelease ordering — contrast the package's OWN contract `providerupgrade.ParseVersion` (internal/providerupgrade/version.go:15-35), which strips `-`/`+` suffixes and parses 2-3 numeric segments; the two parsers in one repo disagree about `26.8.0-rc1` (plan.go: unverifiable, version.go: equals 26.8.0 — the akte's example `26.8.0-rc1 > 26.8.0` "no precedence" is WRONG: plan.go never compares them, it errors). Reconcile on the documented `ParseVersion` semantics (or document the stricter rule where it is actually needed).
  - `plan.go:161-163` + `providerDowngrade` (`:177-180`): when the installed version fails to parse, the classification says "Core provider downgrade or unverifiable version" (the downgrade word applies to a strictly-newer-target case where nothing was downgraded). Split the two cases in the Reason string; the fail-closed Unsupported classification itself stays (guard comment plan.go:74-75 is correct policy).
  - `ha_spilo_compose.go:30` mirrors the same "unknown, major-changing or downgraded" conflation — same treatment.
- Out of scope:
  - Any change to what is admitted (still fail-closed); the `written_by`/message-direction surface (0428-345/347).

## Same-PR CI correction — Owner directive 2026-11-29

- Keep this correction in the existing product PR. The product change, its tests/fixtures, and the required test/gate mapping stay together; do not create a separate pre-PR catalog change.
- This card owns only the following source rows in `scripts/pr-gate-coverage.json`:
- `source.internal_coreupdate_ha_spilo_compose_go` (`internal/coreupdate/ha_spilo_compose.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- `source.internal_coreupdate_plan_go` (`internal/coreupdate/plan.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- `source.internal_coreupdate_plan_test_go` (`internal/coreupdate/plan_test.go`): add exactly one row with `source.gate.atomic.docker.data.capabilities` and `source.gate.atomic.podman.data.capabilities`; set `runtime_specific: true`.
- Preserve every existing catalog row. Do not edit `scripts/pr-gate-plan.py`, its validator, `.github/**`, or planner files handled by the Owner. The Owner is implementing the trusted-base planner fix; do not overlap that write-set.
- Shared-file integration: these row IDs are disjoint across their existing PRs. Each worker changes only its assigned IDs in its isolated branch. Before final qualification, integrate current `origin/develop` with ordinary `git merge origin/develop`, retain already landed rows, and push normally. No force push or cherry-pick. Coordinator coordinates any merge conflict and the order of develop integrations; each card's existing PR owner remains integration owner for its own candidate.
- Wait to launch fresh Hosted CI until the Owner's planner fix is available to the candidate. Then the PR owner runs and monitors the exact-head Trusted Plan, PR Selected Checks, and all task-required tests/gates through terminal status. Preserve prior evidence and avoid repeated unchanged runs.

## Acceptance

- The same-PR correction includes exactly the listed catalog row IDs, with both Docker and Podman capability surfaces and `runtime_specific: true`; no separate catalog PR or Owner-owned planner/workflow edits.

- `TestProviderVersionComparisonFailsClosed` (internal/coreupdate/plan_test.go:105) is extended in place (intake note: it already pins `{"26.8.0-rc1","26.8.0", true}` — keep that outcome, fix only the message and the parser contract).
- Classification tests name the three directions distinctly: verified downgrade, verified upgrade, unverifiable version — table-driven, no real runtime.
- The providerupgrade version-parse contract is referenced (file:line) in the plan.go comment so the parsers cannot drift again.

## Required checks

- **Modified features:** internal/coreupdate plan tests (auto-discovered unit lane).
- **New tests:** the direction table above.
- **CI integration and mapping:** no `.github/**` change.
- **Mapping selection proof:** plan artifact.
- **Hard acceptance gate:** SHA -> test ID -> gate -> run URL.

## Dependencies and file ownership

- Owned files or areas: `internal/coreupdate/plan.go`, `ha_spilo_compose.go`, their tests.
- Shared files: none.

## Handoff

- Previous exact-head blocker evidence: Two independent Hosted blockers on #1891 head 6ec80beeb521cc568ee1319021e7d68145a0ccfc: (1) Owner-scope runner cell lacks zsh for TestEndToEndInstalledZshAndFishWrappers; (2) Candidate-added checks lack atomic/docker/data-capabilities executable declaration, tracked by 0428-367. Trigger: both runner correction and dispatcher fix, then fresh exact-head checks.

- Cast from hunt H-V47 (akte `evidence/r28-welle6-2026-11-27/bughunt-hv47-upgrade-migration/`, origin/main 59a288736, anchor develop 99d9ddebc). BF-47-6 LIVE with two intake corrections: (1) the message conflation is confirmed by direct `Build` probe (installed `17.9-aarch64`, target `18.1` → Unsupported "Core provider downgrade or unverifiable version" — an actually-newer target reported as a downgrade); (2) the akte's cross-parser example is wrong — `26.8.0-rc1` vs `26.8.0` never reaches comparison (parse error), while `providerupgrade.ParseVersion` accepts it as 26.8.0; the real defect is two contradictory parsers in one repository.
- Current state, branch, PR and evidence links. Newest first.

V2 claim verified against a live worker session and a fresh isolated lane; the worker holds for published-claim verification and GO.

Review-Beschluss: unabhängige technische Review freigegeben, keine Acceptance oder Merge-Freigabe. PR #1891 auf Head e426cef3a937c5f42110c09366693104f97a9e16; Run 46274039224 auf exaktem Head, Trusted Plan und PR Selected Checks rot. Pflicht-CI bleibt offen; Owner-Queue OQ-6.

## Handoff-Verifikation 2026-11-29 — Scope-Korrektur offen

- Worker-END für Lane wurde von Coordinator gemeldet; Live-API zeigt die Session idle. PR #1891 ist OPEN, base `develop`, exakter Head `aa0be5da5f1ae69d23302922b48a072044c449a5`; `git ls-remote` bestätigt denselben Head für `lane-0428-348-versionmsg`.
- Hosted Run 46287158224 ist terminal failure auf exakt diesem Head. `PR · Trusted Plan` und `PR Selected Checks` sind rot (OQ-6); keine Acceptance oder Merge.
- Unabhängiger Dateivergleich gegen trusted `develop` zeigt `scripts/pr-gate-coverage.json`: 321 source rows im Base, 166 im PR-Head; 158 Base-IDs fehlen, genau 3 neue karteneigene IDs wurden ergänzt und gemeinsame IDs sind unverändert. Der PR enthält insgesamt 297 additions und 1,799 deletions in vier Dateien.
- Damit verletzt der Kandidat die Akzeptanz „nur die drei karteneigenen Zeilen ergänzen und alle bestehenden Zeilen erhalten“. Die Produktcode-Änderungen bleiben als Kandidateninhalt erhalten, aber #1891 ist nicht review-/mergefähig.
- Planstatus ist `review`, nicht accepted. Für eine Korrekturrunde: frisches CLAIM_READY einholen, dann Status `active` publizieren; den Coverage-Katalog auf den aktuellen trusted Base-Stand zurückführen und ausschließlich die drei erlaubten IDs ergänzen. Keine anderen Änderungen oder Scratch-Verzeichnisse anfassen; normal pushen, kein Force-Push/Cherry-Pick. Danach exakte Diff- und Head-CI-Evidence neu prüfen.

CLAIM_READY r4 und Live-API-busy verifiziert; Korrekturrunde r3 kann nach bestätigter Claim-Übergabe starten. Vollständigen develop-Katalog erhalten, nur drei eigene IDs ergänzen; bestehende Scratch-Verzeichnisse unberührt lassen.

Coordinator-verifiziert: PR #1891 Head 9d33324491313d617b419819b02529477a93fe1a; der Katalog hat +3 eigene Components gegenüber merge-base 6944e8761 ohne ID-Verlust. Run 46289553446 ist completed/failure (Trusted Plan und PR Selected Checks gate-seitig OQ-6). Der END-Bericht behauptete fälschlich, develop enthalte die neuen Zeilen; Berichtigung steht aus. Kein Accept.

Coordinator-END v5 gegen Remote verglichen: trusted develop-Katalog 321 Basiszeilen (Hash 4f69f085), Candidate 324 mit +3 eigenen Components und 0 entfernten IDs; frühere Fehlbehauptung stammte aus lokal verunreinigtem develop-Ref und ist berichtigt. Run 46289553446 auf exaktem Head 9d33324491313d617b419819b02529477a93fe1a bleibt completed/failure (OQ-6). Review-fähig, nicht akzeptiert.


## Coordinator correction-round dispatch — 2026-12-01

Owner CI PR #1894 is merged (`5d7386ffed4531afe264a4195271cd19f9c5cb73`) and current develop is `59205b274d004dc7c71bd6e114660e9c73440267`. The old #1891 head `9d333244` is behind and its Trusted Plan/PR Selected Checks failed before this trusted-base fix. Fresh CLAIM_READY from Lane is verified; authorize only one normal `git merge origin/develop` transport onto the existing #1891 branch, then normal push and exact-head Hosted checks. The task’s three disjoint catalog row IDs remain the only product write scope; conflicts mean abort/STOP. No acceptance or merge.


Coordinator-Nachtrag nach Handoff 1271: PR #1891 Run 46534740754 ist terminal fehlgeschlagen. Job 142257720813 scheitert an fehlendem zsh für `TestEndToEndInstalledZshAndFishWrappers` (`cmd/baha/context_terminal_test.go:467`); Job 142257720839 meldet zusätzlich `selected candidate gates missing executable declarations: atomic/docker/data-capabilities`. Das sind zwei unabhängige Blocker: Owner-Queue Runner-Umgebung und Dispatcher-Korrektur 0428-367. Kein unveränderter Rerun. Lane bleibt bis zu gesichertem END im bisherigen Claim; danach Karte auf `blocked`, bis beide Trigger erfüllt sind.


## Coordinator-Disposition nach Handoff 1279 — 2026-12-01

Coordinator verifizierte Lane END und das Remote-Branch-Ziel `lane-0428-348-versionmsg` auf Merge-Head `6ec80beeb521cc568ee1319021e7d68145a0ccfc`; die Lane ist freigegeben. Run 46534740754 ist terminal fehlgeschlagen: Job 142257720813 wegen fehlendem zsh für `TestEndToEndInstalledZshAndFishWrappers`, Job 142257720839 wegen fehlender `atomic/docker/data-capabilities`-Deklaration. `PR Selected Checks` leitet den Go-Fehler weiter. Karte bleibt `blocked`, bis Owner-Runnerkorrektur und 0428-367 gelandet sind; danach frische Exakt-Head-Checks. Kein unveränderter Rerun, keine Annahme oder Merge. Akte: [0428-348 Sync-Handoff](../evidence/2026-12-01/0428-348-sync.md).


## Historical active candidate — 2026-12-04 (superseded by the exact-head review below)

Core PR [#1891](https://github.com/mcpdev80/baseharbor/pull/1891) is open at exact head `dd92b9619d70038f86c416a67ac08ffe00cd0432`, now based on the merge of Owner CI PR [#1951](https://github.com/mcpdev80/baseharbor/pull/1951) at `5907f562962d59cdf82d5245a343f9629ab8e3a0`. Exact-head run [47275470543](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543) is queued; Trusted Plan and Source format remain pending. The former blocker snapshot on the older candidate is historical; this run has not yet established whether the runner and candidate-gate routing issues are resolved. Keep the card active and unaccepted until the current run is terminal and all card-required criteria pass.


## Historical exact-head qualification — 2026-12-04 (superseded by the exact-head review below)

Core #1891 remains OPEN at `dd92b9619d70038f86c416a67ac08ffe00cd0432` on base `5907f562962d59cdf82d5245a343f9629ab8e3a0`. Run [47275470543](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543) is still in progress. The Affected Go packages job [144852088423](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088423) passed. Two CI test jobs failed: [ci-executor-tests 144852088599](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088599) and [pr-planner-tests 144852088655](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543/job/144852088655). The reported issue is a fixture expectation mismatch: tests synthesize an unowned/singleton catalog case while the product candidate's actual catalog has an explicit dual Docker/Podman row. The Docker and Podman selected Atomic runtime jobs `144854609306` and `144854609321` were still running at this snapshot; do not infer product acceptance from the Go package pass or fixture failure. No acceptance.


## Test-fixture-only follow-up — 2026-12-04

Shared test-fix PR [#1954](https://github.com/mcpdev80/baseharbor/pull/1954) is OPEN at exact head `fa0a281c433331f05b68f0534e65006c0616c584` on base `5907f562962d59cdf82d5245a343f9629ab8e3a0`; its diff is limited to `scripts/test_pr_ci_fallback.py` and `scripts/test_pr_gate_plan.py`. The separately reviewed reproduction reports the prior fixture-only three failures corrected and 243 Python tests passing; no product catalog, planner, or workflow change is included. Exact Hosted run [47280214030](https://github.com/mcpdev80/baseharbor/actions/runs/47280214030) is queued, so qualification is pending. This does not alter #1891 product acceptance or make its still-running Atomic runtime jobs green.


## Historical candidate and fixture follow-up — 2026-12-04 (superseded by the exact-head review below)

Core #1891 remains OPEN at exact head `dd92b9619d70038f86c416a67ac08ffe00cd0432` on base `5907f562962d59cdf82d5245a343f9629ab8e3a0`. Run [47275470543](https://github.com/mcpdev80/baseharbor/actions/runs/47275470543) is terminal FAILURE: Affected Go packages passed (`144852088423`); only the two known fixture assertions failed (`ci-executor-tests` `144852088599`, `pr-planner-tests` `144852088655`); both selected Atomic data-capabilities runtime jobs passed (`144854609306`, `144854609321`). This is not product acceptance.

Shared test-only correction PR [#1954](https://github.com/mcpdev80/baseharbor/pull/1954) is OPEN at `fa0a281c433331f05b68f0534e65006c0616c584`, based on `5907f562962d59cdf82d5245a343f9629ab8e3a0`; GitHub currently marks it BEHIND. Exact run [47280214030](https://github.com/mcpdev80/baseharbor/actions/runs/47280214030) is still IN_PROGRESS. Source format and Native gate plan have passed; remaining checks are not terminal. Its test-only scope does not change the #1891 product catalog or establish product acceptance.


## Historical shared fixture-fix and product qualification — 2026-12-04 (superseded by the exact-head review below)

Core #1954 is OPEN at exact test-only head `7f32c0cc472c6bdd1e188c55b20c9063735f7342`; run [47287773752](https://github.com/mcpdev80/baseharbor/actions/runs/47287773752) is in progress on the then-current develop base. Demo Pin and planner tests passed, while selected Docker data-capabilities is still running. This does not yet qualify the test-only correction or change #1891 product status. #1891 remains at `dd92b9619d70038f86c416a67ac08ffe00cd0432`; its prior run 47275470543 had the two fixture assertions red and both Atomic jobs green, but its latest exact-head qualification is still outstanding.

## Historical exact qualification — 2026-12-04 (superseded by the exact-head review below)

Core [#1891](https://github.com/mcpdev80/baseharbor/pull/1891) is open at `2fec8faea96c3db9570ae2de90dbca8d9b644196`. Its [exact-head run 47306031542](https://github.com/mcpdev80/baseharbor/actions/runs/47306031542) passed the required check, affected Go packages and both actual Data Capabilities gates on Develop `e81f3da0f837efb440092f58750ca08a386765b6`. Fresh qualification is needed on the integration base.

[#1954](https://github.com/mcpdev80/baseharbor/pull/1954) resolved the historical planner fixtures and merged at `aba7d39c42822d1f66ab0711cbe6f446cbb742da` after [run 47291338555](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555). The public #1891 candidate retains the three existing same-PR runtime-specific rows. Its selected runtime checks and affected Go job use the integrated engine and shell prerequisites. 0428-422 remains separate for #1877 and #1879.


## Exact-head Review — 2026-12-04

Both follow-up cards 0428-420 and 0428-367 are accepted. Core #1954 is a test-only correction: exact head `ece01af1d16f58c33d51caff3df5eb6d147bad43`, base `07fb6c7ff2662c46b3df25b053eff75452f13bca`, and protected merge [aba7d39c42822d1f66ab0711cbe6f446cbb742da](https://github.com/mcpdev80/baseharbor/commit/aba7d39c42822d1f66ab0711cbe6f446cbb742da), with those exact parents and tree `ed02810a4253d2b3bd9af8fd2a68e905e1a33059`. Its successful exact-head [Hosted run 47291338555](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555) passed planner validation job [144900585968](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900585968), focused Python job [144900585982](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900585982), CI-executor validation job [144900586034](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144900586034), selected Docker Data Capabilities runtime job [144901159879](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144901159879), and Required `PR Selected Checks` job [144907455348](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555/job/144907455348). The affected-Go job was skipped because #1954 changes only `scripts/test_pr_ci_fallback.py` and `scripts/test_pr_gate_plan.py`.

Core #1891 was protected-merged as [b560e2b12d39dbc75a352495cbebc6e0e5911383](https://github.com/mcpdev80/baseharbor/commit/b560e2b12d39dbc75a352495cbebc6e0e5911383), with ordered parents `6321dd9a79895f8b9472827b9f88c1f6f9f07441` and exact reviewed head `eae11c49eb26023d54f08700f381497ebf61662c`, and tree `fae0dc8e99f9ed1b853606bf5e3c16e181d56f07`. The [exact-head Hosted run 47366948084](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084) completed SUCCESS on that base/head. Affected-Go job [145159346907](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145159346907) ran `scripts/pr-unit-database.sh affected` against base `6321dd9a79895f8b9472827b9f88c1f6f9f07441` and logged package passes for `cmd/baha` (451.951s) and `internal/coreupdate` (0.142s). The separate Go-unit shard matrix was skipped (`UNIT_SCOPE=none`); the affected-package job is the observed Go test proof. Both actual selected Atomic Data Capabilities runtime jobs passed: Docker [145160622188](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145160622188) and rootless Podman [145160622312](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145160622312). Required `PR Selected Checks` [145174054217](https://github.com/mcpdev80/baseharbor/actions/runs/47366948084/job/145174054217) passed. The four-path product/test and three authorized catalog-row scope remains unchanged. This card moves to Review for independent acceptance; no product acceptance is claimed here.


## Stage B — acceptance — 2026-12-04

The live witnesses still bind #1891 head `eae11c49eb26023d54f08700f381497ebf61662c` to protected merge `b560e2b12d39dbc75a352495cbebc6e0e5911383`, and #1954 head `ece01af1d16f58c33d51caff3df5eb6d147bad43` to protected merge `aba7d39c42822d1f66ab0711cbe6f446cbb742da`. The exact #1891 run, affected-package test result, planner selection, both Atomic runtime executions and required check are recorded above. The tested package source at the merged tree contains `TestProviderVersionComparisonFailsClosed`, `TestProviderVersionComparisonDirectionNames` and `TestSpiloTransitionRejectsDowngradeAndUnknownVersion`; the affected-package job passed `cmd/baha` and `internal/coreupdate`. The `PR · Trusted Plan` output selected exactly Atomic Docker and Podman Data Capabilities; separate Native runtime jobs were skipped and no Native execution is claimed. #1954's exact-head planner, focused Python, CI-executor, selected Docker runtime and required jobs passed; its affected-Go job was skipped because its two changed files are Python tests. The prior 0428-420 and 0428-367 blockers are closed/accepted; their history and the earlier failure records remain above while the resolved blocker pointers are cleared. No 0428-348 sentence exists in `releases/v0.4.28.md`, so this Stage B leaves its prose unchanged. This acceptance follows the explicit current Stage-B instruction after both protected merges and all card-required gates passed; product scope is unchanged.
