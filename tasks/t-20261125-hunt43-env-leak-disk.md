---
id: t-20261125-hunt43-env-leak-disk
card_number: 0428-316
card_short_title: hunt43-env-leak-disk
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: active
kanban_lane: active
kanban_summary: Prevent secret-bearing ambient process environment values from being expanded into Podman Quadlet service .env files or passed…
kanban_title: 0428-316 · hunt43-env-leak-disk
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1883"]
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1883", "https://github.com/mcpdev80/baseharbor/actions/runs/46793991990", "https://github.com/mcpdev80/baseharbor/actions/runs/47577085763", "https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209"]
merge_heads: ["mcpdev80/baseharbor#1883@36738cb61b4dd7557b91c0d3bca962b1357e3209"]
active_pr: 1883
head_sha: 9bba29c6c6428152ce7183f978fb0d40f798c80e
progress_source: symphony
---

- [ ] t-20261125-hunt43-env-leak-disk · 0428 hunt H-V43: hunt43-env-leak-disk #task #release/v0-4-28 #status/active #view/active #kind/task
    <!-- generated:card -->
    **PR:** [baseharbor#1883](https://github.com/mcpdev80/baseharbor/pull/1883)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1883), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46793991990), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/47577085763), [proof 4](https://github.com/mcpdev80/baseharbor/commit/36738cb61b4dd7557b91c0d3bca962b1357e3209)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Priority:** not set  
**PRs:** [baseharbor#1883](https://github.com/mcpdev80/baseharbor/pull/1883)  
**Source:** 
<!-- /generated:links -->

## Goal

Prevent secret-bearing ambient process environment values from being expanded into Podman Quadlet service `.env` files or passed wholesale to Docker Compose. Preserve documented and explicitly configured runtime inputs while making unapproved inherited values unavailable to both runtime paths.

## Disposition and source

FUND-A (HIGH) and FUND-B (MEDIUM) from H-V43 are tracked together here because both arise from the same unfiltered ambient-environment inheritance, with separate Podman and Docker sinks and acceptance checks. The evidence extends the earlier H-V43 FUND-2/FUND-3 observations with the exact Podman plaintext file write and the Docker subprocess path.

FUND-C (LOW, `BASEHARBOR_RUNTIME_IMAGE` YAML injection) is not tracked by this card: the hunt documents an operator-supplied override but does not establish an untrusted source or privilege boundary. Its disposition is recorded in PR #134 and the hunt evidence.

## Scope

- In scope:
  - Podman Quadlet: bound values collected from `os.Environ()` and substituted by `quadletComposeEnvironment` / `expandQuadletComposeString` before `quadletRenderServiceEnvironment` writes service `.env` files.
  - Docker Compose: bound the ambient environment assembled by `mergeProcessEnvironment`, `commandEnvironment` and `runtimeCommandEnv` in `internal/runtime/compose_files.go`, `internal/runtime/docker_engine.go` and `internal/runtime/command_env.go`; add focused coverage in `internal/runtime/compose_files_test.go` and `internal/runtime/command_env_test.go`, `internal/runtime/docker_engine_test.go` (PO-Nachtrag: exakt die betroffene Test-Fixture).
  - Define and document the explicitly supported environment inputs for both paths; preserve those values and project-level configuration that is intentionally supported.
  - Prevent arbitrary ambient secrets and unrelated inherited values from reaching generated service files or the Compose child/container environment.
- Out of scope:
  - `BASEHARBOR_RUNTIME_IMAGE` YAML-input validation (FUND-C; no tracking disposition).
  - Product consent, authentication or authorization behavior.
  - An unrelated environment-variable registry or broad configuration redesign.

## PO-Nachtrag — 2026-12-02

Die Nacharbeit umfasst zusätzlich ausschließlich `internal/runtime/docker_engine_test.go`: `TestBoundDockerAllCommandPathsIgnoreChangedAmbientContext` bezieht `CALL_LOG` aus der ambient environment und scheitert unter der korrekten gefilterten Child-Umgebung. Fixture so anpassen, dass der Logpfad explizit in das Mock-Skript gelangt; keine Produktsemantik ändern. Die bisherige lokale Testausführung von w563 war entgegen Hosted-only-Regel und ist keine Evidence. PR #1883 bleibt offen und unqualifiziert; vorhandene Podman-/Docker-Beiträge und der w563-Worktree bleiben erhalten.

## Acceptance

- Podman regression: set an ambient secret sentinel and render a Compose environment that references it; the resulting service `.env` and generated Quadlet files must not contain the secret. An explicitly supported non-secret input must still render as documented.
- Docker regression: set an ambient secret sentinel and invoke the existing Compose command-environment path; the unsupported value must not be inherited by the child or reach the container, while explicitly supported inputs remain available.
- Positive and negative tests cover both runtime paths independently; do not infer Docker behavior from Podman or vice versa. Keep current 0700 directory / 0600 file protections intact.
- The supported-input policy is explicit in code/tests and fails closed for unapproved ambient values; no diagnostic emits secret material.
- Documented/project-configured Compose behavior that is intentionally supported remains compatible. Any behavior change is covered by a focused regression.
- No consent/auth/authorization changes and no unrelated runtime redesign.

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

- Owned files or areas: `internal/runtime/compose_files.go`, `internal/runtime/compose_files_test.go`, `internal/runtime/docker_engine.go`, `internal/runtime/command_env.go`, `internal/runtime/command_env_test.go`, `internal/runtime/docker_engine_test.go` (PO-Nachtrag: exakt die betroffene Test-Fixture).
- Do not rewrite the completed Podman FUND-A files in `internal/providers/runtime/podman/`; preserve that contribution in the same PR.
- Shared files: `scripts/pr-gate-coverage.json` is reserved by active 0428-293; do not edit it until w545's handoff. After that handoff, check whether these paths need source rows and coordinate the exact additive rows on PR #1883. No `.github/**` changes unless an existing task explicitly owns the exact trigger path.

## Handoff

- 2026-11-27 w396-0428-306-goldenhelp: candidate published. Branch lane-0428-316-envleak-disk, head 66ed3680343b36d6dfff855892867d3c99f349c8 (single commit on develop 6944e8761a, ancestry-proven), PR https://github.com/mcpdev80/baseharbor/pull/1883 (ready, non-draft). Fix: ambient-resolved service-environment entries no longer persist in the on-disk Quadlet {service}.env file; they project as valueless Environment=KEY unit lines (podman resolves from the systemd unit environment; verified via quadlet generator dryrun + `podman run --env`). Guard tests: TestRenderComposeProjectQuadletsKeepsAmbientSecretOutOfEnvFile, TestComposeEnvSequenceFormKeepsAmbientReference (package auto-discovery; sources map to atomic/podman/lifecycle BASE rows, no catalog change).
- Test -> check -> trigger: podman package unit tests -> PR · Validation · runtime-provider-package-tests + Go unit shards -> draft/ready PR + pushes -> run 46026622055 SUCCESS (draft-routing witness), 46027591218 + 46029743268 (full selected, same exact head, second via authorized close+reopen) green on ALL unit/contract/validation gates; both fail ONLY the native podman lifecycle gate.
- Known external blocker for the native gate: identical failure signature in the demo-fixture candidate-consent recording step (Error: record deployment before mutation: ... --confirm-candidate); this lane's diff is confined to internal/providers/runtime/podman (zero overlap with cmd/baha consent code). Open PR #1884 (card 0428-292, head 734707abf4) is the consent-path fix. Plan: after #1884 merges, merge origin/develop into the lane branch and rerun the pair on the new exact head.
- Evidence: evidence/2026-11-27/0428-316/akte.md (full run witnesses, failure triage, runtime-semantics probes, path-hygiene note).

- Current state, branch, PR and evidence links. Newest first.

run-zeugen: 46027591218 + 46029743268 (same-head pair) scheitern identisch am native atomic/podman/lifecycle gate (consent-recording, #1884); alle unit/validation gates gruen auf exact head 66ed368034; Preedenz: rotes Pflicht-Gate = wait mit run-zeugen

## Historical evidence disposition — 2026-11-30

Historical evidence [Plan PR #272](https://github.com/mcpdev80/baseharbor-plan/pull/272) was independently reviewed and merged as `afe4e074041c75ae404da0c1c35fb69a9db99704`; its Plan validation passed. It records the earlier failure on product PR #1883 and the #1884 dependency; it does not qualify or merge the product change. Keep the product card open until its own acceptance is met.

## Preserved two-runtime scope and historical evidence — 2026-11-30

The substantive Podman FUND-A and Docker FUND-B goal, scope and acceptance were restored from Plan #135 without altering this card’s current owner, wait state or later handoffs. The original investigation from Plan #134 is preserved at [w331 historical evidence](../evidence/2026-11-27/w331-0428-316-hunt43envleak/hunt43-env-leak-disk.md). FUND-C is not included absent a demonstrated untrusted source or privilege boundary. Product PR #1883 currently addresses the Podman path and is not accepted; Docker FUND-B remains separately required.

Plan PRs [#135](https://github.com/mcpdev80/baseharbor-plan/pull/135) and [#134](https://github.com/mcpdev80/baseharbor-plan/pull/134) were closed after their substantive two-runtime acceptance and original investigation were preserved on main. Their original heads and branches remain available. These historical Plan closures do not accept #1883 or the outstanding Docker work.

PO zu Handoff 2436: w557-Bericht bestätigt, dass PR #1883 nur Podman-FUND-A enthält; Docker-FUND-B und dessen eigene Regression fehlen weiter. Claim w396 ist historisch und freigegeben. Folgearbeit bleibt in PR #1883 und umfasst nur Docker-Umgebungspfad (mergeProcessEnvironment, commandEnvironment, runtimeCommandEnv), fokussierte Docker-Tests und erforderliche CI-Abdeckung; Podman-Fix nicht duplizieren. #1884-Gate wird separat verfolgt; kein Produkt-Accept bis beide Runtimepfade und Hosted-Nachweise erfüllt sind.


## Luna-Disposition — remote-head reconciliation — 2026-12-02

Der externe Urheber des aktuellen PR-Branches ist ungeklärt; keine Zuschreibung. GitHub zeigt PR #1883 weiterhin auf `66ed3680343b36d6dfff855892867d3c99f349c8`. Im erhaltenen sauberen Worker-Worktree liegt `9bba29c6c6428152ce7183f978fb0d40f798c80e` mit Parent `d59253e43ab600a24705e0f70c8d3045d8e08767`, dessen Parent `66ed3680343b36d6dfff855892867d3c99f349c8` ist. Damit ist der Remote-Head nachweislich Vorfahr des vollständigen FUND-A+B- plus Fixture-Fix-Kandidaten; ein normaler Fast-forward auf denselben PR-Branch ist möglich. Auftrag: unmittelbar vor Push Remote-Head erneut prüfen, nur normalen Fast-forward ausführen, bei jeder Abweichung stoppen; kein Force/Reset. Der lokale Testlauf des Workers ist eine Prozessabweichung und keine Evidence. Nach Zustellung Hosted CI am exakten Head und frische unabhängige Review.


## PO disposition — 2026-12-02

PR #1883 remains unaccepted. At head `9bba29c6c6428152ce7183f978fb0d40f798c80e`, Hosted run `46793991990` failed `PR Selected Checks`: trusted `scripts/pr-gate-plan.py` reports the three changed runtime source paths as uncataloged. Keep the candidate and existing worktree; do not merge. The same PR still needs the exact additive source rows in `scripts/pr-gate-coverage.json` after the active 0428-293 reservation is released and its current holder is verified. The 0428-316 card's historical reservation note names w545; current published 0428-293 owner is w562, so Flash must verify the live reservation before assigning this shared-file change. No `.github/**` change is authorized by this disposition.

## Development reset disposition

PR #1883 needs a corrected Trusted Plan route and fresh qualification before acceptance review.

<!-- public-finding:begin -->

## Prüfbefund

- PR #1883 verified merged 2026-12-06 (merge 36738cb61b4d, head 76b289445d8d; records.json merge witness present). CI at the exact head 76b289445d8d is green (PR Selected Checks success, native/docker + native/podman data-capabilities success, 44 check-runs). No independent APPROVE exists for this head, and the review-service queue will not dispatch a new independent review for a merged (closed) PR, so the Plan-closeout `review_approved` gate cannot be satisfied. PR Selected Checks ran but the podman lifecycle gate is skipped (external #1884 consent blocker), and Docker FUND-B is still separately required. Merge confirmed without review; acceptance not established.

<!-- public-finding:end -->
