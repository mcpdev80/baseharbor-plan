---
id: t-20261116-r28-bug-apply-consent-ux
card_number: "0428-292"
card_short_title: "Clarify apply candidate consen"
type: bug
areas: [cli]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Interactive baha app apply accepted [y/N] y but then required re-execution with --confirm-candidate; baha app apply j-commerce…"
kanban_title: 0428-292 · Clarify apply candidate consen
priority: normal
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1984"]
merge_heads: ["mcpdev80/baseharbor#1984@1cf4af32ecaf79c7b1fcf6237f6fc8ff16d657df"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1884", "https://github.com/mcpdev80/baseharbor/pull/1918", "https://github.com/mcpdev80/baseharbor/actions/runs/46102724251", "https://github.com/mcpdev80/baseharbor/actions/runs/46492820308"]
---

- [x] t-20261116-r28-bug-apply-consent-ux · Clarify apply candidate consent #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/cli #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** normal  
    **PR:** [baseharbor#1984](https://github.com/mcpdev80/baseharbor/pull/1984)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1884), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1918), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46102724251), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46492820308)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** normal  
**PRs:** [baseharbor#1984](https://github.com/mcpdev80/baseharbor/pull/1984)  
**Source:** 
<!-- /generated:links -->

## Goal

Interactive `baha app apply` accepted `[y/N] y` but then required re-execution with `--confirm-candidate`; `baha app apply j-commerce` from repo emitted misleading `no registered deployment` though `baha app apply` resolves the manifest. Not a request to weaken the security gate.

## Reproduction (2026-11-16 J-Commerce live test)

Run `baha app apply` from repo on first candidate and accept initial prompt; inspect additional confirm hash and next-step instructions, then compare named and unnamed app arguments.

## Acceptance

- Preserve exact candidate-bound authorization and noninteractive fail-closed behavior; make separate approvals explicit before prompting, show concise actionable command and context. Clarify name-vs-repository lookup and error diagnosis with regression tests.
- Preserve existing BaseHarbor safety, immutable candidate consent, source ownership and shared-provider isolation. Never bypass preflight or delete foreign resources.
- Include positive/negative regressions and classify baseline-red vs candidate-green.

- PR #1918 was the shared integration candidate for disjoint work. It remains open but is now an unaccepted historical reference under Owner halt `b722b26`; do not treat it as an active candidate or modify it without an explicit superseding Owner/PO disposition. The parent scope and 0428-360 must both be completed and qualified on the same final exact candidate head before this parent card is accepted or closed. Preserve the parent/0428-360 file split and existing consent requirements.

## Required checks and CI mapping

- Discover all affected existing tests; implement smallest causal regression and register it in existing package tests / PR-gate selection. Prove touched paths select the test and unrelated paths do not trigger unnecessary full native gates.
- Capture exact SHA, test ID, actual CI check/trigger and passing run URL. Where behavior is common to Docker and rootless Podman, produce independent native evidence in existing appropriate integration/release qualification gates. No separate CI framework.
- Reproduction is local user evidence; its observations must be verified in code before declaring a product fix.

## Mandatory regression and existing-green-test audit

- **Investigate the green-test gap before implementing the fix:** identify all existing unit, contract, integration, native Docker, native rootless Podman and release/guided journey tests that *claim or should claim* this behavior; record exact test IDs, assertions, fixtures, mocks, skipped paths, CI selectors, job names and actual run evidence. Do not infer coverage from a green check.
- Prove whether the existing green test path actually executed the failing behavior and rejected it (including Compose detection -> generated manifest -> apply/preflight -> interrupted deployment -> app destroy -> installation destroy where relevant). Classify each gap: missing test, too-weak assertions, fixture mismatch, skipped/conditional path, wrong CI mapping, or actual product regression.
- **Red-first proof is mandatory:** add a deterministic reproduction that fails against the affected current baseline with the exact J-Commerce failure mode, then passes on the candidate. A test that remains green on the broken baseline cannot close the bug.
- Validate the changed test is discovered and executed in the *real* appropriate hosted CI check with a positive path-selection proof; show that unrelated changes do not relaunch costly native suites. Capture exact commit SHA, test ID, check name, selector/trigger, run URL and assertion result. Never count a skipped, mocked-only or non-executed assertion as native PASS.
- Where lifecycle behavior is supported for both engines, provide independent native Docker and rootless Podman verification, using existing acceptance/release qualification runs rather than adding duplicate heavyweight PR gates. Do not change gate/permission/security semantics merely to turn tests green.

## Dependencies and file ownership

- Coordinate shared CLI, wizard, lifecycle and provider files with existing v0.4.28 CLI redesign owners; no competing writes or blanket permissions.

## Handoff

- Historical 2026-11-27 subagent handoff (“Lead Worker W03 … actively implementing”) is superseded and must not be treated as a current Codeman lane. Lead Coordinator annotation (2026-11-28): this coordinator chat owns cross-PR sequencing and independent review. “BaseHarbor Worker 01”, “BaseHarbor Worker 02” and “BaseHarbor Worker 03” are three separate Lead-owned, read-only audit/review chats; they do not claim this implementation branch or duplicate Codeman ownership. The observation at that time was owner w405-0428-292-consentreader, status review, PR #1884 open; it is historical, not current ownership or PR state. PR #1884 later closed unmerged, and the current card has no active owner or candidate. Original source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.

## Same-PR coverage assessment — 2026-11-30

Independent read-only assessment against develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`: #1894 supports additive coverage in the same PR, so a separate #1885 base-catalog merge is not a blanket prerequisite. However, #1884 lacks a candidate coverage row for its changed `cmd/baha/core_installation.go`, which currently has no trusted exact row or matching fallback. This specific gap must be addressed and all proposed surfaces independently checked for completeness before current-head qualification. This does not accept the PR or change its review owner/status.

## Read-only candidate check — 2026-11-30

A local merge-tree estimate of #1884 head `f6ebba6ecf610cccca884c2896ee69ed70b77ca6` against develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` reported no merge conflicts (tree `90f84e99a9a95702ac0f85a27b449bc85e90ad61`). The current planner, invoked locally with simulated repository/base context and the PR candidate coverage, rejected the candidate because `cmd/baha/core_installation.go` has no candidate mapping. This confirms the specific coverage gap above; it does not establish an appropriate replacement gate, review the consent behavior or qualify the PR. No product branch was changed and no Hosted CI was started.

## Independent candidate review — 2026-11-30

Independent Codex review of #1884 head `f6ebba6ecf610cccca884c2896ee69ed70b77ca6` returned REVISE. Hosted runs [46102641931](https://github.com/mcpdev80/baseharbor/actions/runs/46102641931) and [46102724251](https://github.com/mcpdev80/baseharbor/actions/runs/46102724251) failed Trusted Plan and did not execute the Go regression tests; their green native-plan placeholder is not runtime evidence. Current candidate coverage still lacks `cmd/baha/core_installation.go`. The changed PR does not contain the card’s separate app-name versus repository-resolution correction or its regression, and the new remote test exercises the prompt and record helper rather than the complete remote apply route. Determine whether to include or explicitly split the name-resolution acceptance, and supply the appropriate full-route evidence. The PR description also still calls the remote path display-only, although the candidate accepts interactive consent; update it when the implementation is reconciled. Review the actual impact before selecting runtime gates: current candidate mappings can select several large runtime gates, and the Owner requires focused coverage without unnecessary broad runs. Existing owner and all worker/branch work remain untouched; this review neither accepts nor merges #1884.

## Independent correction claim — 2026-11-30

Historical ownership snapshot (2026-11-30): the user-authorized Codex desktop session took this PR/card for isolated follow-up. No w405 or 0428-292 session appeared in that live Codeman snapshot; the prior worker worktree, PR and branch were preserved. This dated record is not evidence of a currently active agent. The candidate-bound consent security contract, named-versus-repository lookup and full remote route remain part of the unqualified work; no acceptance or merge was claimed.

## Isolated name-lookup follow-up — 2026-11-30

The user-authorized Codex desktop session created isolated worktree from #1884 head `f6ebba6ecf610cccca884c2896ee69ed70b77ca6`, normally merged develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`, and committed local follow-up `f841cc9c3f67119593cf9760766533546dc8f4e9`. The named not-found response now says to omit NAME for repository-based lookup, with a focused regression for named lookup with and without an environment. Existing authorization and named-selection behavior are unchanged. `gofmt`, diff-check and a compile-only `go test -c ./cmd/baha` passed; no tests were executed and no Hosted CI was started. Independent review must establish whether the test sufficiently proves the user-facing distinction. Full remote-route evidence and precise focused coverage remain outstanding; the local change additionally touches `cmd/baha/app_context.go`, which has no exact candidate mapping on this head. Do not publish before assessing both this path and the existing missing `core_installation.go` mapping without triggering unnecessary large runtime gates. The product PR has not been changed or accepted.

## PO disposition — stale runtime claim (Handoff 725, 2026-11-30)

No live lane matches the prior `codex-ci-backlog` owner, so the card is set to `wait`; that owner remains a routing label and does not assert an active runtime claim. This resolves the false active state without changing product scope. Flash should return it to dispatch once a suitable session is live and the card can be claimed normally; keep the existing #1884 contract, acceptance criteria and CI gates.

## Name-resolution regression follow-up — 2026-11-30

Independent review approved the narrow wording change at `f841cc9c3f67119593cf9760766533546dc8f4e9` but found its first test only checked the message and did not isolate `BASEHARBOR_STATE_DIR`. Local follow-up `7877c7bbe422c5c913738cb23755ce2211b75456` isolates that state and adds a resolver-level comparison in an initialized repository: the named unregistered apply fails closed with guidance, while repository apply without NAME resolves the expected identity. `gofmt`, diff-check and compile-only `go test -c ./cmd/baha` passed; the test was not executed. A fresh independent review is pending, as are full remote-route evidence, correct focused coverage and final Hosted qualification. No product push or CI run.

## Desktop-session clarification — 2026-11-30

Historical ownership correction (2026-11-30): Plan evidence at that time recorded `codex-ci-backlog` as the user-authorized desktop session, with local candidate `7877c7bbe422c5c913738cb23755ce2211b75456`. This is a dated candidate/owner snapshot, not evidence that an agent is currently active; do not dispatch or infer a new owner from it. The candidate remained unpushed and unqualified, with independent review, remote-route evidence and focused CI mapping outstanding.

Independent review APPROVED the resolver-level test at local `7877c7bbe422c5c913738cb23755ce2211b75456` for the initialized-repository distinction, while noting environment isolation and explicit identity-context assertions could be stronger. Local `ed4b09aeebab55b44963edc9876ad11748f6e436` additionally clears `BASEHARBOR_ENV` and the process override and checks environment and manifest path. The test binary compiles; no test has executed. This remains a resolver proof only, not a complete apply, remote transport or Hosted qualification.

## PO correction — desktop-session ownership evidence (2026-11-30)

Historical owner evidence (2026-11-30): Plan commit `5781c5cfd90552a87f0638ebbfa46f561475e98a` recorded `codex-ci-backlog` as the user-authorized desktop session. Later ownership evidence is recorded below; this snapshot must not be used to claim a live agent or current owner. The resolver candidate remained unpushed and unqualified, with independent review, remote-route evidence, focused CI mapping and Hosted qualification outstanding.

## Remote qualification and gate assessment — 2026-11-30

The historical read-only review found the existing `TestRemoteApplyRouteInlineBindContractIsTruthful` exercises prompt and deployment-record helpers directly, not the complete `executeRemoteApplicationApply` success route. Existing real Connector/runtime fixture `TestConnectorRuntimeTransport` exercises transport against an engine but not this CLI consent route. A complete success witness needs the actual remote apply path, terminal consent, matching displayed and persisted candidate digest, publication and apply, plus a refusal case; a fake/leaf test or a green unrelated gate must not be represented as that witness. The current candidate mappings select broad `guided` and `data-capabilities` surfaces, neither shown to run this specific CLI scenario. A focused existing-route or appropriately scoped CI mapping must be identified without bypassing trusted checks or running an unnecessary blanket matrix. The independent reviewer consulted an older Plan worktree for some historical routing statements; the current #1894 same-PR additive-coverage assessment above remains the current baseline. No product write or CI run resulted from this review.

## PO disposition — remote consent qualification record (2026-11-30)

The remote-route qualification gap recorded at Plan commit `51a5fb477ea6e3d8d725ac40e71fb330f27e6879` is already within this card's existing acceptance and required-check contract: prove the complete remote apply route, displayed/persisted candidate digest, publication/apply and refusal path, then select focused trusted CI coverage. Do not create a duplicate card or dispatch a second implementation owner. Keep the existing user-authorized Codex desktop session as owner; no candidate qualification or acceptance is implied.

## Focused remote test follow-up — 2026-11-30

Independent review identified a possible focused test using the real CLI, PTY consent, a test-CA-backed Connector and a Docker or rootless Podman runtime; existing transport fixtures are not directly importable into the CLI package. The same user-authorized Codex desktop session has delegated a test-only candidate on its local `ed4b09aeebab55b44963edc9876ad11748f6e436` to its visible review chat in a separate isolated worktree. This is supporting work under the existing claim, not another Codeman dispatch. No product push, runtime test, Hosted CI or qualification is implied. The exact focused blocking CI mapping still needs review and must not collide with w417's shared CI work.

## Candidate gate mechanics — 2026-11-30

The historical read-only inspection of develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f`: `scripts/ci-native-pr-gate.sh` currently routes guided/onboarding to the greenfield and workstation tests and data-capabilities to two capability lifecycle tests; none invokes the planned complete remote-consent test. A coverage row naming those gates alone would therefore not establish the route. The same-PR candidate dispatcher supports concrete `candidate_*` workflow jobs and `PR Selected Checks` requires their recorded successful results when selected; each job must be explicitly declared and executed, with skipped or missing checks failing closed. A focused Docker/Podman test and its runnable job wiring still need implementation and independent review; existing base requirements must remain intact. No CI changes, test runs or acceptance resulted from this inspection.

## Remote test candidate and review — 2026-11-30

The supporting visible Codex chat prepared local commit `515d26371c8c6ffeedd270c02237d75c630e9ea3`, based on `ed4b09aeebab55b44963edc9876ad11748f6e436`. The added Linux test compiles and attempts real PTY, Connector and selected engine execution; it has not been run or pushed. Initial review found that deferred cancellation of the shared test context occurs before cleanup callbacks, so the Connector can terminate before cleanup of the test-owned remote workload; correction is in progress. Review must also establish deterministic observation of the transient consent record and whether denial proves the absence of mutating Connector operations. The narrow Docker/Podman execution and exact source coverage still require implementation and independently verified blocking CI wiring; no shared w417 files were changed. This is not qualification or acceptance.

## Updated local remote test — 2026-11-30

Local follow-up `833e28c9830b29d85168125c34e2aa95f8306276` in `/home/marcel/dev/codex-consent-1884-remote-route` corrects cleanup ordering and adds refusal checks for unchanged runtime resources and Quadlet files plus no staged bundles. It removes the timing-dependent 5 ms record polling; the test compares the displayed hash with the canonical candidate digest and requires successful real remote apply after PTY consent. It does **not** directly observe temporary persisted consent, so the existing write-boundary tests are still needed for that claim. This candidate has compiled but has not run and is not yet independently approved, integrated, pushed or connected to focused blocking CI. Docker/Podman qualification and the exact coverage mappings remain open.

## Trusted candidate-coverage constraint — 2026-11-30

The historical read-only inspection of develop `00093abcedbbf7bb5992256bccfe9732d9ecf83f` shows `additive_candidate_coverage` imports exact changed source mappings and adds source links only to native-check IDs already present in the trusted base; a new native-check entry added only to this candidate is not copied into the trusted plan. Therefore simply declaring new `native/*/remote-apply-consent` catalog rows in #1884 cannot by itself make those new native jobs trusted and required. The existing typed candidate workflow-job mechanism can require an additional concrete job, but it does not by itself resolve missing trusted source coverage or justify broad existing gates. Design and review both the narrow source mapping and the real blocking executor together; retain all trusted base checks. No CI implementation or run was made in this investigation.

The isolated main #1884 follow-up worktree was advanced by fast-forward from `ed4b09aeebab55b44963edc9876ad11748f6e436` to the local test candidate `833e28c9830b29d85168125c34e2aa95f8306276`. This integrates the candidate locally only; remote PR #1884 is unchanged, and no test or CI was executed. Review and focused trusted gate design remain open as described above.

## Local candidate-only runtime jobs — 2026-11-30

The supporting desktop chat prepared unpushed local `bcbb57d7bd1001e61a7ece37f95c09f4bab0ebb7` in `/home/marcel/dev/codex-consent-1884-consent-jobs` on `833e28c9830b29d85168125c34e2aa95f8306276`. It adds separate Docker/Podman Candidate workflow jobs, an explicit no-skip result assertion, exact source rows and result-wait handling that skips an empty advisory output. The static planner estimate for this candidate remains `coverage_status=unresolved`, `broad_required=true`, with broad runtime selections and eleven validation checks; it is not acceptable to launch as-is under the no-large-CI boundary. The chosen Connector pin's compatibility with the current Core and the transient Consent record are not established by a runtime execution. Independent workflow/security review, precise trusted routing and Hosted qualification remain open. No CI, test execution, product push or acceptance occurred.

## Independent candidate review — 2026-11-30

The historical read-only cross-review of `bcbb57d7bd1001e61a7ece37f95c09f4bab0ebb7` returned REVISE. The current static candidate planner reports unresolved impact for `.github/workflows/ci.yml`, `scripts/pr-candidate-gate-checks.json` and `scripts/pr-gate-coverage.json`, broad-required and eleven validations; `pr-candidate-advisory` therefore fails before outputting required jobs, so the new candidate jobs do not yet execute. The native test covers real PTY/Connector/runtime apply but does not directly observe the transient persisted consent, for which separate write-boundary tests exist. Review also found a cleanup failure on test timeout: the same expiring context stops the Connector and pool before a later remote destroy can use them. The reviewer is correcting timeout/partial-failure cleanup in an isolated follow-up. No large CI, runtime test, product push or acceptance; the trusted CI routing and exact execution remain outstanding.

## Local timeout-safe cleanup follow-up — 2026-11-30

Desktop reviewer prepared unpushed local `8bd9aaddd3d4fd1916068266f3892a43a76e903d` on `bcbb57d7bd1001e61a7ece37f95c09f4bab0ebb7`. The fixture keeps Connector and pool alive beyond the operation timeout and attempts bounded cleanup only for the recorded test project; test-created Podman directories are removed only if empty. Author reports gofmt, diff-check and compile-only passed; no test or CI executed. The change needs independent review and does not cure the unresolved broad candidate plan, establish Connector-pin compatibility or directly observe the transient consent record. No PR push or acceptance.

Critical follow-up of local cleanup `8bd9aaddd3d4fd1916068266f3892a43a76e903d` found two remaining cases: `restoreRemoteApplication` receives an unbounded base context before the bounded destroy call, and remote staging can precede the locally persisted project receipt, so a partial Publish failure may leave no receipt for the existing cleanup. The author is revising the isolated test to bound the whole cleanup and handle/report only its own staging safely; no global runtime sweep. This self-review is not independent acceptance, and the CI-plan limitations above remain.

The cleanup author added local `7951bb237b8578f4078aba7d10be0d9219653a6d` on `8bd9aaddd3d4fd1916068266f3892a43a76e903d` in `/home/marcel/dev/codex-consent-1884-cleanup`: Restore and Destroy share the bounded cleanup deadline, and a begun deployment without its project receipt is reported as an error rather than claimed cleaned. A secure receipt-bound remote deletion of an ambiguously staged partial Publish is still unavailable and remains explicitly unproven. Author reports gofmt, diff-check and compile-only passed; no test, CI or push. This self-correction and the still-unresolved broad candidate plan require independent review before PR publication.

2026-11-30 independent investigation of the local #1884 candidate `7951bb237b8578f4078aba7d10be0d9219653a6d`: a lost or invalid Stage receipt leaves no verified targeted cleanup path in the current Connector contract. The test must report that uncertainty rather than infer a path or remove unrelated staging. A focused test of the real PTY consent response at the durable pending-write boundary is being prepared locally; it is not yet executed or published. No large CI run was started.

Local follow-up `8ede13381097b515c1220f625f2068fea7b67999` adds a context-scoped observer and native PTY assertions for the pending persisted consent and refused unconfirmed retry. It is not yet independently reviewed, executed, or published; the lost-receipt cleanup limitation remains.

## Current exact-head follow-up — 2026-11-30

BaseHarbor #1915 is now merged into `develop` as `6f1fa7c89cf179aad2a1e6173ee268130669cd34`. The isolated #1884 follow-up worktree was forward-merged with that exact base; current local head is `2b4e1491ddcc7bafc2e661180d6f7eb816467bb3`. Its latest regression separately exercises the Core PTY consent/write boundary and the workstation challenge/retry path. This is unpublished local work; remote #1884 remains open on its earlier head `f6ebba6ecf610cccca884c2896ee69ed70b77ca6`.

Replayed the trusted planner against exact target base `6f1fa7c89cf179aad2a1e6173ee268130669cd34`. It still returns `coverage_status=unresolved` and `broad_required=true`, selects three broad Docker runtime gates (`data-capabilities`, `guided`, `lifecycle`), and lists ten validation checks. The remaining unresolved surface is the candidate's edits to `scripts/pr-candidate-gate-checks.json` and `scripts/pr-gate-coverage.json`; the trusted planner does not recognize its candidate-only consent jobs as runtime ownership. Therefore #1915's merge does not yet make #1884 eligible for a focused exact-head run. Do not publish this candidate or trigger broad CI until a technically sound focused route is available.

The source/test correction is not yet independently reviewed or executed on the new exact head. The missing Connector protocol for safely reconciling a lost/invalid Stage receipt remains a documented cleanup limit; no path guessing or broad cleanup is allowed. No product push, CI run, merge, worker reassignment, or acceptance occurred during this follow-up. Keep this card active and unaccepted.

## Owner transfer — Podman test slice (Handoff 996, 2026-11-30)

Historical write-set split (2026-11-30): the Owner assigned the Podman readiness/cleanup slice on PR #1918 to 0428-360, with exclusive test-file scope `cmd/baha/app_remote_candidate_consent_linux_test.go`; the parent PR #1884 file list did not contain that path. The earlier parent/child coordination and push-serialization instructions describe that historical split only. Later evidence below supersedes any live-worker implication: 0428-360 is blocked with its worker owner removed, and the Owner halt `b722b26b` forbids further #1918 pushes or reruns.

Historischer PO-/CI-Snapshot zu Handoff 993 (2026-11-30): damalige Plan-Evidence bestätigte `codex-ci-backlog` als autorisierte Desktop-Session; dieser alte Live-Claim ist durch die spätere Ownership-Prüfung abgelöst. PR #1918 wurde damals als M2-Kandidat verknüpft; #1884 blieb separat offen und nicht angenommen. Run 46492820308 auf dem damaligen exakten PR-Head `bb65fbb4c9ecf19d5561731fa82107b7ac3a7199` war failure: candidate_remote_consent_podman scheitert in TestRemoteApplyCandidateConsentConnectorRuntime (app_remote_candidate_consent_linux_test.go:342), remote Application readiness context deadline exceeded, observations []. Der Test-Cleanup meldet noch test-created Quadlet entries und rmdir failure. Candidate Docker gate ist grün; zusätzlich sind die drei ausgewählten Docker runtime jobs guided/data-capabilities/lifecycle rot und PR Selected Checks rot. Diagnoseauftrag an denselben Desktop-Owner: Podman readiness/Connector logs und eng begrenzte Cleanup-Ursache getrennt prüfen; die drei Docker runtime failures separat anhand der exakten Joblogs klassifizieren. Kein breitflächiger CI-Rerun, keine Änderung an Auth/Consent-Semantik oder Workflow-Scope. Required checks und unabhängiges Review bleiben Pflicht.

## Historical PO write-set split — 2026-12-02

At that time 0428-360 was assigned `cmd/baha/app_remote_lifecycle.go` and `cmd/baha/app_remote_candidate_consent_linux_test.go` for the focused production readiness correction and regression. That historical write-set did not authorize parent edits to those paths. The current record below supersedes the former active-owner and serialized-push wording: 0428-360 is blocked with no worker owner, and `b722b26b` freezes further #1918 pushes and reruns. `scripts/test_pr_gate_plan.py` and `scripts/pr-gate-coverage.json` remain referenced as the historical holds of 0428-272 and 0428-306; this note changes no catalog scope.

## Historical PO coordination correction — 2026-12-02

This dated correction removed an execution dependency while `codex-ci-backlog` and 0428-360 were then recorded as active. Later ownership evidence and the `b722b26b` Owner halt supersede that live-session and push-serialization instruction. It does not establish a current owner or authorize any further #1918 mutation.

## Ownership and no-push disposition before the reset — 2026-12-04

The later read-only ownership analysis in 0428-373 found no live session claim for PR #1918; this does not mean its GitHub PR branch is absent. Live GitHub confirms the PR is still open at `d771b51674c43f65373d4797fcce350b9d4e4443` on branch `codex/m2-consent-on-m1`; ownership for product edits remains UNKNOWN. The follow-up 0428-360 record is blocked and its worker owner is removed. Owner decision `b722b26b` remains binding: no further #1918 push, correction or CI rerun; preserve the PR, branch and worktree without acceptance. Earlier `codex-ci-backlog` and Codeman assignments above are historical snapshots, not active-agent claims. PR #1884 is no longer open: its historical head was closed unmerged, with its original branch and evidence retained. This note assigns no worker, changes no scope or gate, and prescribes no workflow.

## Development reset disposition

[#1884](https://github.com/mcpdev80/baseharbor/pull/1884) was closed unmerged on 2026-12-04 at `f6ebba6ecf610cccca884c2896ee69ed70b77ca6`; its remote branch `lane-0428-292-consent-ux` remains present. It coupled process-wide interactive consent state, Core and remote apply paths, and shared CI mappings. Its targeted coverage and full-route proof remained incomplete, and the named-versus-repository lookup acceptance was missing. The product card remains Planned with no active candidate. Preserve exact candidate authorization, noninteractive refusal, and the name-resolution acceptance in a future qualified implementation.

#1885 was also closed unmerged on 2026-12-04 at `af6cd4e3d2bd8a5e4a52e2a33bcfc613204b3da0`; its remote branch `lane-0428-310-1881heal-cataloglift` remains present. Its catalog-only proposal is not evidence that consent rows landed in develop. Card 0428-310 accepted only the #1881 migration; future 0428-292 work must prove its own exact source-to-check route.

[#1918](https://github.com/mcpdev80/baseharbor/pull/1918) remains open at `d771b51674c43f65373d4797fcce350b9d4e4443` on `codex/m2-consent-on-m1`, but it is a held historical reference, not an active or accepted candidate. Owner halt `b722b26b`, recorded by 0428-360, prohibits further pushes, corrections, or reruns. Preserve its PR, branch, worktree, and evidence without acceptance. The card remains Planned, has no active owner/candidate, and retains its original requirement that both scopes pass on the same final exact candidate head.

## Current candidate

[Core #1984](https://github.com/mcpdev80/baseharbor/pull/1984) is the existing candidate for the J-Commerce CLI fix. Continue on that PR. Keep deployment guidance specific to apply; show, plan, and preflight must not recommend deploying after a lookup miss. Preserve the selected environment in diagnostics. Verify the apply mismatch and read-only miss. A skipped remote-consent job is not acceptance: keep the existing requirement for local and remote proof on the same final head. The hold on historical PR #1918 remains unchanged.

<!-- public-finding:begin -->

## Prüfbefund

- PR #1984 verified merged 2026-12-08 (merge 6e7da9307532, head 1cf4af32ecaf, records.json merge witness present). Private review-service APPROVE present for the exact head `1cf4af32` (review file `~/.local/state/baseharbor-cloud-review/0428-292-1cf4af32ecaf79c7b1fcf6237f6fc8ff16d657df.json`, model gemini-4-hydrogen, verdict APPROVE, merge_intent true). CI at exact head is green for the auto-discovered unit lane (`cli-2`/`cli-3` Go unit + docker/data-capabilities). Merge confirmed. The card is now in the reviewed `review` lane with accepted dependencies and exact PR identity, so the Plan-closeout eligibility gate is satisfied; the plan_coordinator executes the closeout from the verified APPROVE + merge. Acceptance pending the published closeout record.

**Closeout 2026-12-09:** Plan-closeout executed on basis of verified APPROVE (head 1cf4af32, review-service gemini-4-hydrogen) and merge witness (6e7da9307532). Card moved to done; acceptance established per plan closeout gate.

<!-- public-finding:end -->
