---
id: core-918
areas: [wizard]
type: task
release: v0.4.26
version: ""
parent: v0.4.26
owner: "mcpdev80 (core-918 Edit wiring)"
kanban_lane: closed
kanban_summary: "baha app edit shows the exact change and executes it through the accepted lifecycle. Lane: wiring Edit."
kanban_status: closed
kanban_title: "App edit: apply confirmed changes safely"
depends_on: [core-911, core-916]
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#978]
sources: ["mcpdev80/baseharbor#918"]
source_updated: "2026-10-17T12:02:00Z"
labels: [area/dx, area/compatibility]
blocker: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5563005368", "https://github.com/mcpdev80/baseharbor/actions/runs/39124293692", "https://github.com/mcpdev80/baseharbor/commit/f2bad5efa27fa2a791e5b357509af92d8861a3f1"]
---

- [x] core-918 · App edit: apply confirmed changes safely #task #release/v0-4-26 #status/closed #view/closed #board/planned #area/wizard #kind/task
    <!-- generated:card -->
    **Owner:** mcpdev80 (core-918 Edit wiring)  
    **PR:** [baseharbor#978](https://github.com/mcpdev80/baseharbor/pull/978)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5563005368), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/39124293692), [proof 3](https://github.com/mcpdev80/baseharbor/commit/f2bad5efa27fa2a791e5b357509af92d8861a3f1)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.26](../releases/v0.4.26.md)  
**Depends on:** [core-911](core-911-app-edit-load-existing-selections.md), [core-916](core-916-wizard-back-cancel-eof-no-side-effects.md)  
**Required by:** [core-921](core-921-cli-mcp-register-new-interfaces.md), [t-20261017-release-0-4-26-prepare](t-20261017-release-0-4-26-prepare.md)  
**Owner:** mcpdev80 (core-918 Edit wiring)  
**Priority:** not set  
**PRs:** [baseharbor#978](https://github.com/mcpdev80/baseharbor/pull/978)  
**Source:** [baseharbor#918](https://github.com/mcpdev80/baseharbor/issues/918)
<!-- /generated:links -->

## Goal

`baha app edit` shows the exact change and executes it through the accepted lifecycle. Lane: wiring Edit.

## Scope

- In scope: new `app_edit` command/apply files and tests, plus the bounded existing-lifecycle receipt integration authorized below.
- Out of scope: CLI root registration (core-921); unrelated changes to domain/lifecycle owners; a custom transaction/recovery manager. The existing Apply lifecycle may receive only the result integration explicitly authorized below.

## Acceptance

- Loads capability and provider state; unchanged and non-edited manifest parts are preserved; No/Cancel stay write-free.
- Capability and Target preference changes run through the existing owners/consent/reconcile paths.
- Shared/foreign/data/recovery and explicit destructive confirmation rules hold; a stale plan is re-checked; actual partial results/dispositions are reported.

## Required checks

- Edit without change, two Targets, provider switch/removal, real consequences and consent mismatch via contract tests; then the necessary small Docker/Podman change scenarios.

## Dependencies and file ownership

- Depends on core-911 and core-916. Shared v0.4.26 PR/review/runner foundation (#890–#893, #895, #896) must be qualified first.

## Autonomous execution contract — 2026-10-16

- **Owned files:** `cmd/baha/app_edit.go`, `app_edit_test.go`, `app_edit_apply.go` and `app_edit_apply_test.go`. The bounded receipt extension below additionally owns `cmd/baha/app_apply_result.go`, `app_apply_result_test.go`, and minimal result-propagation hooks in existing `app_apply.go` / `app_apply_lifecycle.go`. Existing public/error-only Apply callers must remain compatible.
- **Delivered interface/result:** Consume accepted hydration and controller APIs; deliver a compiling Edit handler over existing consent/reconcile/apply authorities, with actual execution evidence.
- **Task-specific proof:** `TestAppEditApply*`/`TestAppEditCommand*`: no change, two Targets, provider transition/removal, stale consent, cancel, data/shared preservation and partial results; then the necessary existing Docker/Podman change gates.
- **Boundary:** No New files, selection/controller internals, domain mutation owners, recovery framework or central command/MCP registration. Existing lifecycle result propagation is allowed only as specified below; do not create a second executor. Required native gates must already be runnable without another CI owner. Additional source paths or unresolved trusted CI coverage require independent review, not a self-exemption.
- **Assignment gate:** use only accepted dependencies and APIs already present on develop. Confirm that the trusted plan/executor runs these exact test families on this task's file set and checks their outcomes. A plan that reports unresolved is not execution-ready. The CI-readiness inventory is maintained by [t-20261016-wizard-task-ci-readiness](t-20261016-wizard-task-ci-readiness.md); later gaps become an explicit prerequisite before assignment, never an instruction to wait for another running session.
- **End-to-end owner:** the assigned session handles integration, implementation, focused tests, hosted CI observation, demonstrated fixes and its planning handoff. It reads other task states itself from planning main and preserves concurrent updates. No shared CI edits, dependency work-in-progress or manual message relay through Marcel. Normal independent review/Maintainer acceptance remains a boundary, not an implementation dependency.

## Bounded execution-receipt integration — Maintainer scope correction, 2026-10-17

The assignment incorrectly assumed that the accepted machine adapter already had a concrete runtime receipt producer. It does not: `appMachineApply` is an injected callback returning `[]application.ProviderExecutionOutcome`, whereas `executeApplicationApplyLifecycle` returns only `error`. The existing retirement receipt recorder also accepts missing outcomes and honestly leaves the result partial. A deployment success flag or the plan's proposed `After` values cannot supply the missing receipts.

- The current core-918 owner is authorized to complete this missing connection in the same task and product PR. Keep the published claim; no new task assignment or manual handoff through Marcel is needed.
- Reuse the existing Apply lifecycle exactly once. Add a result-bearing entry point and preserve the existing error-only wrapper/callers. Keep existing Target lock, authorization, consent, preflight, ownership and verify behavior; do not weaken or duplicate them. Revalidate the exact desired plan before the first source/state mutation.
- Capture only actual native execution results and authoritative observations from that invocation, bound to the requested Target, application, provider instance and approved plan. Preserve real partial effects together with the original execution error. A failure/cancellation or an observation failure must never become success; do not infer per-provider effects from a nil aggregate error or parse terminal output as receipts.
- Report unobserved functions, access, recovery and material dispositions as pending/unknown/partial through the existing domain contracts. Never copy proposed effects or material dispositions into actual outcomes, invent evidence, mark an unverified outcome applied, or claim all providers failed merely because one stage failed. Do not silently make the command a permanent pending-only stub.
- Use existing runtime inspectors/material inventories where they establish the required facts. Any missing provider-native receipt that cannot be obtained within the named hooks must be reported with the exact function and needed minimal output, rather than widening into a new runtime or recovery framework.
- Add focused tests for success, a failure after a real earlier effect, verification/observation failure, cancellation, mismatched Target/plan, no duplicate lifecycle execution and compatibility of existing Apply callers. Exercise the Edit command through this concrete connection as well as injected unit fixtures. Test source preservation and zero writes on No/Cancel/stale consent. Run only the necessary isolated Docker/Podman change cases after the coherent implementation is ready.
- The extra Apply source paths can exceed current trusted CI coverage. Publish their actual diff and tests for independent policy review if unresolved; never treat the scope grant as CI qualification or suppress the final check. No temporary workflow or full release matrix is authorized by this correction.

## Handoff

### 2026-10-21 — Owner-authorized Automatic parsing repair accepted

- Reproduced real Input/Next/No bug: choosing Automatic after an explicit provider did not clear the preference. Minimal normalization reuses the existing empty-selection authority and preserves unrelated named preferences and invalid-ID denial.
- [#1018](https://github.com/mcpdev80/baseharbor/pull/1018), accepted merge `bec3a9b8a22e88db78e88b3bdc5a2079368c26f5`, exact selected CI [39597881295](https://github.com/mcpdev80/baseharbor/actions/runs/39597881295) PASS. Separately protected exact-source policy #1017 preceded this integration. Existing task acceptance/history preserved; current core-921 MCP/native acceptance remains separate.


### 2026-10-18 — #991 conflict resolution source review positive
- [Review 5562557553](https://github.com/mcpdev80/baseharbor/pull/991#pullrequestreview-5562557553) inspected exact `eeda633071714a0b43551ab947ad036ffaac1b1b`: only integrated #983 planner/test additions compared with accepted ba577; runner/test blobs unchanged, all MCP/NativeSQL requirements retained. No new source blocker found.
- Actual CI 39117817159 selected checks successful; old source binding correctly does not authorize the conflict resolution. Prepare a separately reviewed narrow trusted-policy update replacing the old #991 SHA with this exact four-file modified candidate, retaining real merge proof and negative cases. No source approval inferred for future policy content.
- No product/PR merge, CI bypass, local/native reviewer execution or #985 content acceptance.


### 2026-10-18 — Combined #991 source review positive
- [Review 5562278686](https://github.com/mcpdev80/baseharbor/pull/991#pullrequestreview-5562278686) inspected exact combined candidate `ba577f0384b291ad01f8e4530ffe80119aa34c06`, retaining independently accepted #986 MCP execution and #991 NativeSQL requirements and regressions. No new source blocker found.
- Actual CI 39113738227 selected checks successful; required finalcheck still blocks formal CI-runner qualification. The two #985 product tests are not claimed executed through trusted develop.
- Next technical policy handoff: bind the independently reviewed exact combined CI source and import-detector source in trusted policy, with real Git integration and negative source/status/gate cases; no self-approval or merge. No new local/native reviewer execution.


### 2026-10-17 — Policy #991 correction source review positive
- [Review 5560621999](https://github.com/mcpdev80/baseharbor/pull/991#pullrequestreview-5560621999) finds both requested corrections addressed at exact policy SHA `7bca9442dc87fd7a3c4cd89c82921f31e97570ba`, product source unchanged at `95eed33e6a3852c21b8dc1a25ccc17e601f38da8`.
- Finite NativeSQL safety tests are now mandatory through the existing trusted executor; real Go-fixture missing/skip/fail checks included. Git integration now consumes actual diff-base-owner output and real merge-base/status inputs.
- Actual [CI 39079068607](https://github.com/mcpdev80/baseharbor/actions/runs/39079068607) completed: focused Python/runner and planner successful. Logs show 13 runner tests and 46 planner validation tests passing. Finalcheck still blocks the two changed CI runner files pending independent immutable qualification; no CI bypass or merge.
- Coordinate final trusted integration with independently reviewed #986 so MCP runner/planner requirements survive. No further source blocker found in this correction; source review is not a green finalcheck. Reviewer did not execute local/native tests.


### 2026-10-18 — #991 review 5560602280 corrections, independent manager handoff

- Existing policy Draft [#991](https://github.com/mcpdev80/baseharbor/pull/991) updated to exact policy commit `7bca9442dc87fd7a3c4cd89c82921f31e97570ba` (reviewed product #978 remains `95eed33e6a3852c21b8dc1a25ccc17e601f38da8`, unchanged). No qualification or merge was issued.
- Added finite `wizard-core918-native-sql-safety-tests` profile to existing trusted `scripts/pr-check-runner.py` executor and mandatory core-918 planner requirements. Four explicitly named `TestNativeSQL*` security regression tests are discovered and run separately; missing, skipped or failed execution rejects the check. Preserved existing Edit, machine, CLI/source and Docker/Podman lifecycle requirements. No workflow change. Runner ownership overlaps #986: its source was not changed, and Manager must reconcile this draft with #986's MCP profile rather than discard either.
- Replaced fabricated positive merge-base/status inputs in `Core918TrustedCoverageTests` with actual `scripts/pr-diff-base.py:resolve_pr_diff` output from a genuine temporary Git repository and computed integration tree/commit. Asserts actual normal develop merge-base, actual changed path/status inventory and positive qualification; an unreviewed real follow-up commit is resolved via the same owner and stays unresolved. Existing injected negative status/missing-gate fixtures remain.
- [Isolated job 6ad40413c66288145226d2a7](https://huggingface.co/jobs/ThunderHawk1080/6ad40413c66288145226d2a7): 44 planner tests and 13 actual executor regressions PASS, including test-discovery missing/skip/fail cases; Python compilation and diff check completed successfully. Current PR CI must be inspected on the exact policy SHA; no external Go/native system run or self-qualification. Changes to #978, #983, #984, #986 and #989 were not made.

### 2026-10-17 — Independent review of policy #991: changes required
- [Review 5560602280](https://github.com/mcpdev80/baseharbor/pull/991#pullrequestreview-5560602280) inspected policy HEAD `15e14fc9e00d76a395bf6e7082bff9b96ba6aff5`, bound to unchanged product `95eed33e6a3852c21b8dc1a25ccc17e601f38da8`.
- Actual policy [CI 39078339186](https://github.com/mcpdev80/baseharbor/actions/runs/39078339186) is fully successful including planner and finalcheck. Product coverage is not qualified by that result.
- Required correction: execute the finite material-safety TestNativeSQL regression families through the trusted mandatory executor, with missing/skip/fail blocking. Existing selected Edit/Guided/source-contract/native checks do not run those cmd/baha tests. Preserve #986 runner changes and coordinate file ownership.
- Required correction: integration regression must derive real merge-base and changed-path/status inputs using the existing diff-base owner from the actual temporary Git graph; current manually supplied base/status map is not that proof. Retain actual merge-tree source binding and real unreviewed-follow-up rejection.
- Continue on existing #991; product #978 remains unchanged. No native/live tests, source qualification, acceptance, CI bypass or merge. No additional reviewer execution claimed; source and hosted CI logs inspected. Existing task state/owner/generated blocks preserved.


### 2026-10-18 — Independent total review / proposed immutable coverage

- Exact product candidate: `95eed33e6a3852c21b8dc1a25ccc17e601f38da8`, original 21-file PR diff (15 currently unresolved policy paths). The prior two P2 corrections are accepted at source level in [review 5560531023](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5560531023). Targeted [CI 39076940189](https://github.com/mcpdev80/baseharbor/actions/runs/39076940189) confirms green Wizard Edit, Machine, CLI build/vet/gofmt/Guided, source contracts and selected native Docker/Podman lifecycle. Final required selected-check remains blocked for missing independent trusted coverage, not a demonstrated functional red gate.
- Proposed *separate draft policy* [PR #991](https://github.com/mcpdev80/baseharbor/pull/991), exact policy SHA `cf16aea34e8c4cdf18fbc76065505a59acde3785`, targeting develop; **not source qualification nor final acceptance**. Uses exact 21 changed file/status set and reviewed head SHA with the existing clean trusted-target Git merge-tree proof; requires the existing Edit, Machine, CLI/source and both native lifecycle gates. Missing/renamed/deleted/extra files, unreviewed descendant changes and missing native gates fail closed.
- [Isolated policy test job](https://huggingface.co/jobs/ThunderHawk1080/6ad400fdc66288145226d106): real Git fixture normal develop merge PASS, unreviewed follow-up rejection PASS, exact-status and missing-native-gate negatives PASS; four dedicated tests and 40 existing planner tests PASS; subsequently all 44 tests PASS when merged into the existing targeted planner-test owner ([HF job 6ad4018c5ccb47ba0f7bed67](https://huggingface.co/jobs/ThunderHawk1080/6ad4018c5ccb47ba0f7bed67)). An independent exact-product [isolated Go job](https://huggingface.co/jobs/ThunderHawk1080/6ad400bb5ccb47ba0f7bed17) ran `TestNativeSQL*` successfully; broader Edit fixture cannot pass without a container orchestration runtime and is **not** used as a native pass claim. Existing real Docker/Podman CI remains the native evidence.
- Planner ownership collision was confirmed *before policy modification*: #983 and #986 also edit `scripts/pr-gate-plan.py` and `scripts/test_pr_gate_plan.py`. Their branches and #978/#984/#989 remain unchanged. Manager must independently review the policy draft, reconcile #983/#986 in ordinary integration and validate a current trusted-target base before any coverage approval. No live/SSH execution, product merge, CI bypass or self-approval.


### 2026-10-17 — Independent correction review of 95eed33e
- [Review 5560531023](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5560531023) closes the two specific source findings from review 5560483079 at exact HEAD `95eed33e6a3852c21b8dc1a25ccc17e601f38da8`.
- Production and filesystem tests now share the full material-gate predicate; the unused test-only helper is removed. Both projection and retained-source reads are bounded during reading through a validated handle, with owner/identity revalidation. Oversized/growing input cases are included.
- Actual [GitHub CI 39076940189](https://github.com/mcpdev80/baseharbor/actions/runs/39076940189) inspected: all selected functional/static and Docker/Podman lifecycle jobs successful; finalcheck explicitly blocks the 15 unresolved source paths.
- No extra Go execution in this independent round: local executor offline, Hugging Face Jobs unavailable. The implementer's isolated job link remains recorded separately, without a claim that its log was independently retrieved.
- Scope of this result is acceptance of the correction diff, not final task acceptance or trusted-coverage qualification of the complete PR. Existing active status, owner, generated views and unrelated content remain unchanged. No merge, CI exception or self-approval.


### 2026-10-17 — Independent review of 8105d26d: targeted follow-up required
- Exact product HEAD: `8105d26d1344ca2876a4e47750d32559fcb5d686`. [Independent review 5560483079](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5560483079).
- Source review confirms replacement of the path-only projection exception with owner/link/permission/ancestor/content checks. Actual [CI 39050448948](https://github.com/mcpdev80/baseharbor/actions/runs/39050448948) confirms Edit, machine adapter and both selected runtime jobs successful; required final check remains blocked on 15 unresolved paths.
- Follow-up: negative link/mode/certificate tests must exercise the real production completeness condition including sqlNativeGeneratedProjectionInventory. The current sqlNativeFilesPermitCompleteInventory helper is used only by tests and does not cover that exception. The Wizard CI log lists 22 TestAppEdit tests and does not itself execute the new TestNativeSQL tests; the implementer's separately linked isolated run remains a distinct evidence source.
- Follow-up: enforce the new projection file read limit before/during reading. os.ReadFile currently allocates the entire leaf before the 1-MiB length rejection. Use a bounded stable-handle read with identity/ownership checks and a meaningful oversized-input regression.
- This independent round reviewed source and actual GitHub logs; additional Go execution could not start because the local executor and Hugging Face Jobs tool were unavailable. No new runtime run, source qualification, acceptance or merge. Existing implementation scope and claim remain in force.


### 2026-10-17 — Independent review of 2b7bce71: changes required

- [Review 5558741957](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5558741957), exact source `2b7bce71296be7cbd2841995ff38502d7e018c99`. All 18 changed source blobs verified against GitHub. Actual CI 39047709275 confirms real complete Edit and Machine Adapter families, separate Docker/Podman lifecycle, build/vet/gofmt, Guided and source contracts PASS; earlier connected-success and original-error problems are addressed.
- **P1 ownership regression:** `sqlNativeMaterialInventoryAllowsPublicProjection` accepts unverified materials based only on five path names, including `runtime/server-key.pem`. Real isolated filesystem regressions through `observeOwnedProviderFiles` reproduce symlink, group-writable and hardlinked key cases: authoritative observer reports incomplete/unknown/unverified, but the new helper returns true. The caller can consequently treat inventory as complete after a separate successful SQL query. Query success does not establish rejected file ownership or safety.
- Preserve fail-closed ownership/link/type/permission/private-key verification. Distinguish narrowly proven safe generated public projections from actual inspection failures; no path-only exception or fabricated verified material. Add real-observer negatives and complete-inventory decision controls while retaining the genuine successful Edit and honest SQL partial cases. No live tests in the implementing session; local executor owns native retest after review.
- Reviewer independently executed Go 1.26.9: Machine Adapter, existing SQL material helper and confirmed-consent regressions PASS; application SQL catalog identity regression PASS; independent unsafe-projection matrix FAILS all three variants as above. No runtime/live systems, product changes, source qualification, acceptance or merge. Task remains active for correction.

### 2026-10-17 — Functional completion; independent trusted coverage handoff (2b7bce71)

- Existing branch `feature/core-918-app-edit-safe-apply`, product [PR #978](https://github.com/mcpdev80/baseharbor/pull/978) remains draft; exact source `2b7bce71296be7cbd2841995ff38502d7e018c99`, develop `d54ac358fb6a6b256164ac2689a33e981c013baa`, integration `58f4d5ccb6c45cca198784785201a91dedf116fe`.
- The old `7b13a867` partial-only diagnosis is superseded. The Wizard persists confirmed SQL and Target preference under the existing Target lock, re-resolves and runs one Apply lifecycle. Post-edit provider authorization consumes the equivalent confirmed Edit consent only after checked consequences. Empty application-scoped SQL add/resume is verified through actual native ownership and consumer-identity SQL probe; unknown existing data, migration or incomplete material effects remain partial.
- The desired machine adapter preserves typed `partial`, original execution/cancellation and projection causes with `errors.Join`. No/Cancel/EOF/stale cases stay fail-closed.
- Exact hosted [run 39047709275](https://github.com/mcpdev80/baseharbor/actions/runs/39047709275), attempt 1: `wizard-app-edit-tests`, `wizard-machine-adapter-tests`, `cli-gofmt`, `cli-vet`, `cli-build`, `cli-guided-tests`, `source-contracts`, Exact Candidate, Trusted Plan, focused Python and Docker/Podman lifecycle all **SUCCESS**. Isolated exact-SHA Hugging Face checks used Go 1.26.9, `umask 0022` and private `TMPDIR`.
- **Independent coverage remains unresolved:** `PR Selected Checks` fails for `cmd/baha/app_apply.go`, `app_apply_lifecycle.go`, `app_apply_result.go`, `app_apply_result_test.go`, `app_edit_apply_result.go`, `application_native_backend_impact.go`, `application_native_backend_impact_test.go`, `application_native_backend_observation.go`, `application_provider_impact.go`, `internal/application/backend_probe_test.go`, `runtime_backend_probe.go`, `runtime_postgres.go`. Successful native gates are not independent qualification of currently unmapped paths. Leave task active pending independent coverage/content review; no self-exemption or merge.
- Central registration remains core-921. No unrelated PRs, SSH/live-system tests or release actions.


## Explicit native SQL observation authorization — 2026-10-17

Maintainer expressly expands core-918 / PR #978 scope to `cmd/baha/application_native_backend_impact.go` (`observeNativeBackendImpact`), `observeApplicationProviderImpact`, and immediately required existing SQL consumer, credentials, runtime and inventory owners plus their tests. `observeStandaloneProviderImpact` only if required by a demonstrated supported case. This supersedes the earlier minimal Apply-receipt-hook limitation for these named owners. Capture real pre/post material inventories, SQL consumer-identity access and Target/application/instance/lifecycle binding; preserve unknown-data SQL as partial, no synthetic receipts, secrets, migration engine, second executor or weakened assertions. Existing task stays active; no independent coverage self-approval or merge.


### 2026-10-17 — Supported-operation gate after review of 7b13a867

- Exact candidate `7b13a86736137e6a9d222fd8feb22b9b5b854fb9`, CI [39036145980](https://github.com/mcpdev80/baseharbor/actions/runs/39036145980): `cli-gofmt` FAIL, `wizard-app-edit-tests` FAIL (actual connected SQL edit remains `application machine: partial`), and authoritative `PR Selected Checks` FAIL. No complete verified provider Edit can be claimed.
- Concrete missing output and owner: `cmd/baha/application_native_backend_impact.go:observeNativeBackendImpact` cannot establish `ProviderImpactFact.InventoryComplete` for SQL data/material/consumer continuity; `cmd/baha/application_provider_impact_observation.go:observeApplicationProviderImpact` must only consume verified, bounded provider-native inventory and actual consumer-function evidence. `cmd/baha/app_apply_result.go:appAttestedRealizationOutcome` does not attest an `update` with functions/materials; it must not be extended to treat `pending` as applied or to copy planned effects. A supported complete SQL transfer additionally requires an actual SQL consumer query/access check, ownership/material disposition and verified lifecycle outcome bound to the exact Target/instance. These interfaces extend beyond the currently authorized minimal receipt propagation hooks and must not be introduced through an unreviewed scope expansion.
- Existing full runAppEdit SQL test currently asserts complete and is red because the operation is only partially observable. It must be retained as a separately honest partial scenario once an independently grounded supported complete scenario is available. No author approval, merge, or additional content qualification was attempted.


### 2026-10-17 — Bounded measured pending-update evidence; not accepted

- Implementer candidate on existing [PR #978](https://github.com/mcpdev80/baseharbor/pull/978): exact source SHA `7b13a86736137e6a9d222fd8feb22b9b5b854fb9` (parent `9708080c315e520adc5194479f5cfa96143455f9`, previous connected Edit candidate `3f6e97afdef4722c9545e61eb2c62aee5cb600ed`). Only `cmd/baha/app_apply_result.go` and `cmd/baha/app_apply_result_test.go` changed. A native `update` with an actual measured before-inventory and a running after-state plus captured authoritative Target registry can now return a **pending** outcome carrying that measured realization. This neither manufactures SQL consumer/data consequences nor marks `applied`; absent or unmeasured after-facts still yield no outcome. The new domain regression asserts `RecordProviderChangeResult` remains `partial`, including with verified runtime observation.
- Concrete supportedness boundary: the connected SQL edit plan is an `update` with altered `database.sql` consumer function and incomplete data/material inventory, not a proven provider migration. The existing `observeNativeBackendImpact` explicitly sets `InventoryComplete=false` because protected files and volume presence cannot demonstrate DB contents, retained backups or consumer access. The current receipt projector supports measured physical add/resume/start/stop/replace but no complete SQL `update` function/material attestation. A fully complete SQL switch requires actual provider-native function/material inventory and post-apply consumer query/connection attestation from that owner; bare registry binding or a proposed `After` cannot supply these. Do not weaken `Complete`, `Verified`, or the test assertion. The real SQL `runAppEdit` test remains an intentionally red, honest partial case pending a separately grounded successful operation.
- Candidate CI [39036145980](https://github.com/mcpdev80/baseharbor/actions/runs/39036145980) requested against exact source; evaluate focused tests and trusted coverage on completion. No self-qualification or merge; task remains **active**.


### 2026-10-17 — Exact receipt diagnosis for `3f6e97af`

- [Run 39034224265](https://github.com/mcpdev80/baseharbor/actions/runs/39034224265) exercised real `runAppEdit`: selected SQL/default `postgresql/application/.../default-...`, explicit Target selection, fresh read-only impact preview and both confirmations. The actual plan contained **one `update`** (`provider-changed`, `Functions: database.sql / outcome changed`), `Complete: false`, `Before/After: unverifiable`, and `material inventory incomplete`. The runtime path returns `application machine: partial` after genuine execution, rather than a proven complete result. Both separate native Docker and Podman lifecycle checks succeeded.
- Receipt code `appApplyObservedOutcomes` intentionally emits no `applied` outcome for a proposed `update` with function consequences: `appAttestedRealizationOutcome` only attests physical add/resume/start/stop/replace transitions with measured pre/post facts and an authoritative registry snapshot, and rejects unobserved consumer function outcomes. `RecordProviderChangeResult` independently requires `plan.Complete` and all matching verified outcomes. This means the current SQL fixture is **both unqualified as a complete input observation** and **not supported by the current receipt attestation contract**. A running Docker container or a registry binding alone is not proof of SQL consumer continuity.
- Do not weaken `plan.Complete`, copy planned function outcomes, add synthetic success receipts, or change a partial result into success. The successful connected provider-switch regression remains **unsatisfied** until a genuinely complete pre/post inventory and actual consumer-level evidence can be provided through an accepted owner; retain the red real-path test and separate fail-closed partial tests. No product HEAD change was made during this additional diagnosis.
- Concurrent core-754 claim was preserved; generated Planning links and Ready/release views were synchronized at `0c5be40ced7be547b641698b4ec339675732b469`; [planning validation 39034932604](https://github.com/mcpdev80/baseharbor-plan/actions/runs/39034932604) succeeded.


### 2026-10-17 — Real successful Edit integration remains unproven

- Current exact product head `3f6e97afdef4722c9545e61eb2c62aee5cb600ed` on existing PR #978. A connected `TestAppEditCommandCompleteProviderEditRunsRealLifecycle` enters the real `runAppEdit` wizard, changes SQL requirement and selects an exact application-scoped PostgreSQL instance, previews, collects two acknowledgements, and invokes the real native Apply lifecycle without `lifecycleSeam` or constructed outcome receipts.
- CI [39034224265](https://github.com/mcpdev80/baseharbor/actions/runs/39034224265) **fails** `wizard-app-edit-tests`: `app_edit_apply_test.go:696` reports `application machine: partial` after the real consent/lifecycle path. The preview explicitly reports `complete: false`, `unverifiable` provider facts and incomplete material inventory. This is a valid fail-closed non-success, not a green successful convergence. Do not relax success assertions or count a partial result as complete. The preceding HEAD `a3c62afc` failed at a missing application-scoped test provider; the current fixture now supplies an unbound canonical candidate.
- The accepted core-917 Target deployment preference owner is wired into the existing Edit mutation hook; targeted direct owner / later resolution / stale-consent / Cancel / EOF tests were added. Prior [39033256414](https://github.com/mcpdev80/baseharbor/actions/runs/39033256414) showed 18 discovered Edit regressions and both native gates green, but does not satisfy the fully connected successful path.
- **Next bounded implementation requirement:** establish a real, fully observable native provider success scenario and prove the entire connected Edit flow, without manufactured callback outcomes. Maintain separate partial/failure receipt checks. Until its CI succeeds, PR #978 is not ready for independent content qualification; existing `coverage-unresolved` remains fail-closed. No merge or author self-approval.


### 2026-10-17 — Implementation checkpoint (not qualified for independent review)

- Role transfer from reviewer to implementer is active on existing PR #978. Current product candidate `c790a0cb1d14b58e7ab66bb39d35e1c32d58c1cf` builds on `4f8084eb263ccdf8488ecc2d1d9bbc2458337a9b`, modifying only `cmd/baha/app_edit_apply_result.go` and `cmd/baha/app_edit_apply_test.go`.
- Inside the existing Target lifecycle mutate hook, after fresh plan and consent validation, the exact confirmed provider preference is validated and persisted through accepted `application.SaveDesiredProviderPreferencesAt`. Provider-only edits do not rewrite portable source; later ordinary application resolution must pick the selected Target placement. Errors from persistence propagate, and no complete result is inferred from unsuccessful execution.
- Regression `TestReview918PersistExactTargetPreferenceAndResolveLater` covers the canonical deployment record, actual provider registry, retained source bytes and later normal resolver, but still injects a lifecycle caller to reach the mutation. It does **not** satisfy the additionally requested successful complete `runAppEdit` through real hook-based convergence; do not claim full execution acceptance or source-bound coverage yet.
- CI [39032722394](https://github.com/mcpdev80/baseharbor/actions/runs/39032722394) selected wizard-app-edit-tests, build/vet/gofmt/source plus Docker/Podman lifecycle. Authenticated results must be rechecked on the exact SHA; final trusted coverage remains unresolved independently. No self-review, merge or policy changes.


- 2026-10-17 implementation ownership transfer: assigned session changes role from independent reviewer to implementer for existing PR #978, addressing review #6233799563 only. Preserve prior commits and claim. Scope: connect confirmed Target/requirement/provider-instance preference through accepted core-917 desired owner under the existing Target lifecycle lock, and prove a real successful runAppEdit execution including durable later resolution. No reviewer self-qualification, merge, or policy change.


### 2026-10-17 — Independent review of exact 4f8084eb candidate: changes required

- Independent finding [PR #978 comment #6233799563](https://github.com/mcpdev80/baseharbor/pull/978#issuecomment-6233799563) on exact source `4f8084eb263ccdf8488ecc2d1d9bbc2458337a9b`, CI [39030528320](https://github.com/mcpdev80/baseharbor/actions/runs/39030528320): five-source lifecycle hook coverage remains unresolved at final PR check; selected wizard/CLI/source plus Docker and Podman lifecycle checks succeeded.
- **P1 persistent provider instance selection missing:** `appEditDesiredFromDecision` and preview preserve explicit Target provider preferences, but `appEditRuntimeExecuteAuthority` passes only `desired.Manifest` to `defaultAppEditSourceWriter`; it never calls the existing authoritative Target-scoped desired-provider-selection owner. The actual lifecycle re-resolves the persisted manifest with no selected provider-instance preference. The switch regression uses injected `authorities.Execute` rather than proving later real selection. A provider-only edit can therefore be approved without durable desired-instance change.
- **P1 connected success evidence missing:** the only real `runAppEdit` test covers cancel, while successful provider switches and partial effects rely on injected authorities/hooks; no end-to-end successful changed Edit with real default lifecycle/source and later exact provider resolution is proven.
- Positive source review: space vs Enter, lock-held runtime facts/registry, post-edit retirement reprepare, original error with measured partial effects, and bounded cancellation-independent read-only after-observation are present. These do not cure the missing persistent provider selection. No Policy PR or source qualification is authorized until a corrected product candidate passes re-review. PR #978 stays Draft; no merge or product modifications by reviewer.


### 2026-10-17 — Independent re-review of e0421d97: functional changes required

- Reviewed current source `e0421d97246062abd45a6966fcefb4a1f6049cc4`, not the superseded `5d62816f` report. [Review 5557364551](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5557364551) records four P1 functional findings. Keep the existing claim/PR and return to active implementation; no acceptance, merge or coverage-policy exception.
- Progress confirmed: concrete authority assembly and in-lock mutation hooks exist, measured-zero BEFORE no longer means presence for retirement, and cancellation observation uses an independent bounded read-only context. Existing focused checks and generic Docker/Podman lifecycle in run `38999275799` pass; its final required check still fails. Those tests do not prove the complete new Edit path.
- **Actual input cannot edit selection:** `driveAppEditWizard` handles navigation/confirmation only and never forwards needs/provider changes to the accepted model. Reviewer regression `TestReview918DriverMustEditChecklistFromInput` fails: `space -> next -> yes` confirms unchanged SQL/primary. Wire editing and repeated No/re-preview into the actual entry. Use one buffered reader through navigation and consequence consent to retain prefetched input. Existing test code has no end-to-end `runAppEdit` call.
- **Post-evidence discarded:** the real `runApplicationApplyLifecycle` has unnamed return values and returns a copy of local `evidence` before a deferred assignment sets `evidence.After`. The caller receives nil After; its projector returns no outcomes. Fix actual Go return/defer semantics and exercise the real lifecycle on success/error/cancel, not a seam with preconstructed evidence.
- **Retirement plan discarded:** after `hooks.Mutate`, the execution is reconstructed and loses `providerPlan`; the constructor leaves it zero, then the final retirement function rejects its version/Target. Recompute/revalidate the correct post-edit plan and authorization state under the existing lock; do not restore an obsolete pre-edit plan blindly.
- **Unobserved proposed realization marked verified:** `appAttestedRealizationOutcome` copies `*impact.After`, including Kind/Owner/Scope/Ownership/Supported, then sets Verified. Container/state facts do not attest those fields. Reviewer regression `TestReview918RuntimeCountsCannotVerifyProposedOwner` fails with a complete result whose Owner exists only in the proposal. Use real authoritative identity/ownership evidence; keep unknown facts pending. Unknown BEFORE inventory must not be called proven absence for add/start.
- Go 1.26.9 / umask 0022: existing focused Edit/receipt/observation/source-write tests PASS; the two independent added regressions FAIL as above. The other two findings follow directly from actual return flow and constructor state. Temporary reviewer tests were removed from the product worktree. No product code, workflow, policy or runtime mutation; no new CI run or repeated native gate.
- Existing bounded Apply/receipt implementation authority remains sufficient. Continue the same task and deliver a coherent candidate that exercises the actual handler and real hook-bearing lifecycle; no new assignment, inventory-only stop or core-917 policy copy. Preserve earlier handoffs and concurrent core-917 work. Planning/Obsidian views are regenerated and validated with this review state.

### 2026-10-17 — Review #5555553577 resolved; candidate e0421d97 qualified for re-review

Continued the same claim on PR #978 (no new branch/PR). All four review findings are fixed in one candidate; published once as `e0421d97` (base develop `beca492d`).

- **Finding 1 (callable handler):** `runAppEdit` in `cmd/baha/app_edit.go` is now the end-to-end Edit command handler: it resolves the application, reads the exact repository/store source, assembles the production authorities via `defaultAppEditAuthorities` (real guided read, accepted choice projection, existing impact planning, read-only footprint preview, ownership-bound authorize) and drives the accepted controller over real input — EOF/No/Cancel remain write-free (core-916 contract). `appEditRuntimeExecuteAuthority` is referenced from this production assembly, no longer only from tests. Core-921 can bind central registration directly to this function.
- **Finding 2 (in-lock boundary):** fresh read→propose→plan-equality→consent revalidation and the confirmed source persist now execute inside the existing Target lifecycle lock through the authorized minimal `applicationApplyLifecycleHooks.Mutate` slot, immediately before the first deployment-state write; the lifecycle then re-reads the mutated source under the same lock and converges it. Repository writes recheck the exact original bytes immediately before the atomic replace; the store path recompares the internal copy before `Sync`. All six error-only Apply callers keep their signatures and behavior; no nested locking.
- **Finding 3 (invocation-bound receipts):** retirement requires a measured-present before fact and a measured-zero after fact — map-key presence and measured-zero/measured-zero pairs can no longer mint applied receipts (review reproduction `TestReview918AlreadyAbsentCannotBecomeApplied` covered by `TestAppApplyObservedOutcomesNeverFabricatesApplied`). add/stop/replace emit applied only for genuine measured transitions; impacts whose material/function/effect/access/location evidence the observation cannot attest stay pending/partial per the domain contract, with the exact missing producers documented in the PR body (runtime-inspector material delivery, OpenBao access verification, recovery-registry receipts inside the existing recorder pattern). No proposed `After` values are copied into receipts.
- **Finding 4 (cancellation):** post-run observation runs on an independent bounded read-only context (`context.WithoutCancel` plus timeout) so partial effects survive cancellation while the original run error is preserved (`TestObserveApplyLifecycleAfterSurvivesCancellation`).

Local qualification (Go 1.26.9, umask 0022): full `go test ./cmd/baha` green, focused Edit/Apply/receipt matrices green, `go vet`/`gofmt -l cmd internal spec contracts`/`source-readability-audit.sh` clean. Environment note: the three `TestExternalProviderRemoval*` failures seen earlier in this workspace reproduce only under a nonstandard `umask 0002` shell (registry ownership checks demand non-group-writable modes); they are pre-existing and pass under the standard CI umask — no product change required.

Hosted PR-CI on `e0421d97` (run 38999275799): `Workflow policy`, `PR · Exact Candidate`, `PR · Trusted Plan`, `cli-build/vet/gofmt/guided-tests/source-contracts`, `wizard-app-edit-tests`, and both native `docker · lifecycle` and `podman · lifecycle` gates pass. Remaining honest boundary (not suppressed, no policy exception): `PR Selected Checks` is FAILURE with `coverage-unresolved` for `cmd/baha/app_apply.go; app_apply_lifecycle.go; app_apply_result.go; app_apply_result_test.go; app_edit_apply_result.go` — the trusted planner has no resolved coverage mapping for these lifecycle-hook paths, so independent review must qualify them (scope grant is not CI qualification). Status moves active→review; Maintainer acceptance and merge remain open.

### 2026-10-17 — Independent review: functional changes required (PR #978)



- Reviewed exact source `5d62816f5a90a45836f8fcc49e1add42e12350bf`; independent [review #5555553577](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5555553577). Keep the existing claim and PR, return the task to active implementation. No acceptance, merge, policy exception or additional CI run.
- The hosted results in run `38993072829` are confirmed: selected lifecycle and focused validations pass, but the final required check fails. The boundary is not merely a missing trusted coverage mapping: functional implementation gaps remain.
- The production Edit executor factory has no non-test caller; the current handler requires an already-confirmed controller and injected authorities. Supply a runnable interactive handler assembled with the real source/lifecycle connection (registration still belongs to core-921), and exercise that default connection end-to-end.
- Source persistence occurs before the existing Apply Target lock; before/after observations bracket a separately resolving, separately locked lifecycle. Move fresh identity/plan/consent validation, first source mutation and actual invocation-bound result capture into the authorized existing lifecycle boundary, preserving error-only callers and avoiding a second executor or nested lock. The read/compare/later-rename sequence is not an atomic source CAS; concurrent external edits and stale store-managed source need explicit protection.
- An additional reviewer regression demonstrates that measured-zero before and measured-zero after currently fabricate a verified applied retirement receipt: BEFORE map-key existence is not runtime presence or proof of an effect by this invocation. Genuine add/change results must also be supported where authoritative facts exist, rather than omitting all After/material/function/effect outcomes permanently.
- A second reviewer regression demonstrates canceled-context reuse for the post-execution observation. Preserve the original error and collect bounded read-only partial evidence independently of the canceled mutation context; observation failure never means success.
- Existing focused Edit/receipt suites were checked locally with Go 1.26.9; both additional reviewer regressions fail as described. Temporary reviewer tests were removed from the product worktree after recording the evidence. No product source change or push was made by this review.
- Continuation is already authorized within the bounded receipt scope, including minimal `app_apply.go` / `app_apply_lifecycle.go` hooks. Batch implementation, tests and formatting; qualify one coherent candidate, then update this handoff and rendered views. Seek independent trusted coverage qualification only after these functional findings are addressed. The prior handoff below remains historical evidence, not acceptance.

### 2026-10-17 — Execution-environment blocker; local continuation required

- The current implementation session reports repeated GitHub DNS failure and only Go 1.23.2, without an executable project checkout. The local draft is incomplete and has no qualified product PR or project/native test evidence. Mark blocked honestly; no acceptance or claim that the receipt bridge is implemented.
- Maintainer's separate environment successfully executed `git ls-remote https://github.com/mcpdev80/baseharbor.git HEAD`; that does not repair this session's environment. Computer-use access is not an established requirement: a working CLI checkout, repository Go toolchain and existing isolated CI/native execution are sufficient. Connector file reads/writes alone do not prove those prerequisites.
- A local continuation (for example local executor with the user's local gh/checkout) should validate repository identity, current branch/dirty state, current claim, project toolchain and available targeted tests before adopting the task. Reuse/preserve existing draft files if accessible; do not claim an inaccessible download has been recovered. No ownership transfer or local recovery has been performed by this note.
- Preserve the existing claim until a continuation is explicitly adopted; no competing implementation. Existing bounded Apply/receipt scope remains authorized. Do not touch core-917's preference-owner paths. Read the current core-917 note before consuming persistent preferences; its new owner implementation is not yet accepted and must not be assumed present.
- The native receipt connection and full Edit command remain real implementation work even after tooling is restored. Cancellation observation must stay read-only under correct Target identity/locking, with actual partial evidence and original errors. No extra wrapper-only progress report or untested success claim.

### 2026-10-17 — Confirmed integration gap and corrected task scope

- Session 2 reports a local, formatted Edit-Apply safety adapter and initial negative tests. No product PR or executed test evidence has been supplied; the complete Edit command, source persistence and concrete lifecycle connection remain unfinished.
- Maintainer source inspection confirmed the callback/result mismatch in `app_machine_adapters.go` and `app_apply.go`, and that existing retirement records do not provide the missing complete execution receipts. The original four-file scope was insufficient; the bounded result connection above is now part of this task.
- Local DNS/toolchain limits are reported environment constraints, not test passes. Use the required repository toolchain and existing supported hosted execution; do not publish incomplete candidates in a per-file CI debugging loop.
- Status remains active under the existing owner. No implementation acceptance, product merge or claim of an already implemented receipt bridge. core-921 continues to wait for the complete accepted Edit implementation.

The [standard v0.4.26 task rules](../releases/v0.4.26.md#standard-rules-for-v0426-tasks) apply.

### 2026-10-17 — Local safety guard, execution limitation (not review-ready)

- Claim remains with mcpdev80 (core-918 Edit wiring); no product commit, PR, acceptance or merge is asserted.
- Prepared the six-file local draft (`app_edit.go`, `app_edit_test.go`, `app_edit_apply.go`, `app_edit_apply_test.go`, `app_apply_result.go`, `app_apply_result_test.go`), including exact-source comparison, cancellation checks, same-directory source staging and a result projector. This is NOT yet a wired Edit command or native lifecycle receipt bridge.
- Isolated source persistence test `GO111MODULE=off go test -count=1 -v` passed for `TestAppEditCommandSourcePreservationAndApproval`; not a BaseHarbor package/integration or required Docker/Podman gate. Other drafted tests are unexecuted.
- Concrete execution-environment limitation: container `git ls-remote https://github.com/mcpdev80/baseharbor.git HEAD` returns `Could not resolve host: github.com`; local Go is `go1.23.2`, while project toolchain is newer. GitHub connector provides file-level API only, not an executable checkout. Product PR/CI was deliberately not attempted with unfinished code.
- Core remaining implementation: source/ownership/consent authority binding before source write, actual `app_apply.go`/`app_apply_lifecycle.go` native outcomes under Target lock, real interactive command and end-to-end tests; no invented receipts or completed review handoff.
- Obsidian and planning render/check were not executed in this environment; do not interpret this note as acceptance.

### 2026-10-17 — Qualified local continuation on existing PR #978 (review handoff)

Adopted the existing claim `mcpdev80 (core-918 Edit wiring)` on a qualified local workspace (git checkout, GitHub access and the required Go 1.26.9 toolchain from `go.mod` verified). Reused the existing product branch `feature/core-918-app-edit-safe-apply` and PR #978; current `develop` (`beca492d`, incl. #979) was merged in, preserving #917/#975 history. No competing branch was started.

- Verified the prior PR candidate (`b292ef3b`) and reproduced its two red gates locally: `cli-gofmt` (one unformatted test file) and `wizard-app-edit-tests` (`TestAppEditApplyProviderSwitchUsesConfirmedTargetPreference` returned `application machine: unsupported`). Root cause of the test failure was a fixture bug: the confirmed switch targeted a fabricated `provider-sql-primary` id that the accepted `app_provider_choice` candidate projection never produces; corrected to the genuine candidate id (`provider-` + `capability.SQL` + `-` + name). Formatting fixed.
- Closed the confirmed interface gap with the bounded result integration: `cmd/baha/app_apply_result.go` adds `executeApplicationApplyLifecycleResults`, which drives the existing Apply lifecycle exactly once (all six error-only callers via the unchanged `executeApplicationApplyLifecycle` wrapper; `applicationApplyLifecycleRun`/`resolveApplicationFunc`/`observeApplicationProviderFactsFunc` default to the real functions), brackets the single run with read-only `observeApplicationProviderFacts`, and binds actual native observations to the approved plan. Only a genuinely retired provider runtime (measured zero containers on the correct Target, present before the run, and an impact that the observation can attest without material/function/After evidence) is reported `applied`; every other impact stays pending through `application.RecordProviderChangeResult`. Proposed `After`/material/effect values are never copied and a nil aggregate error never implies complete per-provider effects.
- `cmd/baha/app_edit_apply_result.go` adds the production Edit executor: confirmed-consent/Target validation, a single source persist (repository path uses an exact-byte compare-and-swap against the hydrated original so a concurrent or foreign edit aborts before any lifecycle run; store path uses the accepted `Store.Sync`), then one lifecycle run returning the bound outcomes; the original execution error is preserved alongside genuine partial effects.
- New focused tests in `cmd/baha/app_apply_result_test.go` exercise the concrete lifecycle connection (single execution, error preservation with partial effects, no fabrication of applied receipts, no write on target/consent/source mismatch) and the repository CAS, in addition to the accepted injected-fixture Edit suites. Existing app-edit suites stay green.

Executed locally with the required toolchain (`go 1.26.9`): `go build ./...`, `go vet ./cmd/baha`, `gofmt -l cmd internal spec contracts` (clean), `go test ./cmd/baha -run 'TestAppEdit…|TestAppApplyObservedOutcomes|TestExecuteApplicationApplyLifecycleResults|TestAppEditRuntimeExecuteAuthority|TestDefaultAppEdit'` (all pass), and `bash scripts/source-readability-audit.sh` (pass). `go test ./cmd/baha` (full package) shows only three `TestExternalProviderRemoval*` failures (`provider-registry-ownership-unverifiable`) which reproduce identically on a clean `origin/develop` checkout in this sandbox; they are pre-existing, environment-dependent and not introduced by this task.

Candidate published once as `5d62816f` (base `beca492d`, CI integration `57c03064`, run `38993072829`, demo pin `a9234790`). CI outcomes: `cli-gofmt`, `wizard-app-edit-tests`, `cli-vet`, `cli-build`, `source-contracts`, `cli-guided-tests`, `PR · Exact Candidate`, `PR · Trusted Plan`, `PR · Focused Python`, `PR · Demo Pin`, and the native `Selected Runtime · docker · lifecycle` + `podman · lifecycle` gates are all SUCCESS. The prior two failures are resolved.

Boundary for independent qualification (not a policy exception, not suppressed): `PR Selected Checks` remains FAILURE with the honest `coverage-unresolved: CLI runtime impact needs qualified targeted native coverage: cmd/baha/app_apply_result.go; app_apply_result_test.go; app_edit_apply_result.go`. The trusted planner has no resolved→coverage mapping for these three new Apply/receipt source paths, so it blocks even though the docker/podman lifecycle native gates passed. Independent review must qualify these exact paths; scope authorization is not CI qualification.

- Central `baha app edit` command/MCP registration stays with core-921 (this task does not register it). Durable provider-preference persistence stays core-917-owned (PR #975, not yet accepted) and is not assumed or duplicated here; this Edit connection uses only accepted, integrated APIs. No product merge, tag, release or self-acceptance performed.

### 2026-10-17 — Review #5557364551 resolved; candidate dcb744c1 (review)

Same claim, branch and PR #978; current `develop` (`d54ac358`, incl. #975 New/preference owner and #981 comment guideline) merged in.

- Finding 1: `driveAppEditWizard` now edits needs (selection keys) and providers ("provider <kind/name> <id>") through the accepted controller; `runAppEdit` shares one buffered reader across navigation and consent.
- Finding 2: `runApplicationApplyLifecycle` uses named result slots, so its deferred post-observation reaches the caller on success, failure and cancellation.
- Finding 3: after the in-lock source mutation the lifecycle re-authorizes and re-prepares retirement for the rebuilt resolved state instead of a zero/stale plan.
- Finding 4: realized identity/ownership is attested from the authoritative provider registry, unknown BEFORE inventory is rejected, and proposal-only metadata is never marked verified.
- Added `TestReview918*` regressions that drive the real `runApplicationApplyLifecycle` (not `lifecycleSeam`): populated after-facts, post-edit re-prepare, already-absent-not-applied, proposal-owner-not-verified, plus end-to-end `runAppEdit` cancel. Comments condensed to the #981 guideline.

Local: Go 1.26.9; `go build ./...`, `go vet ./cmd/baha`, `gofmt -l` clean, `source-readability-audit.sh` and `documentation-audit.sh` PASS, targeted `go test ./cmd/baha` (Edit/receipt/review families) green. Hosted CI run 39028330504 (base `d54ac358`, integration `10986a18`, demo pin `a9234790`): workflow policy, Exact Candidate, Trusted Plan, cli-build/vet/gofmt/guided-tests/source-contracts, wizard-app-edit-tests, Demo Pin and native `docker · lifecycle` + `podman · lifecycle` SUCCESS.

Boundary (not suppressed, no policy exception): `PR Selected Checks` FAILS with `coverage-unresolved` for `app_apply.go; app_apply_lifecycle.go; app_apply_result.go; app_apply_result_test.go; app_edit_apply_result.go` — the trusted planner has no resolved→coverage mapping for these lifecycle-hook paths; independent review must qualify them. #975 (persistent Target preferences) is now merged; the durable preference owner is available but this Edit connection remains source-manifest + registry based. Central `app edit` registration stays core-921. No merge, tag or self-acceptance.

### 2026-10-17 — Review corrections on candidate 4f8084eb (review)

Continued the same claim/branch/PR on `develop` `d54ac358`.

- Space input: the wizard classifier now strips only the line terminator, so a real space byte toggles the focused need while a bare Enter advances; regression feeds actual bytes, not the word "space".
- Registry capture: provider-registry identity/ownership is now captured with the runtime facts inside the existing Target lock (`evidence.Registry`), and the result projection reads that snapshot instead of re-reading the registry after the lock is released.
- runAppEdit cancel: replaced the permissive test with a registered existing app that must hydrate, reach the cancel path, return the cancel error and perform zero lifecycle runs and zero writes; an unexpected hydration error fails the test.

Local (Go 1.26.9): build/vet/gofmt clean, source-readability + documentation audits PASS, full `go test ./cmd/baha` green except the 3 pre-existing `TestExternalProviderRemoval*` ownership failures that reproduce identically on clean `develop`. CI run 39030528320 (head `4f8084eb`, base `d54ac358`, integration `a101f54`, PR mergeable): workflow policy, Exact Candidate, Trusted Plan, cli-build/vet/gofmt/guided-tests/source-contracts, wizard-app-edit-tests, Demo Pin, Runner Interface and native docker·/podman lifecycle SUCCESS.

Boundary (not suppressed, no policy exception): `PR Selected Checks` FAILS with `coverage-unresolved` for `app_apply.go; app_apply_lifecycle.go; app_apply_result.go; app_apply_result_test.go; app_edit_apply_result.go` — the trusted planner has no resolved→coverage mapping for these lifecycle-hook paths; independent review must qualify them. Central `app edit` registration stays core-921. No merge, tag or self-acceptance.

### 2026-10-17 — P1 security review #5558741957: native SQL material inventory (candidate fc28c06d)

- Continued exclusively existing core-918/PR #978, without live/native retest, self-qualification or merge. Independent review of exact prior head `2b7bce71` independently reproduced a pathname-only exception accepting symlink, group-writable and hardlinked `runtime/server-key.pem` despite the authoritative material observer rejecting ownership/protection. This is a P1 acceptance blocker.
- Product candidate `fc28c06d6b6cd44b255aac9c46c9cf7987268ba2` removes `sqlNativeMaterialInventoryAllowsPublicProjection`. The SQL `InventoryComplete` path now requires `observeOwnedProviderFiles` to return `complete=true` and no error; a successful independent SQL consumer query cannot override rejected files. Known generated path names are never sufficient by themselves. Safe inspected files retain eligibility; unknown, linked, unprotected or failed certificate inspection remains partial.
- Added real-observer fixture regressions for symlink, group-writable file and external hardlink at the known SQL key path, plus protected generated configuration control and invalid certificate. Existing actual Edit complete/unknown SQL partial regressions retained unchanged. Commit `a43746b0` introduced fix/tests and `fc28c06d` fixed formatting; new CI and exact-SHA isolated tests require inspection before claiming success.
- Original source candidate `a43746b0` CI run `39049339764` caught test formatting failure; corrected in `fc28c06d`. Original run must not be presented as green. Independent qualified coverage on the 12 outstanding paths is still required. No policy exception, merge or task acceptance.

- Verified exact product SHA `fc28c06d6b6cd44b255aac9c46c9cf7987268ba2` in an isolated complete Go 1.26.9 checkout: `gofmt` clean, `go test ./cmd/baha -run '^TestNativeSQLInventory' -count=1 -v` PASS (symlink, group-write, hardlink, safe projection, invalid certificate); `git diff --check` PASS. HF job: https://huggingface.co/jobs/ThunderHawk1080/6ad3a2575ccb47ba0f7bbf49. A broader `TestAppEdit` run in HF cannot establish the native Docker-backed success case (`container runtime orchestration not found`); this remains CI/local executor native ownership, not a source failure claim. Current exact-source CI: https://github.com/mcpdev80/baseharbor/actions/runs/39049469293 (queued/pending at check time). Planning `render/check` and 47/47 tests passed on prior handoff SHA `5d5e803`; final log update requires validation on its own SHA. Independent review and 12-file coverage remain unresolved.

### 2026-10-17 — P1 review corrected with generated-projection authority; exact native CI green

- Product PR #978 candidate `8105d26d1344ca2876a4e47750d32559fcb5d686` (base `d54ac358fb6a6b256164ac2689a33e981c013baa`) addresses review #5558741957 without reverting the fail-closed ownership protections. The intermediate strict-only candidate `fc28c06d` rejected genuinely generated PostgreSQL runtime/public PKI projections and failed the real complete Edit test, so it was superseded with a bounded generation/provenance check. This is recorded as a diagnosed substantive failure, not a successful accepted candidate.
- The current native SQL observer preserves the ordinary private material authority. Its narrow projection rule independently requires a protected directory chain, exact canonical generated file, native same-user regular-file metadata, no symlink or extra hardlink, no group/other write permissions, bounded stable read and expected content/type. The runtime public server certificate/key must exactly match its retained service-access material. The private key's original source is independently required to pass `ProtectedStateOwner` and `inspectProviderCertificateMaterial`; a missing/unprotected private source fails closed. A failed actual unknown material remains unverified and cannot be waived by filename. Nonpublic/unrecognized materials remain partial. Windows lacks an established public ACL authority and conservatively returns partial.
- New isolated Go 1.26.9 fixture tests prove real `observeOwnedProviderFiles` rejects symlink, group-writable and hardlinked known paths and verifies generated HBA content, permission and protected parent; existing true/partial Edit tests preserved.
- Exact final GitHub CI run: https://github.com/mcpdev80/baseharbor/actions/runs/39050448948 . All functional selected checks PASS: true wizard-app-edit-tests (including actual completed SQL Edit and honest partial), wizard-machine-adapter-tests, CLI gofmt/vet/build/guided, source contracts, trusted plan, exact candidate, focused Python, workflow/runner policy, Demo Pin, selected Docker lifecycle, selected Podman lifecycle. Isolated Go 1.26.9 targeted material tests, vet, build, formatting and diff check PASS: https://huggingface.co/jobs/ThunderHawk1080/6ad3a4a05ccb47ba0f7bc05f .
- Authoritative `PR Selected Checks` intentionally remains FAIL `coverage-unresolved` for 15 product paths: `cmd/baha/app_apply.go`, `app_apply_lifecycle.go`, `app_apply_result.go`, `app_apply_result_test.go`, `app_edit_apply_result.go`, `application_native_backend_impact.go`, `application_native_backend_impact_test.go`, `application_native_backend_observation.go`, `application_native_sql_projection.go`, `application_native_sql_projection_unix.go`, `application_native_sql_projection_windows.go`, `application_provider_impact.go`, `internal/application/backend_probe_test.go`, `internal/application/runtime_backend_probe.go`, `internal/application/runtime_postgres.go`. No CI/policy exception or self-qualification. Independent reviewer must assess the source safety, generated-projection authority and coverage mapping; no task acceptance or merge by author.

### 2026-10-18 — Independent P2 review PRR_kwDOURokFc8AAAABS249Bw (submitted 2026-10-17 22:50 UTC), bounded IO and executable production-gate regression

- Continued only core-918 / existing PR #978, current branch, preserving `8105d26d`. Current corrective product HEAD `95eed33e6a3852c21b8dc1a25ccc17e601f38da8`. New review `PRR_kwDOURokFc8AAAABS249Bw` found two P2 issues: the symlink/group-write/hardlink/invalid-certificate tests checked dead `sqlNativeFilesPermitCompleteInventory`, not the real SQL inventory OR exception, and `os.ReadFile` loaded all bytes before enforcing 1 MiB.
- Replaced unused helper with `sqlNativeMaterialInventoryPermitsSQLProbe` used identically by real `observeNativeBackendImpact` and safety fixtures. Negative cases exercise real `observeOwnedProviderFiles` and production decision; added invalid public X.509, missing/unprotected private-key source, HBA oversize, and post-inspection growth checks while preserving protected expected HBA case.
- Introduced `sqlReadBoundedProjection`: both metadata size check and `io.LimitReader(max+1)` on an opened, identity/owner-verified descriptor, with post-read `Lstat` and fail-closed size/identity checks; used for both projection and retained source. No secret content logged or exported. No policy modifications, live/native tests by author, self-qualification, or merge.
- Exact staged source compiled/tested on HF Go 1.26.9 `go test ./cmd/baha -run '^TestNativeSQL' -count=1 -v` (all pass), `go vet ./cmd/baha`, `go build ./cmd/baha`, `gofmt`; hosted job https://huggingface.co/jobs/ThunderHawk1080/6ad3fc3cc66288145226ceae . Exact final product CI to be inspected before independent handoff; previous 15-file coverage gate remains independently unresolved.

- Final exact product `95eed33e6a3852c21b8dc1a25ccc17e601f38da8` CI https://github.com/mcpdev80/baseharbor/actions/runs/39076940189 completed: wizard-app-edit-tests (existing genuine complete and partial paths), wizard-machine-adapter-tests, CLI vet/build/gofmt/guided, source contracts, trusted plan, exact candidate, Focused Python, workflow/runner policy, Demo Pin, Docker lifecycle and Podman lifecycle all SUCCESS. Isolated exact-SHA HF Go 1.26.9 `TestNativeSQL*`, go vet/build/gofmt/diff check PASS: https://huggingface.co/jobs/ThunderHawk1080/6ad3fce5c66288145226cf10. The required final `PR Selected Checks` remains **FAIL only for independent `coverage-unresolved`** on the same 15 listed paths as the prior P1 handoff. No self-qualification or policy adjustment. Await independent review of P2 fixes and independent path coverage acceptance. Product PR remains open/unmerged; author scope is finished and handed off.

### 2026-10-18 — Claim: policy integration #986 into #991

- Assigned implementation owner: this #991 policy integration session. Before implementation, verified both immutable inputs: #986 `7b666773c948fedef0ea337f6212ee982986c88d`, #991 `7bca9442dc87fd7a3c4cd89c82921f31e97570ba`.
- Shared file ownership is limited to `scripts/pr-check-runner.py`, `scripts/pr-gate-plan.py`, `scripts/test_pr_check_runner.py`, `scripts/test_pr_gate_plan.py` on existing #991 branch. Preserve both distinct trusted exact Go families, source SHA checks, Git fixtures and all prior CI fail-closed guards. #986 branch, #983 and product PRs must remain untouched. No develop merge, no policy acceptance.

### 2026-10-18 — Full integrated #991 review candidate

- Claim and four shared-file ownership recorded before implementation in prior handoff. Exact combined #991 head `e0a2f03b63806bd9f71e83cf403facd101ff58e8`, with source parent `7bca9442dc87fd7a3c4cd89c82921f31e97570ba` and reviewed #986 parent `7b666773c948fedef0ea337f6212ee982986c88d` (normal merge commit, no force-push).
- Preserved the two exact core-754 MCP test profiles with missing/skip/fail enforcement and unresolved source qualification; retained all four mandatory NativeSQL ownership/material safety tests and separate missing/skip/fail real Go fixtures. Preserved strict source-bound 21-file core-918 qualification, actual diff-base integration and unreviewed follow-up rejection. All existing planner/executor regression families retained.
- [Isolated HF job 6ad48a5cc6628814522723d6](https://huggingface.co/jobs/ThunderHawk1080/6ad48a5cc6628814522723d6): 48 planner tests PASS, 18 executor tests PASS, Python compile and diff check PASS. Exact integrated GitHub PR CI must be evaluated before acceptance. No source qualification, live test or PR merge to develop; #983 and product PRs unchanged. Independent Manager content and integration review required.

### 2026-10-18 — Corrected immutable integration candidate for independent review

- Candidate updated after GitHub CI revealed an accidental Python regex-string truncation in the first published merge tree (run 39113612029, red). That intermediate SHA `e0a2f03b63806bd9f71e83cf403facd101ff58e8` is **not** a valid candidate and must not be qualified. Exact corrected #991 SHA: `ba577f0384b291ad01f8e4530ffe80119aa34c06`. Its ancestry retains the reviewed #991/#986 inputs and a normal non-force branch update; #986 branch and #983/product PRs unchanged.
- Exact corrected source in isolated [HF job 6ad48b0ac662881452272467](https://huggingface.co/jobs/ThunderHawk1080/6ad48b0ac662881452272467): **48 planner tests PASS, 18 executor tests PASS**, including both exact core-754 MCP tests, all four mandatory NativeSQL tests with missing/skip/failure safety, actual core-918 Git diff-base merge proof, source/coverage negative cases. Compilation and diff check PASS. Requires independent Manager content review; no self-qualification.
- Targeted GitHub CI: [run 39113738227](https://github.com/mcpdev80/baseharbor/actions/runs/39113738227). Record its current results and final selected-check status before acceptance.
- Planning render/check and unit tests on current main: **245 tasks, 0 errors, 1 warning (unrelated #994 review task whose dependency remains unaccepted), 47 tests PASS**, render did not modify generated files ([HF 6ad48b3ac66288145227248d](https://huggingface.co/jobs/ThunderHawk1080/6ad48b3ac66288145227248d)). This other-session warning is not a #991 change and is not silenced or waived.

- Exact CI result on corrected `ba577f0384b291ad01f8e4530ffe80119aa34c06`: run `39113738227` completed. Trusted Plan, Workflow Policy, Focused Python, pr-planner-tests, ci-executor-verifier-tests and ci-policy **PASS**. `PR Selected Checks` deliberately **FAIL CLOSED** only for `coverage-unresolved` on `scripts/pr-check-runner.py` and `scripts/test_pr_check_runner.py`; independent source-bound qualification is still required and not granted here.

### 2026-10-18 — Normal develop merge into #991, conflict-resolved review candidate

- Completed #983's canonical CI-coverage task separately with Maintainer review [5562448322](https://github.com/mcpdev80/baseharbor/pull/983#pullrequestreview-5562448322), green [CI 39115837200](https://github.com/mcpdev80/baseharbor/actions/runs/39115837200), and verified develop merge `980e8db8b93c09db61ac8a0ea873bc6f43d1dedf`. This is prior policy authority only, **not** approval for the new #991 merge resolution.
- Existing #991 source before integration: `ba577f0384b291ad01f8e4530ffe80119aa34c06`. Merged trusted develop `980e8db8b93c09db61ac8a0ea873bc6f43d1dedf` with actual two-parent merge and manual resolution in `scripts/test_pr_gate_plan.py`; `scripts/pr-gate-plan.py` retains both #983 source bindings and core-754/core-918 rule/test requirements. Exact independently reviewable NEW #991 candidate: `eeda633071714a0b43551ab947ad036ffaac1b1b`. No force-push, no PR merge to develop, no edits to #984 or product PRs.
- Exact published commit isolation [HF 6ad499b7c662881452272cc9](https://huggingface.co/jobs/ThunderHawk1080/6ad499b7c662881452272cc9): 52 Planner tests, 18 trusted Executor tests, 10 Diff-Base tests PASS, Python compilation and diff check PASS. Both exact core-754 MCP tests, four mandatory NativeSQL security tests, missing/skipped/failed execution protection and existing source-status/fresh Git integration regressions are retained. GitHub [run 39117817159](https://github.com/mcpdev80/baseharbor/actions/runs/39117817159): Trusted Plan, workflow policy, Focused Python, planner, CI policy and executor/verifier PASS; final `PR Selected Checks` intentionally BLOCKED for the two unreviewed executor source files.
- Additional exact real-Git [HF 6ad49aebc662881452272d4a](https://huggingface.co/jobs/ThunderHawk1080/6ad49aebc662881452272d4a): Diff-Base resolves the genuine develop merge-base and all four changed file/status pairs; the old `CORE_991_REVIEWED_HEAD` clean-merge proof is **false** for this manual conflict resolution, and the authoritative Planner returns `coverage_status: unresolved`. No automatic qualification or self-exception. Manager must independently review the new conflict-resolution SHA.


### 2026-10-18 — #991 latest develop integration; independent handoff, no acceptance

- Existing independently reviewed #991 candidate `eeda633071714a0b43551ab947ad036ffaac1b1b` (review [5562557553](https://github.com/mcpdev80/baseharbor/pull/991#pullrequestreview-5562557553)) was normally integrated with develop `58efa1a3bc796f93f0ddead7ca0042e37bbd0705` as its second parent, with **no Git merge conflicts**. New two-parent policy candidate `fd475ec7ca099f132284d2a0813fa451f6a2c480`, reproduced real Git merge tree `fe1d0f0c17dc40b77cae58d9a5cff1b85637db45`. The merged files preserve accepted #983/#982/#997 coverage bindings, core-754 MCP twin suites, four native SQL material-security tests and exact Missing/Skip/Fail blocking. Four policy/test files remain in this #991 PR against develop.
- Targeted [CI 39123282022](https://github.com/mcpdev80/baseharbor/actions/runs/39123282022) is the new merge-candidate CI; required `PR Selected Checks` determines final qualification. Review 5562557553 qualifies the **prior** source and does not automatically qualify new integration. No self-qualification, coverage exception, runtime/live test or merge. Keep the existing core-918 owner/parallel claims; #978 source task is not accepted through this policy handoff.


### 2026-10-18 — #991 second regular latest-develop integration

- The first #991 integration `fd475ec7ca099f132284d2a0813fa451f6a2c480` was valid as a Git merge but its PR CI [39123282022](https://github.com/mcpdev80/baseharbor/actions/runs/39123282022) failed closed on `integration_sha_mismatch` after develop advanced during the run. No eligibility or CI bypass inferred.
- Integrated then-current develop `8e77b70496df7543d1bd6e9c02c2a31e6a7a256d` again by **normal conflict-free two-parent merge** on the existing #991 branch; new exact SHA `bbf9e009eab694903d2ea256168bf56c178cff1d`, genuine Git merged tree `84b0d9388d394a7a3388210ec4cf204db399e35e`. All newly accepted #984 files are retained with the previously accepted #982/#983/#997 coverage; both core-754 MCP families, four native SQL safety tests and Missing/Skip/Fail remain. No conflict-resolution edits were necessary.
- New exact candidate [CI 39123482633](https://github.com/mcpdev80/baseharbor/actions/runs/39123482633) must pass the mandatory finalcheck before source qualification. Independent review 5562557553 applies to the former `eeda6330` content, not an automatic acceptance of this integration. No live tests, self-qualification or merge. Product #978 and parallel owners remain unchanged.


### 2026-10-18 — Exact #991 follow-up CI SUCCESS, independent Manager review boundary

- [Actions 39123482633](https://github.com/mcpdev80/baseharbor/actions/runs/39123482633), same exact #991 candidate `bbf9e009eab694903d2ea256168bf56c178cff1d`: first attempt `PR · Focused Python` failed on transient Python `TemporaryDirectory` Git-fixture cleanup (not on coverage logic). Failed jobs only rerun **on unchanged source**; final workflow **COMPLETED SUCCESS**, `PR Selected Checks`, Trusted Plan, Focused Python, CI-policy, actionlint, planner and executor/verifier validations **all SUCCESS**. Previous run 39123282022 legitimately failed closed on stale-base integration SHA. No CI bypass, no source changes for retry, no runtime/live tests.
- Current exact integrated SHA is offered for **independent Manager review**, not implementer self-qualification. Previous independent content review 5562557553 only covers prior source `eeda6330`; preserve review/approval boundaries. Product PR #978 remains separate and is not accepted by this CI policy run.

### 2026-10-18 — Trusted CI prerequisite #991 accepted and merged

- Independent final integration review [5562769772](https://github.com/mcpdev80/baseharbor/pull/991#pullrequestreview-5562769772) accepts exact `bbf9e009eab694903d2ea256168bf56c178cff1d`. Full delta against reviewed eeda contains only trusted develop changes; runner/test unchanged, all four NativeSQL safety and both core-754 exact MCP families retained.
- Actual [CI 39123482633](https://github.com/mcpdev80/baseharbor/actions/runs/39123482633) latest attempt fully green including mandatory authenticated PR Selected Checks. Focused Python logs confirm 53 planner, 18 runner and 10 diff-base tests executed. Only failed jobs retried on unchanged SHA.
- PR #991 regularly squash-merged to develop `9f622e6ed87f48436d7f15bfc0d66080ae1130cd`; no self-approval or CI bypass. CI prerequisite delivered, not acceptance of product core-918/#978 or #985.
- Assigned next product integration: existing #978 owner integrates current develop normally, preserving reviewed 95eed33e implementation and all safety rules, then evaluates all required CI including four actual NativeSQL test families and native selected gates. Bring exact source/CI and validated Planning handoff to Manager for final merge. Conflicts need independent inspection, never inherited qualification. Core-918 remains open until actual product merge and acceptance.

### 2026-10-18 — Product PR #978 current develop integration

- Existing separately reviewed product source `95eed33e6a3852c21b8dc1a25ccc17e601f38da8` was preserved as first parent in a **conflict-free normal merge** of current develop `9f622e6ed87f48436d7f15bfc0d66080ae1130cd` (contains merged trusted-policy #991). New exact product PR #978 head `288c3a98f043671bbd80a6824894c632421f9b4e`, real reproduced Git merge tree `1d759a5349e3b5b289599a119d5b4615e0b52ad6`. No product-source rewrites, manual conflict resolution or policy bypass.
- Exact new candidate requires full targeted CI, particularly 4 mandatory NativeSQL safety tests, real Edit success/partial and both Docker/Podman selected lifecycle gates, plus authenticated `PR Selected Checks`. Source review applies to original content, not automatic acceptance of this merge. Manager handoff only on complete green CI, no author merge or live testing.


### 2026-10-18 — #978 exact targeted CI green; Manager merge handoff

- PR #978 actual current integrated source `288c3a98f043671bbd80a6824894c632421f9b4e` preserves reviewed product implementation `95eed33e6a3852c21b8dc1a25ccc17e601f38da8` unchanged; clean regular integration of `develop` `9f622e6ed87f48436d7f15bfc0d66080ae1130cd` includes merged #991 trusted policy. Exact merge tree `1d759a5349e3b5b289599a119d5b4615e0b52ad6` reproduced from genuine Git merge.
- [GitHub Actions 39124293692](https://github.com/mcpdev80/baseharbor/actions/runs/39124293692) **COMPLETED SUCCESS**: both selected Docker/Podman lifecycle matrix gates, four required NativeSQL security tests, Edit success/partial, guided/machine, CLI build/vet/gofmt, source contracts, Focused Python, Demo Pin, Exact Candidate, Runner Interface, Trusted Plan, Workflow policy and mandatory authenticated `PR Selected Checks` **all SUCCESS**. No CI bypass, no new source binding or self-qualification.
- **Manager merge handoff** for exact current SHA, contingent on independent maintainer approval; implementation owner does not merge. No author live testing; all runtime proof is hosted selected CI.

### 2026-10-18 — Product core-918 independently accepted and merged

- Final Maintainer integration review [5563005368](https://github.com/mcpdev80/baseharbor/pull/978#pullrequestreview-5563005368) accepts exact `288c3a98f043671bbd80a6824894c632421f9b4e`. Reviewed product source `95eed33e` unchanged; only accepted develop CI/Inspect changes integrated normally. Independent trusted qualification delivered through #991.
- Actual [CI 39124293692](https://github.com/mcpdev80/baseharbor/actions/runs/39124293692) fully green, including mandatory PR Selected Checks, all four actual NativeSQL safety tests, genuine Edit success/partial, Machine, Guided, CLI/source checks and both selected Docker/Podman lifecycle gates.
- Regular Maintainer squash merge completed: `f2bad5efa27fa2a791e5b357509af92d8861a3f1`. Product task accepted/closed. No self-approval, mandatory CI bypass or extra manager live tests.
- Central CLI/MCP registration remains core-921; release acceptance is not granted. Re-render current Planning main to expose newly satisfied dependencies and preserve all parallel work. Executable Planning render/check/tests not claimed by offline manager.
