---
id: t-20261116-r28-bug-installation-reset-recovery
card_number: 0428-287
card_short_title: Unblock full installation rese
type: bug
areas: [lifecycle]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "baha destroy --yes selects all owned resources, asks for two current-plan confirmations plus deletion consent, but aborts…"
kanban_title: 0428-287 · Unblock full installation rese
priority: critical
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1927", "mcpdev80/baseharbor#1952", "mcpdev80/baseharbor#1954"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/pull/1927", "https://github.com/mcpdev80/baseharbor/actions/runs/46689498605", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-386-pr1927-evidence-gap-diagnosis.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46687180470/job/142784493986", "https://github.com/mcpdev80/baseharbor/pull/1952", "https://github.com/mcpdev80/baseharbor/commit/9805f259044f00843f787fea3874c2a1f0009d25", "https://github.com/mcpdev80/baseharbor/actions/runs/47276996814", "https://github.com/mcpdev80/baseharbor/actions/runs/47276996814/job/144865170962", "https://github.com/mcpdev80/baseharbor/actions/runs/47281802589", "https://github.com/mcpdev80/baseharbor/pull/1954", "https://github.com/mcpdev80/baseharbor/actions/runs/47280214030", "https://github.com/mcpdev80/baseharbor/actions/runs/47280214030/job/144866597665", "https://github.com/mcpdev80/baseharbor/actions/runs/47280214030/job/144878842217", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123126980", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123127054", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123127073", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244335", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244373", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244403", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244896", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227776", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227932", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227959", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124228086", "https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145138640140", "https://github.com/mcpdev80/baseharbor/commit/95a563d473a4f06237c6f890f716ebe22771f982"]
kanban_scope: [cmd/baha/application_destroy_authorization.go, cmd/baha/w287_destroy_after_failed_apply_test.go, cmd/baha/installation_reset_preservation_test.go, scripts/pr-gate-coverage.json, cmd/baha/app_lifecycle.go]
kanban_acceptance: ["For an explicitly authorized installation reset, route only unfinished unmaterialized apply records through incomplete-inventory recovery; stopped and partially materialized records use the normal union-retirement plan.", "Preserve preflight and authorization, immutable-candidate consent, source ownership, and shared, foreign, or ambiguous provider resources. Report retained items, complete only verifiably app-owned Core/provider/registry cleanup idempotently, and never use broad docker prune.", "Historical baseline RED: on test-only head 6893927fc4165f10ecc1914c274d91f705288f10, CLI-2 job 142784493986 failed TestInstallationResetPreservesSharedForeignProvider and TestW287DestroyAfterFailedApplyReturnsZero; the enclosing run 46687180470 was cancelled after that job completed.", "Exact candidate GREEN: PR #1927 head 974f50d130688c65cf07baf668aa90e62d32de7e passed six CLI regressions in run 47356690038: TestInstallationResetPreservesSharedForeignProvider and TestW287DestroyAfterFailedApplyReturnsZero (cli-2); TestW287DestroyFailedApplyIdempotent and TestW287DestroyStoppedAppRetiresNotRecovery (cli-0); TestW128DestroyAfterInterruptedFirstApplyReconcilesRetainedOwners and TestW287DestroyPartiallyMaterializedAppRetiresNotRecovery (cli-1).", "The same exact-head run 47356690038 passed all eight existing Native and Atomic Docker/Podman runtime jobs and PR Selected Checks job 145138640140. The reviewed PR head was protected-merged as 95a563d473a4f06237c6f890f716ebe22771f982; merge witness binds PR #1927 to head 974f50d130688c65cf07baf668aa90e62d32de7e."]
merge_heads: [mcpdev80/baseharbor#1927@974f50d130688c65cf07baf668aa90e62d32de7e, mcpdev80/baseharbor#1952@6aa6e3d24f148bceee9700c6d9dd7ebec6a76cc0, mcpdev80/baseharbor#1954@ece01af1d16f58c33d51caff3df5eb6d147bad43]
---

- [x] t-20261116-r28-bug-installation-reset-recovery · Unblock full installation reset #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/lifecycle #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** critical  
    **PR:** [baseharbor#1927](https://github.com/mcpdev80/baseharbor/pull/1927), [baseharbor#1952](https://github.com/mcpdev80/baseharbor/pull/1952), [baseharbor#1954](https://github.com/mcpdev80/baseharbor/pull/1954)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/1927), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46689498605), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-12-01/0428-386-pr1927-evidence-gap-diagnosis.md), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46687180470/job/142784493986), [proof 5](https://github.com/mcpdev80/baseharbor/pull/1952), [proof 6](https://github.com/mcpdev80/baseharbor/commit/9805f259044f00843f787fea3874c2a1f0009d25), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/47276996814), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/47276996814/job/144865170962), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/47281802589), [proof 10](https://github.com/mcpdev80/baseharbor/pull/1954), [proof 11](https://github.com/mcpdev80/baseharbor/actions/runs/47280214030), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/47280214030/job/144866597665), [proof 13](https://github.com/mcpdev80/baseharbor/actions/runs/47280214030/job/144878842217), [proof 14](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123126980), [proof 16](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123127054), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123127073), [proof 18](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244335), [proof 19](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244373), [proof 20](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244403), [proof 21](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244896), [proof 22](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227776), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227932), [proof 24](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227959), [proof 25](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124228086), [proof 26](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145138640140), [proof 27](https://github.com/mcpdev80/baseharbor/commit/95a563d473a4f06237c6f890f716ebe22771f982)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** critical  
**PRs:** [baseharbor#1927](https://github.com/mcpdev80/baseharbor/pull/1927), [baseharbor#1952](https://github.com/mcpdev80/baseharbor/pull/1952), [baseharbor#1954](https://github.com/mcpdev80/baseharbor/pull/1954)  
**Source:** 
<!-- /generated:links -->

## Goal

`baha destroy --yes` selects all owned resources, asks for two current-plan confirmations plus deletion consent, but aborts because application destroy preflight fails on retained provider ownership. Global XDG state and Core resources remain; user had to manually delete Docker resources and BaseHarbor directories.

## Reproduction (2026-11-16 J-Commerce live test)

Start Core; create the same failed J-Commerce app registration; run `baha destroy --yes`; consent three times. Inspect cleanup report: app FAILED, target-runtime SKIPPED, xdg-data/config SKIPPED.

## Acceptance

- An explicitly authorized installation destroy handles unmaterialized/broken app records without bypassing authorization or deleting ambiguous/foreign resources. Clearly enumerate preserved items, finish verifiable owned Core/provider/registry cleanup and rerun idempotently. Native Docker and rootless Podman coverage; no broad docker prune.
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

- Coordinate shared CLI, wizard, lifecycle and provider files with existing v0.4.28 CLI redesign owners; no competing writes or blanket permissions.

## Historical review evidence — 2026-12-04

Core #1927 was protected-merged as `95a563d473a4f06237c6f890f716ebe22771f982` from exact reviewed head `974f50d130688c65cf07baf668aa90e62d32de7e` on base `459770def8953f087bd995980016d498013a00b6`; merge tree `202da0c57caf86fa352a57c6424460cb3f6997e9` matches the reviewed tree. Hosted run [47356690038](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038) completed SUCCESS with all eight existing runtime jobs: Native Docker guided/data-capabilities [145123244335](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244335), [145123244373](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244373); Native Podman guided/data-capabilities [145123244896](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244896), [145123244403](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123244403); Atomic Docker guided/data-capabilities [145124227776](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227776), [145124227959](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227959); Atomic Podman guided/data-capabilities [145124228086](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124228086), [145124227932](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145124227932). Required [145138640140](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145138640140) from App 15368 also passed. CLI-2 [145123126980](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123126980) passed `TestInstallationResetPreservesSharedForeignProvider` and `TestW287DestroyAfterFailedApplyReturnsZero`, the two assertions already documented in the published baseline-RED evidence. CLI-0 [145123127054](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123127054) passed `TestW287DestroyFailedApplyIdempotent` and `TestW287DestroyStoppedAppRetiresNotRecovery`; CLI-1 [145123127073](https://github.com/mcpdev80/baseharbor/actions/runs/47356690038/job/145123127073) passed `TestW128DestroyAfterInterruptedFirstApplyReconcilesRetainedOwners` and `TestW287DestroyPartiallyMaterializedAppRetiresNotRecovery`. The earlier review marker `82f4caca951ced089baeb68c7b624b85b113e9a4` is retained here only as historical evidence; the later exact #1927 candidate and merge are recorded above, and no active revision is implied.

The original baseline run [46687180470](https://github.com/mcpdev80/baseharbor/actions/runs/46687180470) was cancelled overall after its [CLI-2 job](https://github.com/mcpdev80/baseharbor/actions/runs/46687180470/job/142784493986) had completed with failure. Compared with baseline `64a16557d2a1493a15acbb8dffb464866c2471ee`, exact head `6893927fc4165f10ecc1914c274d91f705288f10` changes only the two regression-test files. The log shows `TestInstallationResetPreservesSharedForeignProvider` and `TestW287DestroyAfterFailedApplyReturnsZero` failing their assertions for the incomplete-inventory recovery route. This supplies the baseline RED for those cases. The later CLI failures and recovery-receipt regressions remain separate evidence below.

## Historical handoff

- Planned only. No implementation, PR, merge or acceptance claimed. Source: 2026-11-16 J-Commerce guided-init/apply/destroy/reset transcript supplied by Owner.

2026-12-01 Coordinator-PO-Entscheidung: Historische Zuordnung Lane nach Live-Prüfung entfernt; PR #1835 ist CLOSED und bleibt unangetastet. Neue Lane the lane arbeitet auf frischem Branch und erstellt einen neuen PR.

PO-Fortschreibung nach V2 2175/2179 und Owner-Regel 2188: PR #1927 bleibt OPEN auf exakt 70324d8ea3d151a08d9f69fd6c1d08fb600202e4; Run 46689498605 ist terminal SUCCESS einschließlich PR Selected Checks, Docker data-capabilities und Go shards. Lane ist idle; Worktree /workers/.w529-reset-instreset sauber, Branch lane-0428-287-reset-w529 stimmt mit Remote-Head überein. Daher Status review statt active und Sitzübergabe zulässig. Keine Acceptance: unabhängiger review worker-Review sowie rootless-Podman-Evidence aus dem bestehenden passenden Qualifikationsweg bleiben offen. Keine Merge-/CI-Aktion.

## Coordinator-Disposition — review worker-Review r1, 2026-12-01

Unabhängiger read-only review worker-Review auf exaktem Head `70324d8ea3d151a08d9f69fd6c1d08fb600202e4`: **BLOCK**. Report: [0428-287 review worker-Review](../evidence/2026-12-01/0428-287-codex-review.md). Run 46689498605 ist terminal SUCCESS inklusive `PR Selected Checks` und Docker `data-capabilities`; `Targeted HA · podman` sowie beide Consent-Candidate-Gates waren SKIPPED. Das behauptete Baseline-RED-Ergebnis ist nicht belegt: Run 46687180470 am test-only SHA `6893927fc4165f10ecc1914c274d91f705288f10` wurde CANCELLED.

0428-287 bleibt `review`; keine Acceptance/Merge. Die eigenständige read-only Diagnose 0428-386 prüft den abgebrochenen RED-Lauf, vorhandene Podman-Evidence und den minimalen compliant Weg weiter. Die Impact-basierte Auswahl darf den im Task-Vertrag ausdrücklich geforderten rootless-Podman-Gate nicht als „unbetroffen“ überspringen; nach 0428-386 ist bei Bedarf die präzise Auswahl des bestehenden Gates im selben PR zu korrigieren. Keine neue Gate-Definition. Bis zur Diagnose wird keine CI ausgelöst.

## Coordinator-Disposition — 0428-386 / #1927 evidence gap — 2026-12-01

0428-386 is accepted as a completed read-only diagnosis; its report is published at `../evidence/2026-12-01/0428-386-pr1927-evidence-gap-diagnosis.md`. It confirms run 46687180470 was cancelled and produced no usable RED, and exact-head run 46689498605 skipped the Podman path. Authorize a narrow same-PR correction on #1927: add the existing `source.gate.atomic.podman.data.capabilities` mapping for `source.cmd.baha.application_destroy_authorization_go` in `scripts/pr-gate-coverage.json`, so the trusted selector runs the existing Podman gate. No new gate, workflow, or unrelated mapping changes. This file is shared with the #1928 follow-up; Coordinator must verify live ownership/write-set and coordinate one common PR/catalog edit before dispatch. Until the exact candidate has selected and passed the required Podman evidence and independent review, #1927 remains in review and unaccepted.

0428-386 verified; Coordinator authorizes only additive row source.cmd.baha.application_destroy_authorization_go -> source.gate.atomic.podman.data.capabilities in scripts/pr-gate-coverage.json on #1927; coordinate shared catalog with #1928. No CI/workflow changes or acceptance until selected Podman gate passes and review completes.


## Earlier published integration — 2026-12-04

Core scheduler PR [#1952](https://github.com/mcpdev80/baseharbor/pull/1952) merged into develop as `9805f259044f00843f787fea3874c2a1f0009d25`. Exact run [47276996814](https://github.com/mcpdev80/baseharbor/actions/runs/47276996814) passed `PR Selected Checks` job `144865170962` and Docker qualification. This supplies the scheduler integration prerequisite; it does not qualify #1927.

Core #1927 is OPEN at exact head `05edbe74d6ab310818bc265600ab8e3c627d6c3b`, based on `9805f259044f00843f787fea3874c2a1f0009d25`. Its exact-head run [47281802589](https://github.com/mcpdev80/baseharbor/actions/runs/47281802589) is still in progress. The `PR · Validation · pr-planner-tests` job [144872478952](https://github.com/mcpdev80/baseharbor/actions/runs/47281802589/job/144872478952) failed on three fixture assertions: the fixtures expect no ownership route, while the trusted catalog contains the real Docker/Podman dual mapping. Docker data-capabilities job [144874455661](https://github.com/mcpdev80/baseharbor/actions/runs/47281802589/job/144874455661) completed successfully; Podman job [144874455570](https://github.com/mcpdev80/baseharbor/actions/runs/47281802589/job/144874455570) is still in progress. Shared fixture-only correction PR #1954 is OPEN at `fa0a281c433331f05b68f0534e65006c0616c584` and BEHIND base `5907f562962d59cdf82d5245a343f9629ab8e3a0`; exact run [47280214030](https://github.com/mcpdev80/baseharbor/actions/runs/47280214030) completed successfully, including Source format, planner tests, Docker data-capabilities and PR Selected Checks. It is not merged into #1927; exact #1927 qualification still requires incorporating the fixture correction and rerunning its required evidence. Keep #1927 Active and unaccepted until the fixture correction is incorporated/qualified, both exact-head engine results and independent review satisfy the existing contract. The accepted read-only diagnosis 0428-386 remains unchanged.

## Earlier exact qualification — 2026-12-04

Shared test-fixture fix [#1954](https://github.com/mcpdev80/baseharbor/pull/1954) passed [run 47291338555](https://github.com/mcpdev80/baseharbor/actions/runs/47291338555) and merged as `aba7d39c42822d1f66ab0711cbe6f446cbb742da`. The original [#1927](https://github.com/mcpdev80/baseharbor/pull/1927) branch contains that develop base at `7e4c624a709a2f53446bc584aac2277aa3de1fb2`, with three unchanged product/test paths and the single owned runtime-specific mapping. Its [run 47295330499](https://github.com/mcpdev80/baseharbor/actions/runs/47295330499) passed the planner fixture checks and the existing [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/47295330499/job/144914133089) and [rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/47295330499/job/144914132869) Data Capabilities gates.

The [required result](https://github.com/mcpdev80/baseharbor/actions/runs/47295330499/job/144925284685) failed on two CLI regressions. [CLI shard 1](https://github.com/mcpdev80/baseharbor/actions/runs/47295330499/job/144913495773) shows `TestW128DestroyAfterInterruptedFirstApplyReconcilesRetainedOwners` completing cleanup without writing the exact application-scoped retry receipt. [CLI shard 0](https://github.com/mcpdev80/baseharbor/actions/runs/47295330499/job/144913495661) shows `TestW287DestroyFailedApplyIdempotent` refusing the second invocation after the first full reset. The card remains active. A corrected candidate must preserve the integrated #1929 retry proof and show both CLI regressions and both existing runtime gates passing on its exact head.

Keep the canonical intent-only first apply on the existing #1929 retained-owner reconciliation path, including when a legacy field retains a superseded reference. For this card, the added `cmd/baha/app_lifecycle.go` scope covers only the existing cleanup receipt after application state removal. The unmaterialized failed-apply recovery may record that receipt only when the existing current-state check confirms absence of the exact application's deployment, state, registry owners and runtime resources. Keep the existing generic audit for unverified partial cleanup. The retry's independent checks, the earlier never-delivered proof branch and shared-provider retirement rules remain separately governed. Keep the existing catalog scope and run the applicable trusted checks selected by this lifecycle change.

Core [#1927](https://github.com/mcpdev80/baseharbor/pull/1927) first passed the [required check](https://github.com/mcpdev80/baseharbor/actions/runs/47304426108/job/144956310515) at `16f6a6e49ab7871c187a957c46d59ec196f26a7f`. [The W128 retained-owner regression](https://github.com/mcpdev80/baseharbor/actions/runs/47304426108/job/144943812093) and [the W287 failed-apply retry regression](https://github.com/mcpdev80/baseharbor/actions/runs/47304426108/job/144943812346) both executed successfully.

The earlier head `328b9c1034ae214efd1888656457df9a3a68a84a` passed [PR Selected Checks](https://github.com/mcpdev80/baseharbor/actions/runs/47311705155/job/144983540910), all CLI shards, and four Atomic plus four Native journeys for Docker and Podman. That run used Develop `0fc22adcc57444bee8c24cdf67cfcac5f0400ab2`. The current qualification is linked above.
