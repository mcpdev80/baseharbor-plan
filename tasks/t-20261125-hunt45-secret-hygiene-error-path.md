---
id: t-20261125-hunt45-secret-hygiene-error-path
card_number: 0428-324
card_short_title: scrub external runtime stderr
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: planned
kanban_lane: planned
kanban_summary: "Secret hygiene on the CLI error path: scrub external runtime stderr before it becomes a user-facing error message, and zero the…"
kanban_title: 0428-324 · scrub external runtime stderr
priority: ""
depends_on: [t-20261125-hunt47-version-gate-error-surface]
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1907", "mcpdev80/baseharbor#1911"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md", "https://github.com/mcpdev80/baseharbor/pull/1901,https://github.com/mcpdev80/baseharbor/pull/1911"]
codeman_claim: ""
kanban_scope: ["@read-only"]
kanban_acceptance: ["Inspect exact open PR #1911 head f2be7d04655465e4138250ee9988f95e62344e4e against card 0428-324. Assess the current diff and existing handoff for secret/error redaction behavior, including the safety of the scrubber and whether error paths can expose sensitive values. Report any concrete gaps or out-of-scope paths to Planning.", "Keep dependency on 0428-351 unchanged; identify which Trusted Plan/coverage failures belong to that dependency. Read-only source/Plan/GitHub inspection only; do not edit files, run tests or CI, accept, or merge."]
kanban_followup_needed: ""
active_pr: 1911
head_sha: f2be7d04655465e4138250ee9988f95e62344e4e
---

- [ ] t-20261125-hunt45-secret-hygiene-error-path · CLI: scrub external runtime stderr and zero dev credential buffers #task #release/v0-4-28 #status/planned #view/waiting #board/planned #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned  
    **PR:** [baseharbor#1907](https://github.com/mcpdev80/baseharbor/pull/1907), [baseharbor#1911](https://github.com/mcpdev80/baseharbor/pull/1911)  
    **Waiting for prerequisites**  
    **Needs:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1901,https://github.com/mcpdev80/baseharbor/pull/1911)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** waiting  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261125-hunt47-version-gate-error-surface](t-20261125-hunt47-version-gate-error-surface.md)  
**Owner:** unassigned  
**Priority:** not set  
**PRs:** [baseharbor#1907](https://github.com/mcpdev80/baseharbor/pull/1907), [baseharbor#1911](https://github.com/mcpdev80/baseharbor/pull/1911)  
**Source:** 
<!-- /generated:links -->

## Goal

Secret hygiene on the CLI error path: scrub external runtime stderr before it becomes a user-facing error message, and zero the dev credentials buffer after rendering, matching the export path's hygiene. Hunt H-V45 F5.

## Scope

- In scope: internal/runtime/compose_command.go (the three stderr-embed sites: lines ~20-24, ~60-66, ~90-96), cmd/baha/dev_access.go credentials handling (zero after render, JSON branch at :203), a shared scrub helper in internal/cli or internal/apierror, leak-detection test with a poisoned secret value on failing compose and the reveal path.
- Out of scope: changing the deliberate reveal seams themselves (app connect PASSWORD/URI masking, dev credentials stdout reveal by design - F5 positive controls stay); .github/** triggers.

## Acceptance

- Each criterion as a plain bullet.
- A failing `docker/podman compose` invocation whose stderr contains a poisoned secret value renders without that value in the user-facing error (test asserts absence), while the command/args context is kept.
- cmd/baha/dev_access.go zeroes the password buffer after rendering on all paths including --json (defer zeroBytes on the []byte form).
- The scrub helper is used by every compose stderr-capture site (grep witness: no remaining raw `fmt.Errorf("compose %s: %s"` with unsanitized message).

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding:** normal (auto-discovered) Go unit tests in internal/runtime and cmd/baha packages.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.


Hunt note: no container or compose project runs on the coordinator host; the leak-detection test uses a fake runtime command (or the named baha-docker/baha-podman hosts via existing native gates) and must be selected by the ordinary PR Go-unit path.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/dev_access.go`, `cmd/baha/dev_access_scrub_test.go`, `internal/apierror/scrub.go`, `internal/apierror/scrub_test.go`, `internal/runtime/compose_command.go`, `internal/runtime/compose_files.go`, `internal/runtime/compose_scrub_test.go`. Shared `scripts/pr-gate-coverage.json` remains reserved to 0428-351 and is not owned by this card.
- Shared files: docs/reference/cli.md and docs/reference/errors.md are shared with the sibling H-V45 cards (0428-321/322/323) - coordinate to avoid overlapping rewrites.

## Handoff

- Cast from bug hunt H-V45 (Funde->Karte-Pflicht), intake akte evidence/r28-welle6-2026-11-27/bughunt-hv45-cli-errors/intake-1.md, anchor develop 2a141387dbbaf24f52501a0f66f1abf61cf8fcda (verified live at intake). Unassigned; no branch or PR yet.

## Claim transfer — 2026-11-30

Flash verified CLAIM_READY for w424-0428-324-scrubfresh (session bfc4e998), live and working; mission matches 0428-324 and base is current origin/develop `5d7386ffed`. GO follows this published claim. The previous w419 worktree, PR and incorrect-identity commits remain preserved as historical evidence; this fresh lane rebuilds from the current base with its own Git identity.


## PO disposition — clean rebuild and coverage dependency — 2026-11-30

PR #1907 at `8224ac20f1cf5aa1c96048591f9e8c8bb4e9536a` is preserved as historical evidence and is not a qualification candidate because its commit history has a foreign-author implementation commit and an unauthorized catalog-only commit. No history rewrite, cherry-pick, or reuse of that branch as the merge candidate.

Rebuild the same card from current `develop` in a fresh isolated worktree and new branch with verified lane-local identity. Reimplement only the card's product files and focused tests. Do not edit `scripts/pr-gate-coverage.json` until 0428-351 lands; then add this card's own exact rows to the new candidate and qualify the resulting exact head. No local tests.

The current w424 tree was prepared from the contaminated branch, so it is not a valid CLAIM_READY for this rebuild. Flash must submit a fresh CLAIM_READY for an isolated worktree rooted at current `origin/develop`, including session, branch, exact base/head, lane-local identity and clean porcelain. Luna then republishes the active claim before Flash GO.

No acceptance or merge for PR #1907. Exact-head Hosted qualification and independent review are required for a clean replacement candidate.

PO h629 decision published in evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md.

PO h629 decision published in evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md.

Flash verified fresh CLAIM_READY from w424-0428-324-scrubfresh on isolated rebuild branch lane-0428-324-rebuild based on current develop 5d7386ffed, empty porcelain and verified effective lane identity. Live API now reports the session isWorking=true. Prior contaminated #1907 candidate remains preserved and excluded; Flash may issue GO.

## PO disposition — preserved idle handoff — 2026-11-30

Flash has created a read-only handoff package under `coordinator/evidence/handoff-2026-11-30-sicherung-w424/` with porcelain, tracked patch, four new files, base SHA and checksums. The current live API reports w424 working again, so keep this same card active and continue the assigned commit/push/Hosted-CI handoff. Preserve the original unclean worktree; do not clean it, edit the reserved catalog, or assign a second lane. Local test execution remains a recorded policy deviation and cannot satisfy acceptance. Full receipt: [656/657 disposition](../evidence/r29-welle6-2026-11-30/0428-325-324-355-disposition.md).

2026-11-30 PO-Entscheidung zu Handoff 666: Abdeckungszeilen nur für internal/runtime/compose_command.go, internal/runtime/compose_files.go, internal/apierror/scrub.go und cmd/baha/dev_access.go. Je Zeile ausschließlich source.gate.atomic.docker.data.capabilities und source.gate.atomic.podman.data.capabilities; keine breiteren oder Full-Matrix-Surfaces. Testdateien werden nicht als zusätzliche Quellzeilen aufgenommen. PR #1911 Head f2be7d04655465e4138250ee9988f95e62344e4e bleibt offen und unqualifiziert; #1907 bleibt historischer, kontaminierter Kandidat und wird nicht wiederverwendet. Nach #1901: normalen Forward-Merge von origin/develop, nur die vier eigenen Zeilen ergänzen, Planner-Auswahl validieren, erforderliche Hosted-Gates am exakten neuen Head laufen lassen. Da die Karte bis dahin auf die Katalogabhängigkeit wartet, darf Flash w424 nach gesichertem Handoff freigeben und nur auf eine andere konfliktfreie, tatsächlich ausführungsreife Karte setzen.

2026-12-02 PO-Abgleich: keine Live-Session w424. #1901 ist weiterhin OPEN; #1911 steht weiterhin auf f2be7d04655465e4138250ee9988f95e62344e4e, #1907 bleibt historischer Kandidat. Ghost-Owner entfernt. Keine neue Lane bis 0428-351 die gemeinsame Datei freigibt.

2026-12-02 PO disposition: Ghost-Owner w424 entfernt. #1907 bleibt historisch/contaminiert; kein Wiederverwenden. Keine neue Lane bis 0428-351 die gemeinsame Datei freigibt.


## Queue disposition — 2026-12-02

The clean replacement PR #1911 must wait for 0428-351 to release the shared scripts/pr-gate-coverage.json row reservation. Product and test paths are disjoint, but this card is explicitly held until the shared catalog can be integrated in the same PR. Keep existing #1911 and its worktree preserved; this is a dependency hold, not an acceptance or a new worker task.

## Preserved dependency record

The clean replacement PR #1911 must wait for 0428-351 to release the shared scripts/pr-gate-coverage.json row reservation. Product and test paths are disjoint, but this card is explicitly held until the shared catalog can be integrated in the same PR.
