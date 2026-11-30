---
id: t-20261125-hunt47-version-gate-error-surface
card_number: "0428-351"
card_short_title: "version gate recovery text"
type: bug
areas: [cli, deployment]
release: v0.4.28
version: ""
parent: ""
owner: w453-0428-351-folge
kanban_status: wait
kanban_lane: wait
kanban_summary: Every exact-equality state version gate says which way the mismatch goes (state older than this binary / written by a newer…
kanban_title: 0428-351 · version gate recovery text
priority: low
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1901]
sources: []
blocker: ""
wait_reason: "Read-only Writer-Beweis läuft; vollständige CLAIM_READY-Prüfung und Flash-GO stehen aus. Keine Produktänderungen bis Claim-Publikation und GO."
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go", "https://github.com/mcpdev80/baseharbor/actions/runs/46311565846", "https://github.com/mcpdev80/baseharbor/actions/runs/46391594581", "https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/.github/workflows/ci.yml#L414-L416", "https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/scripts/ci-runtime-reset.sh#L238-L250", "https://github.com/mcpdev80/baseharbor/actions/runs/46422139472", "https://github.com/mcpdev80/baseharbor/actions/runs/46445987751", "https://github.com/mcpdev80/baseharbor/actions/runs/46473826327", "https://github.com/mcpdev80/baseharbor/actions/runs/46473826844"]
  - https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go
  - https://github.com/mcpdev80/baseharbor/actions/runs/46308153337
---

- [ ] t-20261125-hunt47-version-gate-error-surface · 0428 hunt H-V47: all state version gates emit directionless 'unsupported version' errors with no next-action; too-new config breaks unrelated surfaces #task #release/v0-4-28 #status/wait #view/wait #area/cli #area/deployment #kind/bug
    <!-- generated:card -->
    **Owner:** w453-0428-351-folge · **Priority:** low  
    **PR:** [baseharbor#1901](https://github.com/mcpdev80/baseharbor/pull/1901)  
    **Waiting:** Read-only Writer-Beweis läuft; vollständige CLAIM\_READY-Prüfung und Flash-GO stehen aus. Keine Produktänderungen bis Claim-Publikation und GO.  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46311565846), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46391594581), [proof 4](https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/.github/workflows/ci.yml#L414-L416), [proof 5](https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/scripts/ci-runtime-reset.sh#L238-L250), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46422139472), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/46445987751), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46473826327), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/46473826844), [proof 10](https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/46308153337)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Required by:** [t-20261125-hunt47-deleted-deployment-dangling-binding](t-20261125-hunt47-deleted-deployment-dangling-binding.md), [t-20261125-hunt47-write-stamp-json-version](t-20261125-hunt47-write-stamp-json-version.md), [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md)  
**Owner:** w453-0428-351-folge  
**Priority:** low  
**PRs:** [baseharbor#1901](https://github.com/mcpdev80/baseharbor/pull/1901)  
**Source:** 
<!-- /generated:links -->

## Summary

Every exact-equality state version gate says which way the mismatch goes (state older than this binary / written by a newer BaseHarbor) and what to do next.

## Scope

- In scope:
  - The gate list (all emit bare `unsupported … version %d`): `internal/deployment/target.go:19` + `:331`/`:397` (config), `internal/capability/registry.go:16`/`:395`, `internal/hosttrust/hosttrust.go:20`/`:404`, `internal/externalprovider/store.go:16`/`:46`, `internal/runtime/control_plane_credentials.go:132-155`, `internal/application/backup_metadata.go:16`/`:48`, `internal/application/update_metadata.go:14`, `internal/application/recovery_metadata.go:16`, `internal/devgateway/gateway.go:23`/`:618`, `internal/exposure/caddy.go:25`/`:330`, `internal/serviceaccess/pki.go:525`. Model: the typed `SharedBackendStateVersionMismatch{Found, Expected}` (internal/application/shared_backends.go:19-37, shared_backends_state.go:31-33).
  - A numeric comparison carrying found vs supported through to the CLI error surface, with two messages: "written by an older BaseHarbor → see the upgrade notes" vs "written by a newer BaseHarbor → run the newer release (rollback is unsupported)".
  - Intake-confirmed hard case: with `version: 2` config.yaml, `baha status` in a repo prints `Error: inspect repository: repository inspection size limit exceeded: more than 67108864 bytes of relevant files` — the config wall degrades into a false repository verdict; status-family commands must surface the version error itself.
  - Add the twelve source-to-runtime-gate rows required by trusted-base candidate coverage in `scripts/pr-gate-coverage.json`: `internal/application/backup_metadata.go`, `internal/application/recovery_metadata.go`, `internal/application/update_metadata.go`, `internal/capability/registry.go`, `internal/devgateway/gateway.go`, `internal/exposure/caddy.go`, `internal/externalprovider/store.go`, `internal/hosttrust/hosttrust.go`, `internal/runtime/control_plane_credentials.go`, `internal/serviceaccess/lifecycle.go`, `internal/serviceaccess/pki.go`, and `internal/shared/version_mismatch.go`. Use the trusted diagnostic surfaces and verify the matching tests/gates. Add rows only; do not remove or weaken existing coverage.
  - Fix source formatting reported for `cmd/baha/target.go`; preserve the current integration merge commit unless develop advances.
- Out of scope:
  - Actually implementing any v1→v2 migration (0428-341/342); self-update version-string coupling (0428-346).

## Acceptance

- A shared typed mismatch (or reused `SharedBackendStateVersionMismatch` pattern) powers all gates listed above; no gate prints a directionless message.
- Read-only commands with a newer-than-binary config print the version problem and next-action, never the repository-inspection error (status/plan/list/doctor exercised).
- Table-driven unit test names each gate and asserts found/supported + direction appear (packages `internal/deployment`, `internal/capability` + CLI translation case).
- Every affected Go source has the exact additive coverage row and surfaces required by trusted-base candidate coverage; relevant positive selection and unrelated-path non-selection are demonstrated without changing workflow files or reducing existing checks.
- On the final exact PR head, `PR · Trusted Plan`, `PR · Source format`, all applicable selected runtime/test gates, and `PR Selected Checks` succeed.

## Required checks

- **Modified features:** existing gate tests (e.g. provider_registry_test.go:73 asserts the version-99 refusal) update to the new message contract.
- **New tests:** `TestStateVersionGatesNameDirectionAndNextAction` (table across gates); auto-discovered unit lane.
- **CI integration and mapping:** no `.github/**` change. Touched Go packages select the Go unit lane; the additive source rows in `scripts/pr-gate-coverage.json` map runtime surfaces identified by trusted-base validation.
- **Mapping selection proof:** validate positive selection of the affected surfaces and non-selection for an unrelated path; preserve all existing applicable checks.
- **Hard acceptance gate:** SHA -> test ID -> gate -> run URL.

## Dependencies and file ownership

- Owned files or areas: the gate sites listed above + a small shared error helper.
- Shared files: the CLI translation in `cmd/baha/app_context.go` is also touched by 0428-342; land this card after that one or coordinate hunks.

## Handoff

- Cast from hunt H-V47 (akte `evidence/r28-welle6-2026-11-27/bughunt-hv47-upgrade-migration/`, origin/main 59a288736, anchor develop 99d9ddebc). BF-47-7 tail + BF-47-8 first half + BF-47-9 clustered into this one error-surface card at intake: all line numbers RE-MEASURED at 99d9ddebc and hold (the akte's own line cites matched); the rollback-direction refusal with zero guidance (BF-47-9) is the same code shape as the forward-compat wall (BF-47-7), so they get one card. Intake witnesses: version-2 config → `unsupported BaseHarbor config version 2` bare (target.go:331) AND, in a real repo, the misleading repository-inspection error above; the grep for `written_by|baseharbor_version|created_by` writers returns no production stamp site (BF-47-8 core) — the writer-stamp half is tracked in 0428-346.
- PR #1901 head `215a9807adc5ae7f8cfa0b6dbf5a71a5ca0cc5c0`; Hosted Run `46308153337` reports missing candidate coverage for the twelve paths listed in Scope and `gofmt` failure on `cmd/baha/target.go`. The integration merge commit already contains the PR head; correct formatting rather than adding a redundant merge. Keep unmerged until all required gates pass on the final head.
- Current state, branch, PR and evidence links. Newest first.


## Recovery provenance

Restored from original carrier `a47da84b82f2fd10294c934944566d4d935c61a1`; original blob `1eb4938b2204b83ebdd760e9123d1aec618dbffa`. Its source card number `0428-345` collided with the live main allocation for `t-20261128-hunt48-refresh-public-api-ownership-map`. Reallocated to verified-free `0428-351` due to the double allocation in the force-regression window. Stable task ID remains `t-20261125-hunt47-version-gate-error-surface`; dependent task IDs and links are unchanged.

## PO impact-routing disposition — 2026-11-29\n\nDecision: approve a narrowly scoped, same-PR extension for the precise source-impact classification required by the current Owner CI rule. PR #1894 has merged at develop commit `5d7386ff`; its planner files no longer have a parallel open-PR conflict. Keep PR #1901 open and unaccepted until all required gates pass.\n\n- Extend `scripts/pr-gate-plan.py` only for the exact unresolved paths reported by run [46311565846](https://github.com/mcpdev80/baseharbor/actions/runs/46311565846): `internal/application/backup_metadata.go`, `internal/application/provider_registry_test.go`, `internal/application/recovery_metadata.go`, `internal/application/update_metadata.go`, `internal/capability/registry.go`, and `scripts/pr-gate-coverage.json`.
- Add focused regressions in `scripts/test_pr_gate_plan.py` for each path’s selected checks and at least one unrelated path’s non-selection. Reuse and preserve all existing trusted checks and the additive surface rows already in this PR.
- Do not add directory-wide `internal/application/*` or `internal/capability/*` fallbacks, generic catch-all routes, `.github/**` changes, or new runtime gates without a path-specific evidence basis. The catalog-file change should select its relevant trusted CI/planner validation, not native runtime checks merely because the catalog changed.
- Run 46311565846 also fails `PR · Validation · ci-executor-tests` at `test_deleted_source_with_base_cataloged_sibling_resolves_planner_green` (`scripts/test_pr_ci_fallback.py:230`, `ValueError not raised`). That test is present on develop after PR #1894; it is a separate Owner-scope follow-up recorded on 0428-355. Do not absorb that unrelated fix into PR #1901. This red required check continues to block acceptance until resolved.
- For each exact path, document the impact rationale and exact existing gate/test IDs in the handoff. Hosted CI must rerun the affected checks on the final SHA, and the independent review must review that SHA.


## PO disposition — reserved catalog write set — 2026-11-30

Keep PR #1901 within the card's existing scope: its twelve exact source rows and version-gate implementation/tests. Do not absorb 40 unrelated rows for #1905/0428-323, 2 for #1908/0428-294, or 56 for #1907/0428-324. Those are independent card requirements and will be added by their respective existing PRs after this shared catalog write set is released by landing #1901. Keep 0428-323 and 0428-294 waiting; their exact heads need their own rebase, row additions, Hosted qualification and independent review. See `evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h629-catalog-and-clean-rebuild-decision.md`.

## PO disposition — worktree identity and unverified payload — 2026-11-30

w417 may correct only the branch worktree's local Git identity to its verified lane identity and continue this same card, preserving the isolated backup and every uncommitted change. Do not rewrite or cherry-pick history. Reconcile catalog edits row-by-row against the twelve authorized source paths before staging; preserve unexplained lines unstaged. The reported `+78` payload and `w417-351-scope-diff` artifact are not yet in the handoff ledger, so they are not authorized for transfer. PR #1901 remains open and unqualified; it is behind `develop`, so integrate with `git merge origin/develop` and normal push, then obtain exact-head Hosted CI and independent review. Full decision/evidence: [h645/h646 disposition](../evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h645-646-worktree-identity-disposition.md).

## PO disposition — exact test-path mapping and scope boundary (Handoffs 672/673, 2026-11-30)

The four new version-gate test files are authorized as same-card coverage registrations, in addition to the twelve production source rows: `cmd/baha/config_version_two_status_test.go`, `internal/deployment/config_version_gate_test.go`, `internal/shared/version_gate_direction_test.go`, and `internal/shared/version_mismatch_test.go`. Each may have one exact component row with only the existing Docker and Podman `data.capabilities` surfaces (`runtime_specific: false`). Flash reports that without these precise rows the trusted classifier rejects these changed test paths as `runtime_unowned`; this is a task-bound test-routing prerequisite, not permission for broader surfaces or a package wildcard. The previously authorized `internal/application/provider_registry_test.go` row remains exact to the 2026-11-29 routing disposition.

The current remote candidate diff does not add any entries to `packages[]`; the claimed six new scripts package rows are absent when comparing PR base `5d7386ff` with head `77547777`. No package rows are authorized by this decision. Remove the catalog components for unchanged `internal/apierror/error.go` and `internal/application/provider_registry.go`, and narrow the new `scripts/pr-gate-plan.py` path-specific branch to the changed `internal/application/provider_registry_test.go` path. Those unchanged production files are not part of the exact changed-path routing approval. Keep all existing required CI running; do not cancel evidence runs. The resulting corrected exact head needs the required Hosted checks and independent review before acceptance.

Hosted evidence on head `77547777eac0ed571d2841fccbe76c9f258a456f`: Run 46380844865 is terminal FAILURE in `cmd/baha` unit tests (`TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases`, `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed`; both report target `company-dev` is not configured). Run 46380835051 remains in progress at last observation. The failure is unresolved and blocks acceptance; investigate it in this task and preserve both run records.

## PO disposition — terminal Run 46380835051 and forward correction (Handoff 692, 2026-11-30)

Run [46380835051](https://github.com/mcpdev80/baseharbor/actions/runs/46380835051) is terminal FAILURE on exact head `77547777eac0ed571d2841fccbe76c9f258a456f`. Flash reports a different failure signature from 46380844865: `pr-planner-tests` unresolved-versus-resolved (2 failures) and candidate-added legacy-runtime-impact coverage; `validate` was green in this run, so the company-dev unit-test failure did not reproduce here. The `ci-executor-tests` failure is on the pre-#1910 baseline and is superseded by successful exact-develop evidence after #1910; preserve it as historical run evidence, not as current product failure. w417 has a forward-commit correction mission on this same card: two authorized catalog-row removals, the approved narrow special-case correction, and disposition of the legacy-runtime-impact row; no package rows. Require the three reported red groups to be resolved or correctly classified, and obtain exact-head Hosted gates and independent review before acceptance. Keep card active under w417; no acceptance or merge.

## PO disposition — exact coverage unblock for 0428-343 (Handoff 699, 2026-11-30)

Run [46386762945](https://github.com/mcpdev80/baseharbor/actions/runs/46386762945) on PR #1914 head `381f937f3305f314a414cc3df97ac8080c3cfd06` fails Trusted Plan and PR Selected Checks on the two changed sources `internal/apierror/error.go` and `internal/runtimeresourceapi/handler.go`; the trusted diagnostic gives exact IDs and surfaces for both. Authorize exactly these two additional source rows in the existing shared-catalog PR #1901, using only the diagnostic-provided Docker and Podman `data.capabilities` surfaces and path-specific selection proof. This is a bounded, same-PR correction to unblock the current changed source files; no wildcard or `packages[]` rows. The separate develop files `cmd/baha/dev_hosts.go` and `internal/development/pinned_git_archive.go` are present but were not named by this failure and are not authorized by this decision. 0428-343/#1914 waits on #1901 landing and must then rerun applicable Hosted CI on its exact updated head; no acceptance or merge until required gates and review pass.

## PO disposition — repeated unit-test failure signature (Handoff 676, 2026-11-30)

Flash reports that the same two `cmd/baha` status-dashboard tests failed in Run 46330936924 on unrelated PR #1909 at head `82d6371e3b597827a6d8497951e8979ba3227c1d`. This cross-PR recurrence makes a pre-existing runner/test-isolation problem more likely than a 0428-351-specific regression, but does not prove the cause. Do not change product code solely from this signature. The red Hosted evidence still blocks acceptance. Let the in-progress exact-head Run 46380835051 terminate; if no valid passing exact-head `validate` result exists afterward, rerun only the affected failed `validate` coverage on `77547777eac0ed571d2841fccbe76c9f258a456f` with the cross-PR recurrence recorded as the reason. The lane that triggers the rerun must observe it to terminal and record the run ID/outcome.

## PO disposition — recurring validate signature — 2026-11-30

PR #1901 remains open at exact head `89b9c755a6d2b04553d75d04074d09ef4ee62880`. Hosted run [46391594581](https://github.com/mcpdev80/baseharbor/actions/runs/46391594581) completed FAILURE on that exact head; `validate` is the failing job. The reported `company-dev` signature at `app_perses_cli_test.go:506/563` has recurred on three PR heads. Treat this as evidence for a runner/fixture hypothesis only; it does not establish root cause. Keep w417's same-card investigation read-only and require exact failing assertions plus a comparison against `develop`. No product or runner change is authorized by recurrence alone; report any out-of-card dependency as a QUESTION. The required Hosted gates remain red, so no acceptance or merge.

## Read-only isolation evidence — 2026-11-30

Run [46391594581](https://github.com/mcpdev80/baseharbor/actions/runs/46391594581) on #1901 head `89b9c755a6d2b04553d75d04074d09ef4ee62880` fails `TestBahaStatusDatabaseDashboardsExposesUnavailableDatabases` and `TestBahaStatusDatabaseDashboardsUnverifiedTargetFailsClosed` at initial resolution because target `company-dev` is not configured. The `app_perses_cli_test.go` and `target_test_helpers_test.go` blobs are byte-identical between this candidate and develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`; both failing tests use target resolution without the explicit `configureTestTarget`/target-environment isolation visible in the neighboring `TestBahaStatusPersesNotConfiguredWhenUnselected`. `effectiveTarget` reads `BASEHARBOR_TARGET`, and another integration helper sets that process variable. #1901 does change `target.go`, but its diff adds classification only for a config version-mismatch error; it does not directly alter the missing-target branch. These facts support a fixture-isolation hypothesis; they do not prove which earlier test leaked state or substitute for a focused reproduction. No tests, fixes, reruns or worker interventions were performed by this read-only analysis.

Independent read-only follow-up agrees the two failing dashboard tests do not establish a test-local target fixture. Existing `configureIsolatedTestTarget(t)` clears `BASEHARBOR_TARGET`, `BASEHARBOR_STATE_DIR` and `BASEHARBOR_ENV` and creates an isolated target; using it in each affected test is a concrete test-only candidate, subject to focused reproduction and review. The logs do not identify whether `company-dev` came from the host or a prior test, so the exact leak source remains unproven. No product/test edits or CI runs were made by this assessment.

PO recheck 2026-11-30: do not accept the runner-persistent-version-2 diagnosis. Exact Run 46391594581 at head 89b9c755a6d2b04553d75d04074d09ef4ee62880 reports target "company-dev" is not configured, not unsupported config version 2. The same job logged Reset persistent runner state as full dedicated-runner cleanup; current develop scripts/ci-runtime-reset.sh:238-250 removes the XDG baseharbor config path on full cleanup. The evidence cites ci.yml:390, but the unit test is at .github/workflows/ci.yml:414-416. Local reproduction is not Hosted qualification and does not match the observed error. Root cause remains unresolved; require exact environment/test-fixture trace before product or Owner-scope changes. No acceptance or merge.

## PO root-cause evidence review — 2026-11-30

Run [46391594581](https://github.com/mcpdev80/baseharbor/actions/runs/46391594581) fails `validate` at exact PR head `89b9c755a6d2b04553d75d04074d09ef4ee62880`; the two dashboard tests report `target company-dev is not configured`, not `unsupported BaseHarbor config version 2`. The same run logged the reset as `full dedicated-runner cleanup`; current develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` calls `go test ./...` at `.github/workflows/ci.yml:414-416`, and `scripts/ci-runtime-reset.sh:238-250` removes the BaseHarbor XDG config tree for an unscoped full cleanup. The worker's report cites `ci.yml:390`, which is the documentation-validation step, and its local version-2 reproduction does not match the Hosted error or establish qualification. Root cause remains UNKNOWN. Recheck the exact test fixture and inherited `BASEHARBOR_TARGET`/XDG state with a file:line chain and compare against the exact Hosted logs before proposing any product or Owner-scope change. No acceptance or merge.

PO Handoff 770 disposition: accept the FINAL read-only root-cause chain as sufficient to start a same-card test-isolation fix. Run 46391594581 and unrelated PR #1909 run 46330936924 reproduce identical `company-dev` failures on different runners; source trace shows dashboard tests resolve process-default config while sibling cmd/baha tests persist defaults without XDG isolation. This is a cmd/baha test-harness defect, not v2 config or runner reset. Continue existing PR #1901 only: identify the exact preceding writer under the natural Docker test order, isolate the minimal fixture/config paths, and add a regression in Hosted CI. Write-set may include only the affected cmd/baha test/fixture files required to isolate XDG_CONFIG_HOME and BASEHARBOR_TARGET; preserve the version-gate contract and fail-closed ResolveTarget behavior. No .github/**, catalog expansion, runner change, or unrelated production behavior. Require forward-only integration, same PR, own exact-head Hosted run to terminal, independent review; no acceptance/merge. Full root-cause dossier: coordinator/evidence/handoff-2026-11-30/w439-351-rootcause2.md.

PO Handoff 781: Flash verified w441-0428-351-testfix identity from its fresh worktree: `--show-origin` name/email match w441 and porcelain is empty at candidate base `89b9c755a6d2b04553d75d04074d09ef4ee62880`. The lane is working Mission step 1; preserve the published narrow test-isolation scope. No code candidate, CI qualification, acceptance, or merge is implied yet.

PO-Entscheidung nach Handoff 840 (2026-11-30): Flash meldet Commit 40806ae6599da267a37bd4481f2026798996741e auf PR #1901 Head; Remote-Metadaten und branch ls-remote stimmen überein. Run 46422139472 läuft auf exakt diesem Head. Worker-Übergabe/END fehlt noch; w441 muss den eigenen Run bis terminal beobachten und vollständige Evidence sowie Scope-Angabe mit file:line einreichen. Bis dahin bleibt die Karte active; kein Accept oder Merge. Keine zusätzliche CI-Anforderung aus dieser Meldung.

PO-Nachprüfung nach Handoff 840 (2026-11-30): Direkte GitHub-Abfrage zeigt Run 46422139472 auf exaktem Head 40806ae6599da267a37bd4481f2026798996741e weiterhin in_progress; zwei Selected Runtime-Jobs sind noch aktiv. pr-planner-tests und Candidate-added checks stehen derzeit failure, während cli-2 und weitere gemeldete Gates success sind. Die Worker-Übergabe 848 behauptet terminal, stimmt also noch nicht mit dem aktuellen GitHub-Zustand überein. Karte bleibt active; w441 muss den eigenen Run bis zum tatsächlichen terminalen Status beobachten und die Resultate/Evidence danach abgleichen. Kein Accept oder Merge.

PO-Entscheidung nach Handoff 858 (2026-11-30): w441s Test-Isolation-Slice ist sauber auf PR #1901 Head 40806ae6599da267a37bd4481f2026798996741e; cli-2 besteht und die company-dev-Regression ist behoben. Run 46422139472 ist completed/failure mit zwei roten Pflichtjobs: pr-planner-tests und Candidate-added checks. REQUEST-CHANGES, keine Abnahme. Die verbleibenden Pfade liegen in der bereits autorisierten präzisen Klassifikations-Erweiterung dieser Karte: internal/capability/registry.go, internal/application/provider_registry_test.go sowie die schmale Gate-Klassifikation für scripts/pr-gate-coverage.json und scripts/pr-gate-plan.py. Aktualisiere die stale Fail-Closed-Testannahmen für jetzt explizit abgedeckte Pfade und klassifiziere die geänderten Planner-Artefakte gezielt; kein catch-all, keine package-Wildcards, keine .github/**-Änderung und keine fremden Kartenzeilen. Der Catalog-Write auf scripts/pr-gate-coverage.json ist bis zur Freigabe durch w446/PR #1912 zu serialisieren; disjunkte Test-/Planner-Dateien können mit dokumentiertem Integrationsplan parallel vorbereitet werden. Keine Owner-Eskalation für diesen bereits genehmigten engen Scope; eskalieren nur bei Befund außerhalb dieser Pfade oder nötiger Owner-Datei. Nach Korrektur Pflichtgates am exakten Head grün und unabhängiges Review erforderlich.

PO-Entscheidung zu Run 46422139472 (Handoff 858/856/857, 2026-11-30): Der Test-Isolation-Slice von w441 ist fachlich bestanden, aber der PR-Kandidat bleibt wegen zwei roten Pflichtjobs unqualifiziert. REQUEST-CHANGES für denselben PR #1901; keine Owner-Eskalation, da die konkreten Routingpfade bereits durch PO-Entscheidungen 2026-11-29 und 2026-11-30 genehmigt sind. Korrigiere die stale Fail-Closed-Erwartungen in scripts/test_pr_gate_plan.py für internal/capability/registry.go, erhalte einen separaten ungemappten Sentinel, der weiterhin unresolved bleibt, und klassifiziere internal/application/provider_registry_test.go sowie die geänderten scripts/pr-gate-plan.py / scripts/pr-gate-coverage.json eng mit den passenden Planner-Gates. Keine catch-all-Regeln, package-Wildcards, fremden Kartenzeilen, .github/** oder neuen Runtime-Gates. scripts/pr-gate-coverage.json ist bis zum Commit/Release der aktiven #325-Lane exklusiv; parallel kann eine disjunkte Test-/Planner-Lane arbeiten, Catalog-Änderungen erst nach Freigabe. Danach alle betroffenen Hosted Pflichtgates auf dem exakten Head und unabhängiges Review. Keine Annahme oder Merge.

PO-Ergänzung nach Handoff 866 (2026-11-30): Die Catalog-Sperre gilt wieder, bis 0428-325 den vom Trusted-Plan-Gate angeforderten exakten Eintrag für cmd/baha/ux.go ergänzt, am neuen Head qualifiziert und die Datei freigibt. w447 darf währenddessen nur scripts/test_pr_gate_plan.py und scripts/pr-gate-plan.py bearbeiten; keine Änderung an scripts/pr-gate-coverage.json, bis neues Phase-C-Signal nach 0428-325-Release. Karte bleibt review bis w447s vollständiger CLAIM_READY geprüft und tatsächlicher Arbeitsbeginn freigegeben ist.

PO-Nachprüfung zu Handoff 870 (2026-11-30): CLAIM_READY 869 ist noch nicht publishbar: Worktree ist detached statt am PR-Branch lane-0428-351-vgateerr, und der Auftrag nennt Phase-C-Catalog-Zeilen, obwohl diese bis zum Abschluss der #325-Korrektur gesperrt sind. Kein Active/GO und keine Edits. Neue CLAIM_READY muss den richtigen PR-Branch am exakten Head 40806ae6599da267a37bd4481f2026798996741e belegen und den aktuellen Write-Set auf scripts/test_pr_gate_plan.py + scripts/pr-gate-plan.py begrenzen; Catalog danach separat nach Phase-C-Freigabe.

Luna-Disposition 2026-11-30: w448 ist laut Live-API busy, aber der freigegebene PR-Branch ist im geteilten Haupt-Checkout gebunden. Kein Eingriff in diesen Checkout. Fortsetzung nur im isolierten w448-Worktree auf einem eigenen Branch, gebunden an exakt c5a54b5d0f; anschließend normaler Push zum bestehenden PR-Ref und Hosted CI. Bisheriger Review REQUEST-CHANGES bleibt offen.

Claim 881 bestätigt erneut durch Flash: Branch lane-0428-351-vgateerr, HEAD 40806ae659, sauberer Baum; Live-API busy. Autorisiertes Write-Set bleibt scripts/test_pr_gate_plan.py und scripts/pr-gate-plan.py; kein Katalog-Edit, da scripts/pr-gate-coverage.json für #1912 reserviert ist.

PO-Korrektur zu Handoff 918: Die dortige Aussage „keine Klassifizierer-Erweiterung“ war zu eng und wird hiermit korrigiert. Die früheren publizierten Dispositionen zu Handoffs 858 und 840 autorisieren in derselben #1901-Karte die gezielte Planner-Klassifikation für den exakten Pfad internal/application/provider_registry_test.go sowie die geänderten scripts/pr-gate-plan.py und scripts/pr-gate-coverage.json; scripts/pr-gate-coverage.json ist nach der #325-Änderung freigegeben. Run 46445987751 ist terminal failure auf exakt 4b780b1ef9cb35e802fc3a5f6390baeeb91618b0; Log meldet diese zwei Coverage-Lücken. w447 darf im bestehenden Auftrag nur scripts/test_pr_gate_plan.py, scripts/pr-gate-plan.py und scripts/pr-gate-coverage.json ändern, mit gezieltem vorhandenen Planner-Gates und Regressionen. Keine Wildcards, package rows, fremden Pfade, .github/** oder neuen Runtime-Gates. Kandidat bleibt active; Pflichtgates und unabhängiges Review am neuen exakten Head bleiben erforderlich.

PO-Disposition zu Handoff 969, bestätigt durch Runs 46473826327 und 46473826844 auf Head 943ffa383def26e7337a364f557eeafc51097ddf. (1) PR Selected Checks (App 15368) ist ein Required-Check und blockiert wegen exakt fünf bereits durch die #351-Dispositionen vom 2026-11-29 sowie Handoffs 840/858 autorisierten Pfaden: internal/application/backup_metadata.go, internal/application/provider_registry_test.go, internal/application/recovery_metadata.go, internal/application/update_metadata.go und internal/capability/registry.go. Erlaubt sind nur diese exakten Planner-/Catalog-Zuordnungen und Regressionen in scripts/test_pr_gate_plan.py, scripts/pr-gate-plan.py und scripts/pr-gate-coverage.json, mit den bestehenden Docker/Podman data.capabilities-Gates; keine Wildcards, package rows, fremden Pfade, .github/** oder neuen Runtime-Gates. (2) Run 46473826844 war workflow_dispatch, nicht PR-Required-Check, reproduziert aber den bekannten company-dev-Testisolationsfehler in cmd/baha. Die test-only-Isolation im selben PR ist bereits durch Handoff 770 autorisiert: nur betroffene cmd/baha-Test-/Fixture-Dateien zum Isolieren von XDG_CONFIG_HOME und BASEHARBOR_TARGET, Produktionsverhalten unverändert. Vor Änderungen an einem noch unbestätigten Writer muss die Lane dessen exakte Datei:Zeile aus dem Hosted-Testverlauf bestimmen und in der CLAIM_READY nennen. Aktueller w447-Claim bleibt bis END auf dem bisherigen Drei-Dateien-Write-Set; keine Scope-Erweiterung unter diesem Claim. Nach END/Release neue vollständige Claim-Publikation für Folgearbeit; PR #1901 ist BEHIND, daher zuerst normal git merge origin/develop. Bei gemeinsamem scripts/pr-gate-coverage.json die qualifizierte source.cmd_baha_ux_go-Zeile von offenem #1912 erhalten und Änderungen nur seriell integrieren; keine Force-/Cherry-Picks. Danach exact-head Hosted Pflichtchecks und unabhängiges Review, kein Accept/Merge vor deren Erfolg.

PO zu Handoff 975: w447 END für Head 943ffa383def26e7337a364f557eeafc51097ddf ist durch Flash-Evidence belegt; beide Runs terminal, keine Abnahme wegen rotem Required PR Selected Checks und company-dev-Fehler im workflow_dispatch run. PR #1901 bleibt BEHIND. Live API bestätigt w453 busy im read-only Auftrag, aber CLAIM_READY und GO liegen noch nicht vor. Karte daher wait statt active; nach Writer-Beweis vollständigen Claim mit Branch, Head, Identität und exaktem erweitertem Write-Set prüfen. Keine Edits bis Flash-GO; danach zuerst normal origin/develop integrieren und die #325 Catalog-Zeile erhalten.
