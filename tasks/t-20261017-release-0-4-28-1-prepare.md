---
id: t-20261017-release-0-4-28-1-prepare
type: acceptance
areas: [release]
release: v0.4.28.1
version: v0.4.28.1
release_stage: prepare
parent: v0.4.28.1
owner: mcpdev80
kanban_status: active
priority: normal
depends_on: [t-20261017-release-0-4-28-1-updates]
repos: [mcpdev80/baseharbor, mcpdev80/baseharbor-demo]
prs: ["mcpdev80/baseharbor#2113", "mcpdev80/baseharbor#2120", "mcpdev80/baseharbor#2123", "mcpdev80/baseharbor#2130"]
sources: []
blocker: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/commit/7632e1e8e3e8e8fb1f26c8effa36502d3757ff80", "https://github.com/mcpdev80/baseharbor/actions/runs/49760180610", "https://github.com/mcpdev80/baseharbor/actions/runs/49760257618", "https://github.com/mcpdev80/baseharbor/actions/runs/49750275888", "https://github.com/mcpdev80/baseharbor/actions/runs/49756784955", "https://github.com/mcpdev80/baseharbor/actions/runs/49756788163", "https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274", "https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/49780077931/job/153360741313"]
---

- [ ] t-20261017-release-0-4-28-1-prepare · v0.4.28.1 · Pre-release: complete ecosystem readiness and candidate preparation #task #release/v0-4-28-1 #status/active #view/active #area/release #kind/acceptance
    <!-- generated:card -->
    **Owner:** mcpdev80 · **Priority:** normal  
    **PR:** [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113), [baseharbor#2120](https://github.com/mcpdev80/baseharbor/pull/2120), [baseharbor#2123](https://github.com/mcpdev80/baseharbor/pull/2123), [baseharbor#2130](https://github.com/mcpdev80/baseharbor/pull/2130)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/7632e1e8e3e8e8fb1f26c8effa36502d3757ff80), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/49760180610), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/49760257618), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/49750275888), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/49756784955), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/49756788163), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479), [proof 9](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49780077931/job/153360741313)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28.1](../releases/v0.4.28.1.md) (v0.4.28.1)  
**Depends on:** [t-20261017-release-0-4-28-1-updates](t-20261017-release-0-4-28-1-updates.md)  
**Required by:** [t-20261017-release-0-4-28-1-qualify](t-20261017-release-0-4-28-1-qualify.md)  
**Owner:** mcpdev80  
**Priority:** normal  
**PRs:** [baseharbor#2113](https://github.com/mcpdev80/baseharbor/pull/2113), [baseharbor#2120](https://github.com/mcpdev80/baseharbor/pull/2120), [baseharbor#2123](https://github.com/mcpdev80/baseharbor/pull/2123), [baseharbor#2130](https://github.com/mcpdev80/baseharbor/pull/2130)  
**Source:** 
<!-- /generated:links -->

## Goal

Prepare the ecosystem release-readiness dossier while feature work is tracked on CardBoard.

## Scope and acceptance

- At the release-window begin marker, verify the candidate Core's `scripts/pr-gate-map-v1.json` `release` label equals `v0.4.28.1`. A mismatch is a red flag that blocks Prepare; update the map label and catalog regression in the same reviewed candidate before proceeding. Record the exact Core SHA and observed label.
- Apply canonical audit sections 1–8 and section 9 atomic-first prerequisites, plus RELEASE_WORKFLOW.md#prepare. Re-read current sources and workflows instead of copying obsolete v0.4.25 exceptions.
- Track outstanding implementation/CI/docs/consumer scope in the existing feature cards, epics and release view, without copying all task dependencies into this preparation card. Inventory release-note/epic criteria and deferred or waived test debts; qualification remains blocked until all required scope is accepted.
- Complete implementation/security/ownership/standards and CLI/JSON/MCP parity; current Core/BaseHarbor and Demo compatibility; archived Console and Node Connector are excluded; real supported developer journeys, auth/mTLS and cleanup tests.
- Complete concise EN/DE docs/reference/specs, navigation/links, changelog and actual human release message, compatibility/security/upgrade/deferred notes, strict Pages candidate builds/workflow without deployment. Keep process rules out of the product README.
- Freeze actual immutable ecosystem SHAs, candidate tree, gate requirements and required test inputs. Verify all required targeted checks, runtime/platform gates and consumer test execution; missing/failed/skipped/unverified requirements block readiness.
- Deliver a reviewable readiness dossier and exact authorized-run plan. Preparation does not authorize full pre-release, promotion, tag, publication or public Pages deployment.

## Required checks

Existing canonical documentation audit, strict EN/DE MkDocs, source/contracts/build/security and affected native/consumer gates. Run the actual affected checks directly; no CI evidence verifier or manifest reuse.

## Dependencies and file ownership

- Procedure and sources: [release workflow](https://github.com/mcpdev80/baseharbor-plan/blob/main/RELEASE_WORKFLOW.md#prepare). Stage dependencies are synchronized by `scripts/release_cycles.py sync`; all release scope is verified at qualification, not duplicated here.
- Owner updates this task, its release-specific audit/evidence and existing authorized PRs; coordinate product files through their normal owners. Planning goes directly to main.

## Handoff

Team Authority passed on both native engines. Both stock journeys passed the Config Matrix and hit distinct Guided-stage blockers tracked by HF-20 and HF-21. HF-22 tracks the independently reproduced noninteractive destroy timeout on the Docker failure path. The formal qualification workflow is a separate maintainer decision.

## Hotfix-specific boundary

- Start from immutable v0.4.28; no develop feature intake. Apply the canonical lifecycle to v0.4.28.1, preserving existing release and security rules.

- 2026-12-16: Drafted the EN/DE release notes, changelog, inherited gate catalog and an exact Demo pin. The [release metadata routing defect](t-20261216-hotfix-release-metadata-ci-routing.md) blocks the protected preparation candidate. Formal qualification is pending authorization after readiness.

- 2026-12-16: The protected Main tip `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` adds only [publication recovery for v0.4.28](https://github.com/mcpdev80/baseharbor/pull/2074). Creating the absent maintenance branch from the immutable tag was denied by the [existing linear-history rule](https://github.com/mcpdev80/baseharbor/rules/28350696). Reconcile the exact Main ancestor into the tested hotfix branch. Future qualification can then target Main with the intended unchanged candidate tree. The [release impact routing correction](t-20261216-hotfix-release-impact-routing.md) is in progress. No promotion PR was opened.

## First pinned pair and diagnostics

- The protected hotfix [Core commit](https://github.com/mcpdev80/baseharbor/commit/523730ac47a25d0392366e4bdc418178a5a2de4c) is `523730ac47a25d0392366e4bdc418178a5a2de4c` with tree `92003c2c344f7b2cdf1dc7f274d52415f12922de`. The [exact Demo commit](https://github.com/mcpdev80/baseharbor-demo/tree/7322fa6ee21f4c74f549c4243581bd5b5a28a750) is `7322fa6ee21f4c74f549c4243581bd5b5a28a750`. The protected metadata PR verified that pin, the active v0.4.28.1 gate catalog, both strict information sites and the candidate Pages build. [Selected checks](https://github.com/mcpdev80/baseharbor/actions/runs/49721012232)
- Main `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` is an ancestor of Core and the dry merge tree equals the frozen tree. The published v0.4.28 tag remains the baseline. The v0.4.28.1 tag has no ref.
- The first targeted reference journeys reached Core readiness and failed during fresh managed enrollment on both engines. The remaining stock groups were blocked. HF-17 and HF-18 track the two verified causes. The separate Team Authority run passed on both engines for the first pair. Readiness requires the corrected exact pin and a new pair of clean journeys. [Rootless Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49721450790) · [Rootless Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49721489376) · [Team Authority](https://github.com/mcpdev80/baseharbor/actions/runs/49721509507)
- The main develop product forward-port, incremental CI policy and final managed CA forward-port all passed protected CI and merged. The last verified develop tree is `208bf197b497a587d2edba09a1bac03d01b52aae`. The catalog maps the authenticator to both existing native onboarding and lifecycle routes. [Main product checks](https://github.com/mcpdev80/baseharbor/actions/runs/49719097989) · [Develop CI policy](https://github.com/mcpdev80/baseharbor/pull/2117) · [Final product checks](https://github.com/mcpdev80/baseharbor/actions/runs/49725308196)
- Local reproduction also exposed wrong issuer selection in four later stock groups and missing re-enrollment after the owned backup/restore reset. HF-19 retains independent atomic X.509 and editor coverage. A check-only dry plan using the revised Demo diff selects 31 existing affected gates, including the recovery, destroy and reconciliation groups on both engines. [Demo continuity correction](https://github.com/mcpdev80/baseharbor-demo/pull/204)

## Preparation review

- **Scope and compatibility.** The release note lists each HF card and the bounded CI and Demo follow-ups. The public v0.4.28 release is the maintenance baseline. Core and Demo are the active pair. Console and Node Connector are archived, and the broad Renovate intake and larger CI redesign stay with later development. [Release scope](../releases/v0.4.28.1.md) · [CI changes and measured jobs](t-20261216-hotfix-ci-integration-efficiency.md)
- **Implementation and contracts.** Technical self-review covered the existing typed CLI and machine errors, exact deployment and repository isolation, the selected Target’s CA handling and explicit trust inputs, and scope-bound runtime ownership. Package and hosted checks cover Go and Guided regressions, JSON diagnostics, the native identity boundary and affected consumer contracts. The patch changes no portable schema or dependency pin. [Shared regression checks](https://github.com/mcpdev80/baseharbor/actions/runs/49714221457) · [Managed CA and bilingual documentation checks](https://github.com/mcpdev80/baseharbor/actions/runs/49724069311)
- **Documentation and Pages.** The patch includes the changelog, EN/DE release notes and index links, corrected Core and application CLI examples, and stock Demo clean-start instructions. Both strict sites and the candidate Pages build passed on the Core product candidate. [Core documentation checks](https://github.com/mcpdev80/baseharbor/actions/runs/49724069311) · [Demo instructions](https://github.com/mcpdev80/baseharbor-demo/tree/9e2744c9e18e4e5515814b0711a8625e4c553be2)
- **Separate Docker fixture.** On the authorized Docker VM, the exact Core and Demo PR source trees `8e9b7f214be56ad796a3da316e996ee9833f65a8` and `eab14177dd15091d7bb282e808216b212980edd0` completed fresh managed Keycloak self-registration and PKCE. The protected CA existed only under the selected XDG Target. The CLI verified the resulting operator, Core Doctor reported ready and app listing succeeded. The stock driver reauthenticated the same subject after logout. The test target was destroyed through its owned fixture and its dedicated daemon stopped. The hosted full reference journeys remain the exact-pair release evidence.

## Corrected frozen pair

- Protected Core `dea94b67b845deaa5290ab5360c2c2f613d552d5` has tree `fd57fb68d5fe257418b46aea3be1cbd0c829e9a5` and catalog release `v0.4.28.1`. Its single-file metadata PR validated Demo `dd50da1052f9c2f40d79bd00644791c725a2e3a9`, tree `58bbf5383930f015f723ab41c004f4f5d12dcab4`. Both protected merge trees equal the corresponding tested candidate trees. [Core pin validation](https://github.com/mcpdev80/baseharbor/actions/runs/49728171780/job/153187727829) · [Demo required checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49724437428)
- Main `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` is an ancestor and a dry merge with the protected candidate resolves to its exact tree. The check-only selector resolves 31 affected gates from v0.4.28. The intended qualification binds `.github/workflows/pre-release.yml` blob `bacd59221d00a6d4ec4244554b0412cfc3b7c5cb` and `.github/workflows/pre-release-runtime-suite.yml` blob `97d62b05efc3c34f0ef6c7ad2c32e3ca39914f70` to this pair. Qualification, promotion, tagging and publication have not started.
- Targeted runs use the protected release branch and explicit Core and Demo SHAs. The separate Team Authority check passed on both engines. Both reference runs passed fresh managed enrollment and the Config Matrix. Podman reached Guided init and timed out at the queue prompt. Docker reached Guided cleanup and failed while renewing the managed browser login. The remaining stock gates lack passing evidence for the frozen pair. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49728432516) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49728478006) · [Team Authority](https://github.com/mcpdev80/baseharbor/actions/runs/49728490053)

## Exact verification pair after the Guided and session fixes

- Core is `d47359370cb1a057c0bfa6f154c07b0a250388f1` with tree `1e3fca913fba4a5edfcf19227d69a78f0b9c5348`, gate catalog release `v0.4.28.1` and exact Demo pin `aabee6f6da96bf5024a2eb2746587f32f6aacbfb`. The Demo tree is `ee8eb9cd4d5cc82edfcf84fe3fd710dce471196c`. Both protected merge trees equal the tested candidates. The Main ancestor and dry merge tree still match. No hotfix tag exists. [Core pin](https://github.com/mcpdev80/baseharbor/actions/runs/49736404527) · [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49735099837)
- The prior workflow bindings remain unchanged. The targeted workflow blob is `f6f47cf4364325809d4314396abeb8ae40c588b8`. The check-only selector still resolves 31 existing affected gates. The latest Core product forward-port is `7dcaff51530745e969461976be575cfe0858ba60`. [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49732935633)
- Team Authority passed the separate Docker and Podman jobs and their required aggregate. The exact Podman stock run passed the Config Matrix, then received HTTP 400 during managed login before Guided cleanup. HF-21 tracks recovery. The Docker stock run ended with a 900-second timeout in Config Matrix JSON application destroy. HF-24 tracks the Core and Demo corrections. Acceptance requires all 17 stock groups on each engine. [Docker reference](https://github.com/mcpdev80/baseharbor/actions/runs/49736856907) · [Podman reference](https://github.com/mcpdev80/baseharbor/actions/runs/49736906326) · [Team Authority](https://github.com/mcpdev80/baseharbor/actions/runs/49736936754)

## Source-only reporting correction

Core advanced to `8eadbaf0231d83ba12721f5bc46724537965f84f`, tree `f0d729bebcd3f866a624af6dea315df3af7b7a15`, to correct the failure-summary artifact claim in HF-23. The Demo pin is unchanged. The change touches only the diagnostic summary producer and its regression. The protected source CI passed on release and develop. [HF-23 evidence](t-20261216-hotfix-diagnostics-artifact-report.md)

## Pending shared integration after the native findings

The two product corrections share protected [Core #2127](https://github.com/mcpdev80/baseharbor/pull/2127) and [develop #2126](https://github.com/mcpdev80/baseharbor/pull/2126). The combined hotfix head is `9a7285bdcc8bf55d1beee408564e2e9ba953a0f8`; the develop head is `87929474171a955e384d4ed77f3be22ea9514b73`. Both retain the original unattended-cleanup commit and the exact durable observability policy as ancestors. The focused union adds two observability jobs to the distinct existing data and Guided routes on the two runtimes. [Hotfix CI](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [Develop CI](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226)

The latest protected Demo commit is `be4fa19be39e1051d66d6c554efddcc006c96010`, tree `a86b5d6cba136f5a368483354c84339368df0556`. One final pin is pending the required Core checks. The check-only selector on the prospective exact sources keeps all prior 31 gates and adds the atomic and HA observability gates on Docker and Podman. Formal qualification remains pending maintainer authorization.

## Qualification handoff

The maintainer can test the two exact candidates linked above. Any subsequent qualification requires explicit authorization and a fresh check of the protected branch tips and dry merge tree. Use the existing protected promotion PR route against Main from the exact release head. Its source CI passes `qualify: true` to the formal validation workflow. The workflow verifies the promotion head, merge parents and identical tree, then selects the required scopes against the last published release on that line, `v0.4.28`.

Use the committed Demo pin for all consumer checks. Leave Console and Connector unset. Keep the existing source and runtime requirements and inspect the qualifying results on the exact merge tree before advancing the release. The targeted checks recorded here serve the preparation stage. [Protected qualification entry point](https://github.com/mcpdev80/baseharbor/blob/d47359370cb1a057c0bfa6f154c07b0a250388f1/.github/workflows/ci.yml#L648-L675) · [Qualification card](t-20261017-release-0-4-28-1-qualify.md)

The formal qualification, promotion, tagging and publication steps remain pending maintainer authorization.

## Frozen exact stock verification pair

- Protected Core is `8567af3de7c81da97d14918520c0150876ae14b1` with tree `cf05b2d6da33828df02660b9c856de40e5193172`. Protected Demo develop is `be4fa19be39e1051d66d6c554efddcc006c96010` with tree `a86b5d6cba136f5a368483354c84339368df0556`. The two trees equal their protected, tested candidates. The one-file pin validated the exact source SHA. [Core pin](https://github.com/mcpdev80/baseharbor/actions/runs/49749834963) · [Demo tests](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49742876715)
- The protected shared Core product merge is `d0bde7f3f94472fec3921f27bd3acb52f94259b8`. Both release and develop shared runs passed CLI and metrics packages, native Guided and data, and selected atomic Guided, data and observability on Docker and Podman. Release CI also passed strict bilingual documentation. The verified develop forward-port is `8c4720e39f919a7d74459f22b8ec2285fc0ad893`. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49744932198) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49744933226)
- Main `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` remains an ancestor. The dry merge against Main resolves to the exact candidate tree. Core catalog label is `v0.4.28.1`, the dry selector resolves the 35 existing affected scopes, and the qualification and targeted workflow blobs match the previously reviewed values. No hotfix tag exists.
- The targeted resolver confirmed both exact SHAs on each of the separate workflows. Stock acceptance requires 17 passing groups per engine with owned cleanup. Team Authority requires its separate both-engine aggregate. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49750243172) · [Team Authority](https://github.com/mcpdev80/baseharbor/actions/runs/49750275888)
- The separate Team Authority check passed on both engines, including the required aggregate. Docker stock passed Config Matrix and all 25 isolated Guided regressions, then blocked at the recurring issuer response tracked in HF-21. The same Docker job was retried once on the same pair. Podman stock remained in progress at this checkpoint. [Authority aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/49750275888/job/153265457946) · [Docker first attempt](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153259619694) · [Docker retry](https://github.com/mcpdev80/baseharbor/actions/runs/49750218714/job/153264320102)
- Podman stock passed the prior managed renewal and reached metrics ingestion, where the Keycloak provider never reported a successful scrape. HF-27 tracks this independent defect. The release pointer now includes the verified managed browser recovery from Demo #209, with Demo `e3acce6cf7dc57a9f90a965d0730d965f4d83313` and Core `55af8f25dd020ac481922310e72cca7d1eaca7f4`. Prepare remains open while the new scrape fix is qualified. [Podman result](https://github.com/mcpdev80/baseharbor/actions/runs/49750243172/job/153259713295) · [Pin validation](https://github.com/mcpdev80/baseharbor/actions/runs/49752790854/job/153268169446)

## Protected candidate with the Keycloak metrics correction

- The updated pair is Core `7632e1e8e3e8e8fb1f26c8effa36502d3757ff80` with tree `9d4bba7135e17d942965cfdf2bc47d0c5c6182c1` and Demo `e3acce6cf7dc57a9f90a965d0730d965f4d83313` with tree `f4ee227428415ad356f64a9d490b272e7c64180d`. The hotfix merge tree equals the tested product candidate, and a dry merge with current Main gives the same tree. Develop contains the verified forward-port at `24e7d1a8274b1b2764f1474224a1ba1ac2ab7b93`. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49756784955) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49756788163)
- The two complete stock journeys were dispatched once, and both resolvers confirmed the full revisions and the intended engine. The journeys must verify all 17 registered groups and owned cleanup. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49760180610) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49760257618)
- Retain the successful both-engine Team Authority evidence. The targeted workflow and Team scripts, gate registry, Core bootstrap and workstation authority inputs are unchanged. The new browser fixture and Keycloak metrics route are outside the workload-only Team scenario. Its existing required aggregate passed with the previous exact pair. [Team Authority](https://github.com/mcpdev80/baseharbor/actions/runs/49750275888/job/153265457946)
- A check-only dry selection retains all previous 35 release gates and adds Podman atomic Identity and the two HA Identity gates for the changed Keycloak network. The formal workflow still requires separate authorization.

## Native follow-up after the metrics correction

- Docker reached successful metrics ingestion, then the Keycloak admin request exhausted the development-route sweep and blocked Guided. Podman admitted the managed owner, then the session expired at the Config Matrix provider-plan confirmation. The regressions and fixes are tracked under HF-28 and HF-21. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49760180610/job/153293007566) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49760257618/job/153293290240)
- The protected Demo merge `c841c385b50d5af4e8a7a07cd6c7cc94baa84a17`, tree `1d3a25f54fc7ba8fea66ecb632946af7878b9d10`, verifies the same managed principal before the confirmed operation. The one-file pin passed the exact source validation and merged to Core `071401f36fa7342fb521fb54c49ca9c4a04eb5aa`. [Demo checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49762614372) · [Pin validation](https://github.com/mcpdev80/baseharbor/actions/runs/49765268426/job/153310134620)
- The gateway fix passed the affected Go package, both native atomic Identity jobs, and the required selected-check result on the hotfix and develop PRs. Both protected merges have their exact tested trees and identical gateway implementation and regression files. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49765595229) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49765221836)

## Exact stock pair after the consent and gateway corrections

- Core `336dc6499b0fd438fc4079d29ebaa92fbcae84b3`, tree `8de5080de67777e3362fa0b73788895e537bc021`, pins Demo `c841c385b50d5af4e8a7a07cd6c7cc94baa84a17`, tree `1d3a25f54fc7ba8fea66ecb632946af7878b9d10`. The Core forward-port is live on develop at `cf2d2ed8e310513da76dbd9191a949e1a06abc59`. Main remains `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` and a dry merge resolves to the exact Core tree. The catalog label is `v0.4.28.1` and local check selection retains all previous 38 scopes. [Core](https://github.com/mcpdev80/baseharbor/commit/336dc6499b0fd438fc4079d29ebaa92fbcae84b3) · [Demo](https://github.com/mcpdev80/baseharbor-demo/tree/c841c385b50d5af4e8a7a07cd6c7cc94baa84a17) · [Develop](https://github.com/mcpdev80/baseharbor/commit/cf2d2ed8e310513da76dbd9191a949e1a06abc59)
- Both targeted resolvers validated the full Core and Demo revisions before the native stock jobs. Each journey needs all 17 required groups and owned cleanup. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034)
- The unchanged Team Authority scope retains its successful native evidence. It uses two workstation enrollments and an unexposed workload with no development gateway routes. The new bounded gateway probe and stock managed-browser confirmation are outside that scenario. [Required aggregate](https://github.com/mcpdev80/baseharbor/actions/runs/49750275888/job/153265457946)
- Both exact stock runs passed Config Matrix and all 25 isolated Guided cases. Both stopped at the same managed owner login form response immediately before the pristine Guided cleanup. The focused gateway checks remain green. The complete stock gate and owned cleanup on both engines remain pending the HF-21 follow-up. [Docker result](https://github.com/mcpdev80/baseharbor/actions/runs/49767616017/job/153318026050) · [Podman result](https://github.com/mcpdev80/baseharbor/actions/runs/49767683034/job/153318269719) · [HF-21](t-20261216-bughunt-04281-demo-managed-owner-renewal.md)

## Exact stock pair with fresh managed CLI renewal

- Protected Core `a9f9fd28def9dba11ec4a9bb10af3b89e68d57d9`, tree `7ea71fd80f6f83b4ad57073595b8482c4ba57fb4`, changes only the Demo source pin. The protected Demo merge `51ba51c0154bfb72f43a8569c764723d20342251`, tree `0d425f2d67013c1fed7000b87ddae9d7be119496`, verifies the same managed issuer and subject after one fresh CLI PKCE attempt when the issuer rejects the expected login form. Both merge trees equal the tested candidates, and the Core dry merge tree against Main is still identical. [Demo required checks](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49769610401) · [Exact pin check](https://github.com/mcpdev80/baseharbor/actions/runs/49769967756/job/153326196764)
- The targeted rootless stock runs exercise the exact pinned pair once per engine. Required results remain 17 passing groups per engine and owned cleanup. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49770355351) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49770402761)

## Maintainer release authorization

On 2026-12-16 the maintainer expanded the assignment to the complete v0.4.28.1 release, including qualification, promotion, tagging, publication and verification once the technical requirements pass. HF-30 and HF-31 are in scope. Additional new cards require a test blocker that prevents completing the native lifecycle. Formal qualification awaits the exact candidate and passing full native stock evidence.

The HF-31 smoke passed fresh explicit tenant configuration, wrong-state denial, the real verified Keycloak PKCE exchange through the delayed private file, and authenticated Doctor and application listing on both native VMs. The temporary fixtures completed owned runtime cleanup. The protected product and complete native stock gate results remain outstanding. [HF-31 evidence](t-20261216-bughunt-04281-managed-keycloak-headless-bootstrap.md) · [Shared hotfix candidate](https://github.com/mcpdev80/baseharbor/pull/2147)


## Final targeted validation and Demo Main promotion

- The shared candidate is Core `1e31ecd46f0bd7ed21ff1db295b673280f3294e5`, tree `de48f9c727a94081d94347604396f30e3fe719bd`. The catalog label is `v0.4.28.1` and the check-only selector retains all 38 affected scopes. Main `0217c1b5c8eb5b138715b0a952cda8358fca2ccb` is an ancestor and dry-merges to the same tree. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830)
- The exact Demo input is `5c752d0ec743b5fb99d22c092c54401744aba707`, tree `bb6455101344e12ac0ec646e8f4a8ae54a0b2ce2`. Demo Main promotion candidate `71f3d899c3bd6a35be05c0e74d30a0995b257dbc` has the same tree and retains both branch histories. The Main Guided consent workflow is unchanged. The two complete native journeys check the existing immutable pin. [Demo Main promotion](https://github.com/mcpdev80/baseharbor-demo/pull/213) · [Docker full journey](https://github.com/mcpdev80/baseharbor/actions/runs/49778391943) · [Podman full journey](https://github.com/mcpdev80/baseharbor/actions/runs/49778428218)
- Workflow blobs are `4ae4ee40b4de854db376b1612e41fdfea92138b7` for Source & Quality, `bacd59221d00a6d4ec4244554b0412cfc3b7c5cb` for pre-release, `97d62b05efc3c34f0ef6c7ad2c32e3ca39914f70` for the runtime suite, `c44a3bf0ef30b9cc949522394d6e6cfa163bf17a` for publication, and `7a3ade13971f7869cda5ee401b78c8ae1e677a2f` for Pages.
- Historical BF-01 through BF-05 were verified against the actual candidate, which inherits the v0.4.28 squash integration. Nine focused Go regressions passed for isolated Target selection, create-only guidance, private config migration, localized consent labels, and missing or corrupt base configuration. Both application guides retain the explicit init and apply steps. The historical runner and branch investigations remain in the queue, along with the recorded Owner deferral for the old provenance proposal. [v0.4.28 squash](https://github.com/mcpdev80/baseharbor/pull/2044) · [Historical triage](../TRIAGE-QUEUE.md)

Both exact stock runs passed the Config Matrix, the real managed PKCE negative and positive checks, and metrics ingestion. Guided then hit the same HTTPS timeout at `metrics.baha.localhost` on both engines. All remaining stock groups were blocked. Preparation stays open with the existing HF-28 investigation. The exact Demo Main candidate passed its production-path Guided consent regression. Its merge awaits passing complete stock evidence. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49778391943/job/153354997274) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49778428218/job/153355115479) · [Demo Main check](https://github.com/mcpdev80/baseharbor-demo/actions/runs/49780077931/job/153360741313)

The develop candidate's Docker connectivity fixture passed adoption, cross-app connectivity and isolation before its eight-minute step timeout. The Docker core-capability shard separately encountered an unavailable or ambiguous Keycloak account-console client during development route reconciliation. Exact-head scoped retry and diagnosis are pending. [Connectivity job](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153358530445) · [Core-capability job](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153357514551)

The selected Hotfix CI passed and the protected merge `e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e` has the exact tested tree and original product commits as ancestors. Develop passed after retrying only failed jobs, including Docker connectivity and the identity capability shard, and merged as `3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013`. Implementation and regression files match across the two merges. HF-30 and HF-31 are accepted against their own checks. Prepare remains active while the complete stock journeys and Demo Main promotion are pending. [Hotfix merge](https://github.com/mcpdev80/baseharbor/commit/e87ba12677d8e33ebb92fdddc8b9425a15a1dd6e) · [Hotfix required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778247445/job/153378890821) · [Develop merge](https://github.com/mcpdev80/baseharbor/commit/3a34bcebc9a7f7ff0594c8db7b27ba7dba3f4013) · [Develop required check](https://github.com/mcpdev80/baseharbor/actions/runs/49778245830/job/153381433303)


## Exact candidate with the Prometheus browser transport fix

Core `57c631d0cbcf340802d85c773c485e1555043565` has tree `bab53999f1502d8a8640b8867caa87a79c4bce6a` and pins Demo `5c752d0ec743b5fb99d22c092c54401744aba707`. The revised release selector retains all 38 previous checks and binds the changed projection and retirement paths to existing lifecycle and observability gates. The first pair was stopped early after the mandatory release mapping changed the candidate tree. The replacement pair runs once per engine against the new exact head. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49789490428) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49789506974) · [HF-28](t-20261216-bughunt-04281-development-route-deadline.md)

The normal protected review and develop forward-port run in parallel. The stock evidence can be attached to a protected Core merge only after its tree and Demo pin match the tested head. Formal qualification remains pending full preparation. [Hotfix checks](https://github.com/mcpdev80/baseharbor/actions/runs/49789376565) · [Develop checks](https://github.com/mcpdev80/baseharbor/actions/runs/49789397884)

Both selected PR runs passed their required checks. The hotfix merge `c1d5503224cd1d3442c2b25590fb4ac0d44a4a1a` has the exact stock candidate tree, includes the tested head as an ancestor and retains the exact Demo pin. The dry merge into Main has the same tree. Develop merged at `593d7805fed563d4b4b4aab26c1c6e95d8ae0680` and the browser-transport implementation and tests match the hotfix. [Hotfix required check](https://github.com/mcpdev80/baseharbor/actions/runs/49789376565/job/153399033071) · [Develop required check](https://github.com/mcpdev80/baseharbor/actions/runs/49789397884/job/153398999582)

The exact Docker rerun verified metrics ingestion, completed development route reconciliation in 2.2 seconds and reported the canonical Prometheus URL ready. A later application status check returned DEGRADED and prevented the rest of the stock journey. The failed individual readiness check did not reach the hosted output. Targeted native diagnosis preserves the failed application long enough to read its actual Doctor and status results. [Docker exact job](https://github.com/mcpdev80/baseharbor/actions/runs/49789490428/job/153393259028)

The exact Podman reference run also verified the canonical Prometheus route and completed route reconciliation in 2.0 seconds. It then hit the same application readiness failure as Docker. The full stock lifecycle remains blocked on both engines. [Podman exact job](https://github.com/mcpdev80/baseharbor/actions/runs/49789506974/job/153393228699)


## Remaining readiness cases

The targeted native diagnostic identified two independent assertions. The Prometheus backend had received a mismatched HTTP Host and returned HTTP 421. HF-28 tracks the remaining Host/SNI correction. A private positive run with that correction verified the actual browser endpoint using both the unauthorized and authorized paths. The application still degraded because its optional Perses alert-evaluator state was counted as a required check. [HF-32](t-20261216-bughunt-04281-perses-alert-readiness.md) tracks that verified stock lifecycle blocker.

## Protected startup fixes and later stock results

The corrected Core head `4a1104a5495f753b0b2c0fb30731228f29e5dbd3` passed both-engine checks and merged as `2804bc3d5467fbceb64d7646a0206ce451f128f2`. The protected hotfix tree matches the tested head and preserves Demo `5c752d0ec743b5fb99d22c092c54401744aba707`. The corrections also passed and merged to develop. [Hotfix](https://github.com/mcpdev80/baseharbor/actions/runs/49796727002/job/153430880870) · [Develop](https://github.com/mcpdev80/baseharbor/actions/runs/49796760148/job/153434858561)

The exact Docker stock run completed Config Matrix, then verified routes, metrics ingestion and application READY in Guided. The subsequent New/Edit Footprint command was denied by local MCP. Shell UX, Init and static MCP next attempted to register a separate source-only Target while that Core still owned the engine. A focused native Docker test reproduced the source-only failure with a live Core and passed the same Shell UX gate before starting it. These defects block the remaining required stock checks and are recorded as [HF-33](t-20261216-bughunt-04281-source-only-gate-order.md) and [HF-34](t-20261216-bughunt-04281-mcp-footprint-local-authority.md). Preparation stays active. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49797105441/job/153419631952) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49797169200/job/153420546322)

## Verified source-first groups and managed owner boundary

Both reference runs on Core `954ff1c43e3f98c35cdc8e938cc38b302e9ce9f2` and Demo `cbbb026c4ba2dfdf8211847b654c8dbfc6f88db9` passed Shell UX, Init, source-only MCP and Config Matrix. Each then reached Guided application READY with real managed PKCE, verified metrics ingestion and canonical routes. The session expired before the next domain read after Doctor, then prevented normal owner cleanup. The corrected phases in HF-28, HF-32 and HF-33 are accepted with their own evidence. [HF-21](t-20261216-bughunt-04281-demo-managed-owner-renewal.md) remains the managed renewal defect. Its correction does not change Core authority, identity binding or consent. Complete stock remains required before qualification. [Docker](https://github.com/mcpdev80/baseharbor/actions/runs/49805279349/job/153447788627) · [Podman](https://github.com/mcpdev80/baseharbor/actions/runs/49805320506/job/153448877658) · [Demo correction](https://github.com/mcpdev80/baseharbor-demo/pull/215)
