---
id: t-20261125-hunt47-version-gate-error-surface
card_number: "0428-351"
card_short_title: "version gate recovery text"
type: bug
areas: [cli, deployment]
release: v0.4.28
version: ""
parent: ""
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: Every exact-equality state version gate says which way the mismatch goes (state older than this binary / written by a newer…
kanban_title: 0428-351 · version gate recovery text
priority: high
depends_on: [t-20261201-trusted-base-candidate-gate-routing]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1901]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go", "https://github.com/mcpdev80/baseharbor/actions/runs/46311565846", "https://github.com/mcpdev80/baseharbor/actions/runs/46391594581", "https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/.github/workflows/ci.yml#L414-L416", "https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/scripts/ci-runtime-reset.sh#L238-L250", "https://github.com/mcpdev80/baseharbor/actions/runs/46422139472", "https://github.com/mcpdev80/baseharbor/actions/runs/46445987751", "https://github.com/mcpdev80/baseharbor/actions/runs/46473826327", "https://github.com/mcpdev80/baseharbor/actions/runs/46473826844", "https://github.com/mcpdev80/baseharbor/actions/runs/46493412225", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-351-run-46508881423.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-351-gate1901-refresh.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46829744505", "https://github.com/mcpdev80/baseharbor/commit/645f220d1cb13192409869c7aa0d7d58e34832a0", "https://github.com/mcpdev80/baseharbor/actions/runs/47264268349", "https://github.com/mcpdev80/baseharbor/commit/e2d6abec6ee343a7acb40c553b129eba4c58620b"]
  - https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go
  - https://github.com/mcpdev80/baseharbor/actions/runs/46308153337
blocked_by: []
merge_heads: ["mcpdev80/baseharbor#1901@645f220d1cb13192409869c7aa0d7d58e34832a0"]
---

- [x] t-20261125-hunt47-version-gate-error-surface · 0428 hunt H-V47: all state version gates emit directionless 'unsupported version' errors with no next-action; too-new config breaks unrelated surfaces #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #area/deployment #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1901](https://github.com/mcpdev80/baseharbor/pull/1901)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46311565846), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46391594581), [proof 4](https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/.github/workflows/ci.yml#L414-L416), [proof 5](https://github.com/mcpdev80/baseharbor/blob/00093abcedbbf7bb5992256bccfe9732d9ecf83f/scripts/ci-runtime-reset.sh#L238-L250), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46422139472), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/46445987751), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46473826327), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/46473826844), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/46493412225), [proof 11](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-351-run-46508881423.md), [proof 12](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-351-gate1901-refresh.md), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/46829744505), [proof 14](https://github.com/mcpdev80/baseharbor/commit/645f220d1cb13192409869c7aa0d7d58e34832a0), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349), [proof 16](https://github.com/mcpdev80/baseharbor/commit/e2d6abec6ee343a7acb40c553b129eba4c58620b), [proof 17](https://github.com/mcpdev80/baseharbor/blob/develop/internal/deployment/target.go), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/46308153337)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** [t-20261201-trusted-base-candidate-gate-routing](t-20261201-trusted-base-candidate-gate-routing.md)  
**Required by:** [t-20261125-hunt45-error-surface-consistency](t-20261125-hunt45-error-surface-consistency.md), [t-20261125-hunt45-secret-hygiene-error-path](t-20261125-hunt45-secret-hygiene-error-path.md), [t-20261125-hunt47-deleted-deployment-dangling-binding](t-20261125-hunt47-deleted-deployment-dangling-binding.md), [t-20261125-hunt47-write-stamp-json-version](t-20261125-hunt47-write-stamp-json-version.md), [t-20261128-hunt48-source-transfers-contract](t-20261128-hunt48-source-transfers-contract.md), [t-20261128-hunt48-unify-runtime-error-envelope](t-20261128-hunt48-unify-runtime-error-envelope.md), [t-20261201-trusted-candidate-source-coverage](t-20261201-trusted-candidate-source-coverage.md)  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1901](https://github.com/mcpdev80/baseharbor/pull/1901)  
**Source:** 
<!-- /generated:links -->

## 2026-12-04 Stage A — exact qualification, review pending

- Existing PR #1901 exact head `645f220d1cb13192409869c7aa0d7d58e34832a0` was based on `f0c001b07e59e20cb7153671afbb792abc7b2ee3`. Its exact Hosted run [47264268349](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349) is terminal success, including Required PR Selected Checks / App 15368, Affected Go packages, planner validation, and all six actual `pr_runtime_selected` Docker/Podman data-capabilities, lifecycle and observability executions.
- The blocker edge to 0428-422 is obsolete for #1901 specifically: merged #1946 supplies the trusted route consumed by these six existing gates. 0428-422 remains separate for #1877/#1879; no change to that card or its other work is implied.
- This stage records qualification and removes the stale #1901 blocker only. Acceptance awaits the final merge-witness record and independent review below.

## Accepted verification — 2026-12-04

- **Independent code review:** final PR head `645f220d1cb13192409869c7aa0d7d58e34832a0` was independently reviewed against 0428-351. Its 21 changed product/source/test paths are byte-identical to the independently approved candidate `689b623e9dfe885f6806461742589a8f4bd33a2c`. The final candidate also removes the exact out-of-scope 11-line `internal/runtimeresourceapi/handler.go` catalog row; it remains fail-closed. No workflow or broad routing change entered the PR diff.
- **Exact hosted verification:** run [47264268349](https://github.com/mcpdev80/baseharbor/actions/runs/47264268349) is terminal success on head `645f220d1cb13192409869c7aa0d7d58e34832a0`, with zero failed/cancelled/timed-out jobs. Required `PR Selected Checks` / App 15368 (job `144822527508`), Affected Go packages (`144811036055`), planner tests (`144811036320`), and the six real Docker/Podman data-capabilities, lifecycle and observability executions (`144811563881`, `144811563928`, `144811563941`, `144811563942`, `144811563964`, `144811563973`) all succeeded.
- **Merge witness:** PR #1901 merged at [`e2d6abec6ee343a7acb40c553b129eba4c58620b`](https://github.com/mcpdev80/baseharbor/commit/e2d6abec6ee343a7acb40c553b129eba4c58620b). The live merge has exactly the verified base `f0c001b07e59e20cb7153671afbb792abc7b2ee3` and reviewed head `645f220d1cb13192409869c7aa0d7d58e34832a0` as its two parents; its tree `77f3e2400b428c8e0190092f77eb9d6eff7ef7dd` equals the PR-head tree. The merge witness and hosted result satisfy the prior no-acceptance handoff boundary, now historical.
- 0428-422 remains open and separate for #1877/#1879; this card removes it only as a #1901 prerequisite. No changes were made to 0428-324, 0428-350 or 0428-388. Their separate requirements and PRs remain outstanding.

## Summary

Every exact-equality state version gate says which way the mismatch goes (state older than this binary / written by a newer BaseHarbor) and what to do next.

## Scope — same-PR develop integration and exact-head requalification (2026-12-02)

- Execution: normal develop merge into existing PR #1901, Hosted qualification, and forward-only same-card corrections only where current exact-head evidence proves they are required.
- 0428-367 / PR #1924 has landed. Luna verified PR #1901 OPEN at head `08510d6bc1efaf4a5d15748ef440088e16aeeb64`; current `develop` is `df7b974c0a3c4dc67d7595465f27bc710509acb8`. Refresh both refs before acting.
- In a fresh isolated worktree on the existing PR branch, verify lane Git identity and clean state, fetch origin, then integrate with ordinary `git merge origin/develop` and a normal push. Preserve all prior changes. On any merge conflict or foreign-head mismatch, stop and report; no force push, cherry-pick, or history rewrite.
- The ordinary PR update must trigger the existing Hosted workflow. The assigned worker observes the resulting required checks on the exact new head through terminal status and records run ID, head SHA, failing job/log lines, and Docker/Podman execution or skip status. No local test run and no manual broad CI dispatch.
- Do not repeat the already completed read-only diagnosis by w483. If exact post-merge required checks pass, hand off the qualified candidate for independent review. If they fail, make only the narrow, forward-only correction already authorized by this card and directly supported by those exact logs. Existing authorization covers the specified source/test path mappings and planner regressions, plus test-only isolation at the identified `cmd/baha/app_perses_cli_test.go` cases. No broad fallback, package wildcard, unrelated catalog rows, `.github/**`, workflow change, or new runtime gate. If evidence points outside those paths or a conflicting writer exists, stop and return the exact evidence to Luna before editing.
- Historical boundary of the 2026-12-02 handoff: no acceptance or merge in that round; a fresh independent review and all required green Hosted checks remained mandatory. Those conditions are fulfilled by the final exact-head review and merge record below.

## Acceptance — post-merge qualification

- Existing PR #1901 is based on current `develop` through an ordinary merge and remains the only candidate for this card.
- Exact-head Hosted evidence establishes whether the 0428-367 trusted-base correction resolves the prior `PR · Native gate plan` / `PR · Candidate-added checks` failures. All required checks reach terminal success; no skipped required gate is counted as passing.
- If a same-card correction is required, it stays within the approved paths, includes its regression and exact mapping in this same PR, and is requalified on the resulting exact SHA.
- Version-gate messages still identify mismatch direction and next action, fail closed, and preserve the existing version gate behavior.
- Historical handoff requirement (2026-12-02): the final exact SHA had to receive independent Codex review; that handoff itself did not accept or merge. The completion record below documents fulfillment after review, terminal checks and verified merge.

## Required checks

- Hosted `PR Selected Checks` / integration 15368, `PR · Native gate plan`, `PR · Candidate-added checks`, and any other required checks selected for the final exact head.
- Existing relevant Go/package and test-mapping checks must pass. Preserve Docker and rootless Podman selected gates where the planner requires them; a skipped required gate blocks acceptance.
- The lane that pushes the PR update monitors its own run to terminal and records exact SHA, run ID, job outcomes, and failure evidence. No local test execution.

## Dependencies and file ownership

- Existing PR #1901 is the only integration candidate. Current task-level authorized paths are the exact catalog/planner/test paths already listed in the PO dispositions below; test-only isolation is limited to the identified dashboard tests in `cmd/baha/app_perses_cli_test.go`.
- Shared files remain subject to live writer checks and serial integration. Preserve rows already qualified by other open PRs. Any conflict or new path needs a separate Luna disposition.

## Handoff

Refresh live PR/develop refs and active claims, merge current develop normally, and qualify the exact resulting PR head with Hosted CI. Return only measured evidence and any narrowly actionable failure; no broad diagnosis, acceptance, or merge.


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

PO zu CLAIM_READY 980 / Handoff 981: Live API busy; isolierter Worktree auf Branch lane-0428-351-folge-w453, exakter Head 943ffa383def26e7337a364f557eeafc51097ddf, worktree identity w453-0428-351-folge. Porcelain enthält nur gemeldetes untracked .gocache/ aus lokaler Diagnose; kein getrackter Delta. Writer-Beweis grenzt company-dev-Fehler auf cmd/baha/app_perses_cli_test.go:544 und :567 ein; genehmigte Folgearbeit bleibt die test-only Isolation genau dieser beiden Dashboard-Tests. Claim ist publiziert; Flash kann GO erteilen. Keine weiteren lokalen Tests; Qualifikation nur über Hosted CI. Vor Push normal origin/develop integrieren und bestehende PR-/Catalog-Regeln einhalten.

PO zu Handoff 986: Flashs Klarstellung bestätigt — ffcc2885b war der Plan-Commit, nicht der Produkt-Head. Live Worktree zeigt den autorisierten Merge von origin/develop 0ffd4312204f1ad9044a91b6aa786f37b8434859: Merge-Commit 0d64be0743a3d54fcd9fcae9bb86feeafa9352b6 mit PR-Head 943ffa383def26e7337a364f557eeafc51097ddf als erstem Parent. PR-Ref bleibt bis Implementierung/Push auf 943ffa383d; Worktree-porcelain enthält nur gemeldetes untracked .gocache/. Karte bleibt active bei w453, Scope unverändert.

PO zu Handoff 995, Run 46493412225 auf exaktem PR-Head 7b8d8981152b16de67e515db63bd65c022e95db4: kein Accept. PR Selected Checks und Candidate-added checks sind failure; Candidate-added nennt exakt selected candidate gate atomic/podman/lifecycle ohne executable declaration. PR Validation pr-planner-tests scheitert, weil test_new_cmd_entrypoint_and_sensitive_runtime_api_stay_fail_closed weiter ValueError für internal/runtimeresourceapi/handler.go erwartet, obwohl dieser exakte Pfad in der #343-Disposition in derselben Karte klassifiziert wurde. w453 bleibt active. Korrektur im selben PR: aktualisiere nur diese stale expectation in scripts/test_pr_gate_plan.py und erhalte einen unabhängigen unresolved sentinel; ergänze nur eine präzise executable declaration für das bereits ausgewählte atomic/podman/lifecycle, sofern die bestehende Candidate-Job-Mechanik das ohne .github/** und ohne neues Runtime-Gate ausführen kann. Keine Aufweichung/Entfernung des lifecycle routing; falls keine vorhandene Ausführungsmöglichkeit existiert, konkrete file:line + minimalen Vorschlag an Luna zurückmelden und Required-Check rot lassen. Danach Hosted Pflichtchecks am neuen exakten Head selbst bis terminal. Unabhängiges Review bleibt Pflicht.


## PO disposition — reconcile w453 and exact gate failure (2026-11-30)

Run 46508881423 was checked directly. Its trusted-plan artifact reports `coverage_status=unresolved` against `develop` `59205b274d004dc7c71bd6e114660e9c73440267`; the Native gate plan fails `trusted planner artifact is stale or unresolved`, while Candidate-added checks specifically reports a missing executable declaration for `atomic/podman/lifecycle`. The logs do not enumerate 13 uncatalogued version-gate sources. Exact evidence: [Run 46508881423 receipt](../evidence/2026-11-30/0428-351-run-46508881423.md). No additional catalog rows, broad fallback, `.github/**` change, or rebase-as-assumed-fix is authorized from the current evidence.

The published claim names w453, but the live Codeman API and pool snapshot no longer list that session. Status is `wait` with no owner until Flash verifies the prior session, mission, branch/worktree, HEAD and porcelain and preserves all work. Then Luna will disposition a bounded read-only diagnosis of the exact unresolved paths and missing `atomic/podman/lifecycle` declaration before any implementation or rerun. No acceptance or merge.


## Luna read-only diagnosis round — Run 46508881423 (2026-11-30)

- Execution: read-only
- Inspect the published artifact `evidence/2026-11-30/0428-351-run-46508881423.md` and the exact GitHub job logs. Identify which changed paths leave the trusted planner artifact unresolved and whether the report of 13 uncatalogued sources is supported by the actual artifacts.
- Trace why Candidate-added checks selected `atomic/podman/lifecycle` without an executable declaration; cite the manifest/planner/job `file:line` and propose the smallest valid correction.
- Compare the failure to PR #1901’s exact base/head/integration SHAs and state whether a normal merge of current `origin/develop` would address either failure. Do not edit code/catalog/workflows, run tests/CI, push, or change PR state. Return a read-only diagnosis to Luna; no further implementation until a separate PO disposition.
- Prior w453 session was released by Flash (Handoff 1129); its worktree and evidence must remain preserved. A fresh worker claim is required for this bounded diagnosis.


## Luna-Rebaseline / Dispatch-Freigabe — 2026-12-01

Flash hielt den Dispatch gemäß der damaligen Stop-Klausel korrekt an. Luna hat PR #1901 via GitHub API als OPEN mit Head `08510d6bc1efaf4a5d15748ef440088e16aeeb64` und `develop` `96f18baafd6cf25705a6c6c13324ca5de06324a9` live verifiziert. Die Diagnose bleibt als read-only-Task sinnvoll; Scope und Stop-Klausel sind auf genau diese Werte rebaselined. Run 46508881423 ist nur historische Evidenz und bei base-abhängigen Aussagen stale. Keine CI-/PR-Aktion autorisiert.


## Luna-Disposition — #1901 Gate-Asymmetrie und nächster Schritt (2026-12-01)

W483s read-only Diagnose ist unter `evidence/2026-12-01/0428-351-gate1901-refresh.md` gesichert. Gegen den geprüften Stand develop `96f18baafd6cf25705a6c6c13324ca5de06324a9` ist PR #1901 weiterhin OPEN auf `08510d6bc1efaf4a5d15748ef440088e16aeeb64`. Run `46508881423` ist kein aktueller Qualifikationsbeleg: die Integration nutzte den älteren Stand `59205b274d004dc7c71bd6e114660e9c73440267`; `PR · Native gate plan` scheiterte mit `trusted planner artifact is stale or unresolved`, und `PR · Candidate-added checks` mit fehlender Ausführungserklärung für `atomic/podman/lifecycle`.

#1924/0428-367 verändert nur den Candidate-added-Dispatcher und dessen Tests. Es kann den zweiten Fehler beheben, doch der unabhängige Native-gate-plan-Fehler bleibt davon unbewiesen. Die #351-Akte zeigt außerdem, dass Candidate-Plan und Trusted-Plan verschiedene Lifecycle-Mengen auswählten. Ich lasse #351 auf `wait` bis 0428-367 unabhängig reviewed und gelandet ist; danach auf #1901 `git merge origin/develop` und die aktuelle Trusted-Plan-/Candidate-Gate-Auswahl am exakten neuen Head erneut prüfen. Erst dann entscheiden, ob eine zusätzliche gezielte Planner-/Katalogkarte nötig ist. Keine Gate-Abschwächung, keine Abnahme.

0428-367 is accepted after verified merge of PR #1924 (develop=df7b974). No live claim exists for #1901; clear Luna PO owner so Flash can assign the existing bounded read-only recheck. Task contract forbids edits, tests, CI runs and PR operations; its previous develop pin is stale and must be reconciled by Luna before any substantive diagnostic continuation.


## PO-Disposition after 0428-367 landing — 2026-12-02

The bounded read-only diagnosis is complete in w483 evidence. PR #1924 / 0428-367 is merged, so #1901 now proceeds to normal develop integration and exact-head Hosted requalification. Handoff 2694's request to avoid another stale diagnosis is accepted within the existing task contract: first measure current refs/claims, merge develop normally, then let current required-gate evidence determine whether any already authorized same-card correction is needed. No independent scope expansion is approved.

2026-12-02 PO disposition of Flash handoff 2789: lane ended, but candidate has a confirmed owner-scope required-CI defect, so clear the stale w598 owner and mark blocked for the precise Owner workflow fix. Preserve PR #1901 and branch/worktree. Do not edit .github/** from a lane.

2026-12-02 terminal run update: PR #1901 run 46829744505 finished; Docker and Podman data-capabilities both PASS, but the two required planner jobs failed as stated in the blocker. This does not alter the Owner-only workflow scope or authorize a bypass.

2026-12-02 PO clarification from handoff 2789: the second Candidate-added failure (atomic/podman/lifecycle missing executable declaration) is distinct from the integration-SHA mismatch. Both require the Owner workflow scope; preserve #1901 and the catalog write reservation until its correction and exact-head Hosted requalification.

## Linked blocker source — 2026-12-02

The successor now owns the outstanding fix. Original diagnostic:

> Hosted run 46829744505 is terminal failure on PR #1901 head 2d11bf180a6a449e2b1f4b858748b6ace0a7fb83. PR · Native gate plan fails because .github/workflows/ci.yml:524 sets HEAD_SHA=${{ github.sha }} (the synthetic PR merge ref) and :544 passes it as --integration-sha; the candidate integration SHA succeeds in Flash’s controlled comparison. Candidate-added checks separately fail because atomic/podman/lifecycle has no executable workflow declaration. Both required fixes are in Owner-only .github/**; after that Owner fix, requalify the new exact head. No merge or accept.
