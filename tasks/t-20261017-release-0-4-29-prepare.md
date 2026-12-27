---
id: t-20261017-release-0-4-29-prepare
card_number: "0429-011"
card_short_title: "complete ecosystem readiness"
type: acceptance
areas: [release]
release: v0.4.29
version: v0.4.29
release_stage: prepare
parent: v0.4.29
owner: "mcpdev80"
kanban_lane: closed
kanban_summary: Finish every prerequisite for complete-ecosystem pre-release readiness.
kanban_status: closed
kanban_title: "0429-011 · complete ecosystem readiness"
priority: normal
depends_on: [t-20261017-release-0-4-29-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: []
sources: []
blocker: ""
resolution: "accepted"
evidence: ["https://github.com/mcpdev80/baseharbor/pull/2258", "https://github.com/mcpdev80/baseharbor/commit/ec60636cec88964146b148e870d4261e4565901c", "https://github.com/mcpdev80/baseharbor/actions/runs/51982491501/job/160721962468", "https://github.com/mcpdev80/baseharbor-demo/pull/222", "https://github.com/mcpdev80/baseharbor/commit/447112324800761889621928272524590e9aaac2", "https://github.com/mcpdev80/baseharbor/actions/runs/52018535197", "https://github.com/mcpdev80/baseharbor/pull/2263", "https://github.com/mcpdev80/baseharbor/pull/2265", "https://github.com/mcpdev80/baseharbor/pull/2266", "https://github.com/mcpdev80/baseharbor/actions/runs/52023963816/job/160863089476", "https://github.com/mcpdev80/baseharbor/commit/eccabeb86e139913654bce8fb62f1ac19f89d1c3", "https://github.com/mcpdev80/baseharbor/actions/runs/52026985430", "https://github.com/mcpdev80/baseharbor/pull/2267", "https://github.com/mcpdev80/baseharbor-demo/pull/223", "https://github.com/mcpdev80/baseharbor/actions/runs/52054652598/job/160962518876", "https://github.com/mcpdev80/baseharbor/commit/c0c2c2eb96c018d8443d4015d6f84da279b13339", "https://github.com/mcpdev80/baseharbor/actions/runs/52057958971/job/160968934805", "https://github.com/mcpdev80/baseharbor/pull/2272", "https://github.com/mcpdev80/baseharbor-demo/pull/224", "https://github.com/mcpdev80/baseharbor/commit/06903ecd36d387f235d900b77b842c5cc68edb3b", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/52070377860/job/161003599835", "https://github.com/mcpdev80/baseharbor/pull/2273", "https://github.com/mcpdev80/baseharbor/actions/runs/52071510102/job/161007423968"]
---

- [x] t-20261017-release-0-4-29-prepare · v0.4.29 · Pre-release: complete ecosystem readiness and candidate preparation #task #release/v0-4-29 #status/closed #view/closed #board/planned #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/pull/2258), [proof 2](https://github.com/mcpdev80/baseharbor/commit/ec60636cec88964146b148e870d4261e4565901c), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/51982491501/job/160721962468), [proof 4](https://github.com/mcpdev80/baseharbor-demo/pull/222), [proof 5](https://github.com/mcpdev80/baseharbor/commit/447112324800761889621928272524590e9aaac2), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/52018535197), [proof 7](https://github.com/mcpdev80/baseharbor/pull/2263), [proof 8](https://github.com/mcpdev80/baseharbor/pull/2265), [proof 9](https://github.com/mcpdev80/baseharbor/pull/2266), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/52023963816/job/160863089476), [proof 11](https://github.com/mcpdev80/baseharbor/commit/eccabeb86e139913654bce8fb62f1ac19f89d1c3), [proof 12](https://github.com/mcpdev80/baseharbor/actions/runs/52026985430), [proof 13](https://github.com/mcpdev80/baseharbor/pull/2267), [proof 14](https://github.com/mcpdev80/baseharbor-demo/pull/223), [proof 15](https://github.com/mcpdev80/baseharbor/actions/runs/52054652598/job/160962518876), [proof 16](https://github.com/mcpdev80/baseharbor/commit/c0c2c2eb96c018d8443d4015d6f84da279b13339), [proof 17](https://github.com/mcpdev80/baseharbor/actions/runs/52057958971/job/160968934805), [proof 18](https://github.com/mcpdev80/baseharbor/pull/2272), [proof 19](https://github.com/mcpdev80/baseharbor-demo/pull/224), [proof 20](https://github.com/mcpdev80/baseharbor/commit/06903ecd36d387f235d900b77b842c5cc68edb3b), [proof 21](https://github.com/mcpdev80/baseharbor-demo/actions/runs/52070377860/job/161003599835), [proof 22](https://github.com/mcpdev80/baseharbor/pull/2273), [proof 23](https://github.com/mcpdev80/baseharbor/actions/runs/52071510102/job/161007423968)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.29](../releases/v0.4.29.md) (v0.4.29)  
**Depends on:** [t-20261017-release-0-4-29-updates](t-20261017-release-0-4-29-updates.md)  
**Required by:** [t-20261017-release-0-4-29-qualify](t-20261017-release-0-4-29-qualify.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** none  
**Source:** 
<!-- /generated:links -->

## Goal

Finish every prerequisite for complete-ecosystem pre-release readiness.

## Scope and acceptance

- Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- Accept all assigned implementation/CI/docs/consumer tasks and verify release-note/epic criteria, even when no executable children have been cut. Accepted cards alone do not prove release readiness; inspect deferred or waived test debts explicitly.
- Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor and Demo compatibility; Console and Node Connector remain archived; real supported developer journeys, auth/mTLS and cleanup tests.
- Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- For v0.4.29 specifically, freeze the **final integrated** Core commit/tree, matching Demo commit and Core pin, exact toolchain/build/container/CLI identities, workflow blobs and test inventory only after all known findings are accepted, including 0429-045 and every required existing corrective card 0429-050 through 0429-070 (and only subsequently verified genuine release blockers under the frozen scope). Updates (0429-014) owns this prerequisite chain; inspect the canonical current release scope, not a hard-coded historic list as a substitute. Include the bounded final native developer-journey acceptance and the existing required per-engine/consumer qualification inventory in the dossier for 0429-013. Prior exploratory and partial reruns are useful diagnosis only, not final candidate evidence. Do not start another exploratory Bug Hunt or duplicate the hosted qualification.
- Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; do not weaken them manually.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Increment delivery

Use the published increment matrix, not a second feature board. Identify one immutable candidate and the still-required checks; do not turn evidence collection into another product PR. Follow the [v0.4.29 delivery rules](../releases/v0.4.29.md#delivery-rules).

## Handoff

The first candidate preparation was accepted in [promotion PR #2258](https://github.com/mcpdev80/baseharbor/pull/2258). Core source `ec60636cec88964146b148e870d4261e4565901c` has tree `9640f2aed358636625a9e525aa2dbf75cdeb0a9b` and integrates accepted Develop `c10187052dc88f6b3268ceba457980a353cbe758` and published Main `122186edd0d36ca7057b2e0aa729912ef5f0b9e6`. The current GitHub PR merge ref `a6f330ae6d1a7b3bc342da1689603b6bc111881b` has that same tree. The committed release pin is accepted Demo `c42f9f288a326e0f2813508b26dfccd556ba869d` (tree `521ddedea23a2536a5df2805b1722be816a896b6`), whose default source mode uses the accepted Develop Core pin and whose release mode uses the qualified release.

On that exact source, Go 1.27.5 build and vet, the development gateway URL regression, source readability, workflow policy/catalog and Actionlint, the documentation audit, and strict English and German builds passed. The [normal Draft source/routing check](https://github.com/mcpdev80/baseharbor/actions/runs/51982491501/job/160721962468) passed. Local CLI precheck SHA-256 `6c757a20c39d966df9a5737fe11bc22f9d9654aad6189987402c95eea058487d` identifies that precheck only. Normal qualification establishes the distributable archive, CLI and OCI identities. The frozen selection is 45 catalog gates, 14 native checks and eight platform checks. Review and execution remain gated by 0429-013.

### Maintainer decision on Mac Dev Local

The earlier accepted dependency intake and candidate preparation remain historical evidence. The 2026-12-26 Maintainer decision reopens readiness for [0429-009](core-884-tests-macos-runtime-real-mac.md). Accept the Mac correction and its integrated native diagnostics before freezing the replacement candidate.

### Replacement candidate frozen

Core `447112324800761889621928272524590e9aaac2` (tree `5187fdfc9b1b0cecc27d681a47c0ee234956756e`) is the exact release-branch candidate after the WSL2 and macOS corrections. The GitHub merge ref for [promotion PR #2258](https://github.com/mcpdev80/baseharbor/pull/2258) is `7535718dfb24c2ef174b03048aa64a73e56c6ddb` with the same tree. Its parents are the previously published Main and the frozen release branch. The paired Demo is `c42f9f288a326e0f2813508b26dfccd556ba869d` (tree `521ddedea23a2536a5df2805b1722be816a896b6`). The Demo default source pin remains `c10187052dc88f6b3268ceba457980a353cbe758`.

The exact source-derived selector resolves 47 release gates, 14 native checks and eight platform checks. The already accepted developer diagnostics establish readiness to start qualification using this replacement source. The protection, artifact verification and all final developer journeys remain under 0429-013.

### Replacement freeze pending

The [qualification of Core `44711232`](https://github.com/mcpdev80/baseharbor/actions/runs/52018535197) exposed required test, bootstrap and runtime failures. The protected workflow-test correction [#2263](https://github.com/mcpdev80/baseharbor/pull/2263) and engine assignment [#2265](https://github.com/mcpdev80/baseharbor/pull/2265) have merged. The remaining [product and test corrections](https://github.com/mcpdev80/baseharbor/pull/2266) are under normal protected review. Freeze the resulting release branch and verify the actual Main integration tree and exact paired Demo after that merge.

### Corrected candidate frozen

[Correction #2266](https://github.com/mcpdev80/baseharbor/pull/2266) passed its [protected checks](https://github.com/mcpdev80/baseharbor/actions/runs/52023963816/job/160863089476) at `d5abce77f067aa3e193577f9bea50a7237944646`. The frozen Core is `eccabeb86e139913654bce8fb62f1ac19f89d1c3` with tree `379d51f1b687cbdc3512792e82b92433e4ebbd2e`. The GitHub integration ref for [promotion PR #2258](https://github.com/mcpdev80/baseharbor/pull/2258) is `9b9354992d400fa4a7253ff2b50e2f3dd508edb9`, with published Main `122186edd0d36ca7057b2e0aa729912ef5f0b9e6` as its first parent and the frozen release branch as its second. Both trees match. Demo `c42f9f288a326e0f2813508b26dfccd556ba869d` has tree `521ddedea23a2536a5df2805b1722be816a896b6` and default source pin `c10187052dc88f6b3268ceba457980a353cbe758`.

The accepted source-derived selection contains 50 release gates, 14 native checks and eight platform checks. The matching artifacts and all final developer acceptance remain required in 0429-013.

### Qualification rejected on `eccabeb8`

The qualification of `eccabeb8` failed required bootstrap, Keycloak HA, Linux arm64 and Podman lifecycle and reference checks. The protected correction is in review. Freeze a replacement after the required failures are resolved and the Core integration tree and exact paired Demo are verified again. [Rejected qualification](https://github.com/mcpdev80/baseharbor/actions/runs/52026985430) · [Correction #2267](https://github.com/mcpdev80/baseharbor/pull/2267)

### Final replacement inputs frozen

The scoped correction has passed its protected checks. Native Podman source diagnostics passed Guided readiness, the managed New/Edit checks, and full scoped cleanup. The frozen Core is `c0c2c2eb96c018d8443d4015d6f84da279b13339` with tree `d034f40c04a3d64b67173725531457bcaaf480e5`. The [Main promotion PR](https://github.com/mcpdev80/baseharbor/pull/2258) integrates it as `3cf5e93814eed1c397473f5b5f994e973bd97cd9` with the same tree. Its parents are the previously published Main `122186edd0d36ca7057b2e0aa729912ef5f0b9e6` and the frozen release branch, in that order. The paired Demo is `5a91f290a3050f788983b14445262afef0fa9796` with tree `00b9e7d9de9cf80d19da76959bf7866384b44e93` and default source pin `c10187052dc88f6b3268ceba457980a353cbe758`. The source-derived selection contains 50 release gates, 14 native checks, and eight platform checks.

Qualification still requires the complete protected workflow and all five bounded developer journeys on its original verified artifacts. [Protected correction](https://github.com/mcpdev80/baseharbor/actions/runs/52054652598/job/160962518876) · [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/223)

### ARM64 qualification stopped on `c0c2c2eb`

The protected qualification of `c0c2c2eb96c018d8443d4015d6f84da279b13339` failed the required native Linux ARM64 job. Keep release promotion blocked while the scoped test deadline correction and remaining qualification results are reviewed. Verify the replacement Core tree, integration ref and paired Demo before a fresh qualification. [Required ARM64 job](https://github.com/mcpdev80/baseharbor/actions/runs/52057958971/job/160968934805) · [Protected correction](https://github.com/mcpdev80/baseharbor/pull/2272)

### Managed reference results and Core correction

The protected ARM64 deadline and Alloy TCP corrections merged to Core release as `5cbc232cec9b95c5a473012af71e723596c70a43`. The Main PR is draft while the paired Demo corrects two managed operator verification points. Bind the new Demo merge commit through the required pin-only change before updating the freeze. [Core correction](https://github.com/mcpdev80/baseharbor/pull/2272) · [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/224)

### Frozen Core and Demo after managed reference corrections

The frozen Core is `06903ecd36d387f235d900b77b842c5cc68edb3b` with tree `90bc66f332c30b7190e019bd54c32e351fad1e26`. Main promotion PR #2258 has integration ref `71d588ddbe1dfae623175f22d1faccebe6d0cab3` with the same tree and ordered parents prior Main `122186edd0d36ca7057b2e0aa729912ef5f0b9e6` and the frozen release branch. The paired Demo is `ba413661be50d76cc1a572defeffe84e8f1df16d` with tree `be6c296c31d70021ef913bee226b2ddaa1ef3676` and default Core source pin `c10187052dc88f6b3268ceba457980a353cbe758`. The source-derived selection contains the same 50 release gates, 14 native checks and eight platform checks. The standalone pin and its required source validation passed before the replacement freeze. [Frozen Core](https://github.com/mcpdev80/baseharbor/commit/06903ecd36d387f235d900b77b842c5cc68edb3b) · [Protected pin](https://github.com/mcpdev80/baseharbor/pull/2273) · [Pin checks](https://github.com/mcpdev80/baseharbor/actions/runs/52071510102/job/161007423968)
