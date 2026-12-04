---
id: t-20261116-r28-bug-capability-permissions
card_number: 0428-291
card_short_title: Scope inferred provider grants
type: bug
areas: [security]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: RabbitMQ is listed as replaceable Compose infrastructure yet Messaging Queue was not preselected; baha app init proposed…
kanban_title: 0428-291 · Scope inferred provider grants
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1864"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1864", "https://github.com/mcpdev80/baseharbor/pull/1865", "https://github.com/mcpdev80/baseharbor/actions/runs/46574545161", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-w492-requalification.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-codex-review-r1.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-codex-review-r2.md", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-w507-r3-handoff.md", "https://github.com/mcpdev80/baseharbor/pull/1945", "https://github.com/mcpdev80/baseharbor/actions/runs/47247506225", "https://github.com/mcpdev80/baseharbor/actions/runs/47269421217", "https://github.com/mcpdev80/baseharbor/actions/runs/47276530709", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925", "https://github.com/mcpdev80/baseharbor/commit/1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db", "https://github.com/mcpdev80/baseharbor/commit/05e6842d87dbf419bfaa9f518877c6b415c01dba", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144883489503", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498650", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498852", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498690", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498682", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498765", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144873916381", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144873916490", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144874529071", "https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144874529082"]
active_pr: 1864
head_sha: 1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db
kanban_scope: [cmd/baha/app_init_detection.go, cmd/baha/app_init_selection.go, cmd/baha/app_init_prompts.go, cmd/baha/app_init_runtime_permission_scope_test.go, cmd/baha/app_init_wizard.go]
kanban_acceptance: ["Preserve RabbitMQ preselection behavior and the attribution-bound runtime.create guard; changes remain limited to the five assigned app-init paths.", "Qualify the exact current-base candidate with the required Hosted CLI, affected-package, Docker and rootless-Podman checks. Do not start CI manually. Record exact head, merge witness, and terminal results.", "Fulfilled in two stages: Stage A recorded Review with exact merge head 1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db; Stage B recorded the live GitHub witness for merge 05e6842d87dbf419bfaa9f518877c6b415c01dba and accepted this card."]
merge_heads: ["mcpdev80/baseharbor#1864@1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db"]
---

- [x] t-20261116-r28-bug-capability-permissions · Scope inferred provider grants #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/security #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor#1864](https://github.com/mcpdev80/baseharbor/pull/1864)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1864), [proof 2](https://github.com/mcpdev80/baseharbor/pull/1865), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46574545161), [proof 4](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-w492-requalification.md), [proof 5](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-codex-review-r1.md), [proof 6](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-codex-review-r2.md), [proof 7](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-291-w507-r3-handoff.md), [proof 8](https://github.com/mcpdev80/baseharbor/pull/1945), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47247506225), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/47269421217), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47276530709), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925), [proof 13](https://github.com/mcpdev80/baseharbor/commit/1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db), [proof 14](https://github.com/mcpdev80/baseharbor/commit/05e6842d87dbf419bfaa9f518877c6b415c01dba), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144883489503), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498650), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498852), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498690), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498682), [proof 20](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498765), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144873916381), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144873916490), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144874529071), [proof 24](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144874529082)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor#1864](https://github.com/mcpdev80/baseharbor/pull/1864)  
**Source:** 
<!-- /generated:links -->

## Current live lane — 2026-12-04

Maintainer work is active on PR #1864 at exact head `82096141867cb471cda7c5d14b6aea38f107cf5f`, based on current develop `e2d6abec6ee343a7acb40c553b129eba4c58620b`. Exact-head Hosted run [47269421217](https://github.com/mcpdev80/baseharbor/actions/runs/47269421217) is queued; no checks or acceptance are complete yet. Preserve the existing five-path scope and owner hold, and wait for terminal required gates before review.

## Current prerequisite note — 2026-12-04

Core PR [#1945](https://github.com/mcpdev80/baseharbor/pull/1945) supplies the prerequisite catalog binding for `app_init_runtime_permission_scope_test.go` to the existing Docker and Podman data-capabilities checks. The prerequisite merged at `52608e969fa3f097c8824b059e29df0b98018a83` after [run 47246643065](https://github.com/mcpdev80/baseharbor/actions/runs/47246643065) and its required check passed. On product head `c3258c1b01ecbb32c22c0a3106d11511ba8ac120`, [run 47247506225](https://github.com/mcpdev80/baseharbor/actions/runs/47247506225) passed all four selected and native Docker and Podman data-capabilities jobs. Its [CLI-2 job](https://github.com/mcpdev80/baseharbor/actions/runs/47247506225/job/144754554048) stopped at a separate ambiguous Compose classification guard before testing the intended permission attribution. Follow-up head `15524fba6bc668d0a54e6a1260bba238c4fa4522` corrects that fixture. [Run 47250666723](https://github.com/mcpdev80/baseharbor/actions/runs/47250666723) is the follow-up qualification run. The card stays open until the required product checks and merge are verified.

## Goal

RabbitMQ is listed as replaceable Compose infrastructure yet Messaging Queue was not preselected; `baha app init` proposed `object-storage.s3/v1 runtime.create` for all 12 workload services despite no identified S3 capability. Distinguish a conservative optional toggle from a false detection; avoid universal runtime grants.

## Reproduction (2026-11-16 J-Commerce live test)

Init J-Commerce and inspect queue default, Runtime API operation discovery and list of services allowed to use `runtime.create` including caddy/cadvisor/prometheus.

## Acceptance

- When replaceable RabbitMQ is positively identified, preselect Messaging Queue with a reason; absent or ambiguous evidence leaves it optional and unselected. Queue selection must not broaden runtime.create grants.
- Ensure provider suggestions and default selections are consistent with confidence and show why. Runtime operation grants are least privilege, tied to observed consumers or affirmative explicit selection. No automatic broad permission to unrelated services; negative security tests.
- Preserve existing BaseHarbor safety, immutable candidate consent, source ownership and shared-provider isolation. Never bypass preflight or delete foreign resources.
- Include positive/negative regressions and classify baseline-red vs candidate-green.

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

- Owned files or areas: `cmd/baha/app_init_detection.go`, `cmd/baha/app_init_selection.go`, `cmd/baha/app_init_prompts.go` (purpose-bound addition for the visible preselection reason), `cmd/baha/app_init_runtime_permission_scope_test.go`, `cmd/baha/app_init_wizard.go` (purpose-bound addition per earlier Luna disposition).
- Shared files: none; preserve the PR #1864 branch and integrate `origin/develop` only with a normal merge.
- Coordinate any newly discovered shared CLI, wizard, lifecycle or provider file with its current owner before changing it; do not broaden permissions.

## Handoff

- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.
status_note: "owner-verified order 06:5xZ: #1865 ACCEPT c651db3/run 45868149534 (merge HELD under freeze, comment 7199319282); consumer chain #1864 <- #1865: requalify #1864 only after actual baseline landing + fresh consumer exact-head CI"

## Handoff to Codeman (2026-11-29)

PR #1864 is open at b9675cc0b6dc and behind develop. The prior handoff flags foreign commits and disjoint ancestry. Inspect the protected workspace and consider a fresh replacement branch/PR under repository rules; no force push. Preserve original evidence.

## Historical Plan acceptance disposition — 2026-11-30

Plan PR #144 proposed the explicit RabbitMQ criterion above; it is recorded here without changing this card’s existing owner or wait state. Product PR #1864 remains open and requires its own current candidate and qualification.

## Superseded Plan PR disposition — 2026-11-30

Plan PR [#144](https://github.com/mcpdev80/baseharbor-plan/pull/144) was closed after its intended RabbitMQ criterion was added to this current card and the unrelated old stack was separately dispositioned. Its head `1f577784798154c2edc8aee59bcdfe7fc577fea9` and branch history remain available. Product #1864 remains open and unaccepted.


## Luna readiness update — PR #1864 (2026-12-01)

PR #1865 merged at `c651db35f34ae7f1d11279e0edb67171d2e3d200` on 2026-11-26, satisfying the baseline prerequisite. PR #1864 is OPEN at `b9675cc0b6dc8fee0d96015c778d0645365acc5a`; its recorded base `c167fa5dd323ae0746385caa2bdb8364ec7ad03f` is behind current `origin/develop` `96f18baafd6cf25705a6c6c13324ca5de06324a9`. Run `45908303397` and `PR Selected Checks` integration 15368 passed on the old exact head. The next lane must refresh PR/develop, normally merge current `origin/develop`, preserve the then-authorized write-set (as updated by later scope corrections), and run/monitor the required focused Hosted checks on the resulting exact head. No local tests, merge or acceptance.

## Luna scope correction — w492 handoff 1531 (2026-12-01)

Flash reports that candidate `63a2d9df5103b5bd93fd8a76792bf4bc69a50e93` includes `cmd/baha/app_init_wizard.go` in addition to the three listed files, and that its Git identity resolves to the foreign w424 configuration. I authorize `cmd/baha/app_init_wizard.go` as one purpose-bound scope addition for this card: the wizard change is part of the same guided-init capability and reasoning path required by the accepted behavior. The exact write-set for the current correction is therefore these four files: `cmd/baha/app_init_detection.go`, `cmd/baha/app_init_selection.go`, `cmd/baha/app_init_runtime_permission_scope_test.go`, and `cmd/baha/app_init_wizard.go`. No other files are authorized.

The same w492 lane may correct the identity on the existing assignment, integrate current `origin/develop` with a normal merge, and add a forward commit with the canonical lane identity; do not rewrite or force-push existing history. Update evidence to explain the identity contamination and the purpose-bound wizard file. Run and observe the required Hosted checks on the resulting exact head before handoff. This disposition does not accept or merge PR #1864.

## Luna requeue after independent review r1 (2026-12-01)

Independent review of PR #1864 at `882ad82bd31da37e84ae8d6b78ebf2441330684e` returned REQUEST-CHANGES; see [review evidence](../evidence/2026-12-01/0428-291-codex-review-r1.md). The Messaging Queue capability is still not among the guided defaults, so the positive RabbitMQ path remains deselected unless the user enters it manually. The existing positive test forces selection and does not prove the default. Add a deterministic regression for the default and visible reason, retaining optional behavior for absent or ambiguous findings.

The contract's red-first requirement is also unmet. Demonstrate the regression test failing against the pre-fix behavior and passing after the fix using Hosted CI only; do not run tests locally. Keep test and product fix in this same PR and the four-file write-set already authorized above. Refresh PR #1864 and current develop (`64a16557d2a1493a15acbb8dffb464866c2471ee` was the last verified develop head), merge current `origin/develop` normally, and record exact-head Hosted evidence. w492 is released; the stale owner is cleared and the card is Ready for a fresh unique claim. No force-push, cherry-pick, acceptance or merge.

## Interim progress — w492 handoff 1537 (2026-12-01)

Flash reports forward commit `882ad82bd3` on top of `63a2d9df51`, authored with the exact w492 lane identity and without rewriting history. GitHub independently confirms PR #1864 head `882ad82bd31da37e84ae8d6b78ebf2441330684e` and run `46574545161` is `in_progress` on that same SHA. w492 is observing the run. Keep this card active and do not accept or merge until terminal run evidence and the remaining task evidence are checked.

## Luna review handoff (2026-12-01)

PR #1864 is at exact head 882ad82bd31da37e84ae8d6b78ebf2441330684e. Run 46574545161 completed success on this head; run 46571270388 completed success on parent 63a2d9df5103b5bd93fd8a76792bf4bc69a50e93. GitHub reports identical tree SHA 32db66bb8595fbc72cda078d5e6788c4a043b1a6 for both; PR Selected Checks succeeded on both. Current PR diff is exactly the four authorized files. The current run executed Docker data-capabilities successfully; Podman and HA lanes were skipped. Independent review must assess acceptance criteria and confirm skipped runtime lanes are not applicable to this wizard-only change. Do not accept or merge before independent review.


## Luna-Disposition nach unabhängiger Review r2 — 2026-12-01

Review r2 von PR #1864 fordert Änderungen: Der geforderte Default-Wirkpfad ist noch nicht implementiert; `app_init_selection.go` setzt keinen Messaging-Queue-Default, und die Ein-Instanz-Promptlogik zeigt keinen Defaultgrund. Die vorhandenen positiven Tests tippen die Auswahl manuell. Außerdem fehlt der geforderte Hosted Red-first-Nachweis; Compile-Abwesenheit ist kein roter Lauf. Details stehen in [Review r2](../evidence/2026-12-01/0428-291-codex-review-r2.md).

Ich requeue die bestehende Karte und erweitere den Write-Set zweckgebunden um `cmd/baha/app_init_prompts.go`, damit Default und sichtbarer Grund gemeinsam umgesetzt und getestet werden. Exakter Write-Set: `cmd/baha/app_init_detection.go`, `cmd/baha/app_init_selection.go`, `cmd/baha/app_init_prompts.go`, `cmd/baha/app_init_runtime_permission_scope_test.go`, `cmd/baha/app_init_wizard.go`. Keine zusätzlichen Dateien, keine Änderung an runtime.create-Grenzen, optionalem Verhalten bei fehlender/ambiger Evidenz oder Auth/Consent.

Red-first ist Hosted-only: zuerst die deterministische Regression als Test-only Vorwärtscommit auf demselben PR-Kandidaten, passenden Hosted-Lauf bis terminal beobachten und den exakten Baseline-FAIL belegen; danach die Produktkorrektur in demselben PR und frische Hosted-Prüfungen auf dem exakten End-Head. Keine lokalen Tests, kein Force-Push/Cherry-pick, kein PR-Accept oder Merge. PR #1864 bleibt der einzige Kandidat.


## Luna-Disposition r3 — 2026-12-01

Flash verifizierte w507-END, #1864 exact head `84c687ea2f192a45a355da0f47fd6a2c76b50d6d` und Hosted run `46629234705` success einschließlich cli-0 und `PR Selected Checks` (Integration 15368). Baseline run `46623215330` ist am Test-only head `df004aae73` rot an `TestMessagingQueuePreselectsOnDefaultNoManualEntry`; damit ist die Hosted red-first-/candidate-green-Kette dokumentiert. Karte geht zur unabhängigen r3-Prüfung auf `review`; noch keine Akzeptanz oder Merge. Die Worker-Akte enthält außerdem widersprüchliche Angaben zu lokalen Testausführungen (`go test`/Red-Proof trotz Hosted-only-Regel); dieser Prozessbefund ist ausdrücklich Teil der Review-Eingabe und lokale Resultate zählen nicht als Evidence. Vollständige Akte: [w507 r3 handoff](../evidence/2026-12-01/0428-291-w507-r3-handoff.md).


## Current normal-base candidate — 2026-12-04

The previous candidate `8ef35402eefc751ea5c6d6d0f1f6d0b499c77599` passed exact run [47276530709](https://github.com/mcpdev80/baseharbor/actions/runs/47276530709), including CLI checks and both Native and Atomic Docker/Podman data-capabilities. It is now strictly behind the merged #1952 scheduler update at `9805f259044f00843f787fea3874c2a1f0009d25`; do not use that green run as current-head qualification.

Historical pre-merge candidate status: #1864 was OPEN at `1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db` on base `9805f259044f00843f787fea3874c2a1f0009d25`, with Hosted run [47282630925](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925) pending. This state was superseded by the verified merge and terminal run recorded below.


## Stage A — merged candidate in Review — 2026-12-04

Core PR [#1864](https://github.com/mcpdev80/baseharbor/pull/1864) is MERGED. The exact reviewed head `1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db` merged into base `9805f259044f00843f787fea3874c2a1f0009d25` as `05e6842d87dbf419bfaa9f518877c6b415c01dba`; merge tree `b90819b685cc1b1bf900a6db3acdd62390a4f161` and both parents were independently read from the public GitHub commit API and match the supplied private merge witness. The PR's effective diff is exactly the five assigned app-init paths.

Exact PR run [47282630925](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925) completed success on `1a077d...`: Required PR Selected Checks [144883489503](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144883489503), affected Go [144872498650](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144872498650), all four CLI shards (including `cli-0`/`cli-1`/`cli-2`), Native Docker/Podman data-capabilities [144873916381](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144873916381) / [144873916490](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144873916490), and Atomic Docker/Podman data-capabilities [144874529071](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144874529071) / [144874529082](https://github.com/mcpdev80/baseharbor/actions/runs/47282630925/job/144874529082). Named CLI regressions observed passing include `TestMessagingQueuePreselectsOnDefaultNoManualEntry`, `TestMessagingQueueMultipleDetectionsStayUnselected`, `TestGenericServiceInstancePromptsPreserveMultiDetectedDefaults`, `TestQuickRuntimePermissionScopesToObservedConsumer`, `TestGuidedRuntimePermissionRequiresAffirmativeSingleServiceSelection`, `TestMessagingQueueDefaultNamedInstanceIsSelectableAndGenericDefaultsStayUnchanged`, and `TestMessagingQueueStaysOptionalWhenAmbiguous`.

Independent product review approved the same four product-file blobs in the final PR head; the final test-file adjustment is the independently approved fixture-only change `15524fba6bc668d0a54e6a1260bba238c4fa4522`, whose test blob matches this head exactly. It removes an ambiguous synthetic third Compose service and tightens the intended two-workload assertions. The older 0428-379 gate-diagnosis card remains historical and is not treated as product acceptance evidence.

Stage A recorded Review only, with `merge_heads` bound to the full PR head above. Stage B then wrote the live GitHub witness and completed the scoped acceptance below.


## Stage B — live merge witness and acceptance — 2026-12-04

`scripts/witness.py write mcpdev80/baseharbor 1864 --head 1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db` queried the live GitHub API and recorded PR #1864 as `closed`/`merged`, exact head `1a077d3213f9d4c3ae8d2c205fd58b9c1f9391db`, merge `05e6842d87dbf419bfaa9f518877c6b415c01dba`, base ref `develop`, merged at `2026-12-04T07:05:09Z`. This matches the verified merge parents/tree and exact successful Hosted run recorded above. The witness is in `migration/witness/records.json`; `merge_heads` remains bound to the exact reviewed PR head.

0428-291 is accepted and closed. This closes only the scoped #1864 product card; the older 0428-379 diagnosis remains a separate historical task.
