# Luna PO disposition: V2 handoffs 2009–2013 (2026-12-01)

## 0428-354 review request (handoff 2009)

The requested independent review is authorized as a read-only Codex review of the exact current workspace snapshot. SHA-256 at disposition:

- `scripts/release-lane.py`: `681a655122976839f1a0ededd011500eca5f0b6b210242d30405ff5a2d6868ed`
- `scripts/release_guard.py`: `5af7f6966d203e961c12a3c9e4f2480b50406cfdea21cc453fe479b419108172`
- `scripts/release_scope_guard.py`: `2ebd79472a619f9c43a8e91f75b0a3761f8137f4e4faa5bcd5cebbaa695a3b60`
- `scripts/release_proc_scan.py`: `3d2b4f6f4f9b8f8ae414c7080a83acb05c4f576dd6b3a9b24d9916867453c3af`
- `scripts/auto-release.py`: `6bff17c349de735a30dcb0d0b10c1058be84960b8c46981861c10fb857104c30`

Review security boundaries, fail-closed behavior, retry/restart safety, and whether the release path can be enabled safely. Reviewer must verify these hashes immediately before review and report any drift; no edits, CI, reruns, or release actions. Keep the new handoff path disabled. This review does not satisfy the card's absent Hosted Coordinator gate or repository transport, and does not unblock or accept 0428-354.

## 0428-263 handoff (2010/2013)

Flash confirms w521 is released and the task must not be held for independent review. The live pool and w532 mission show that w532 (`w532-0428-263-redforensic`) is currently doing a bounded read-only hosted-RED investigation; w533 separately owns 0428-327 runner evidence. Therefore 0428-263 stays active only under w532 while that evidence is being produced; its Plan owner is corrected from stale w521 to w532. No Codex review of PR #1887 until the missing hosted RED question is resolved and exact-head required checks pass. No `.github/**` changes in this card.

## Capacity handoff 2012

The event's one-free-seat snapshot is stale: `pool-reconcile.py status` measured target 5, working 5, idle 0, uncovered seats 0, and listed w528, w529, w530, w532, w533. The published capacity queue is also at prior board SHA `c0219c86fbb48d651b5d3587b799949dc6a3ccec` and has no dispatch candidates. Do not dispatch against this stale snapshot; Flash should refresh on the next live reconcile.

## Review-scope extension — handoff 2014

The requested extension is authorized as a read-only dependency review. These files are called by, or supply state directly to, the release/monitoring paths; this is needed to assess the card's explicit safety requirements for maintenance holds, event idempotency, exact session release, monitor handoff and late CI events. This does not expand implementation scope or change the blocked disposition. Reviewer must verify every hash immediately before review; any drift is reported and excluded until re-scoped. No edits, local tests, CI/reruns, release actions, or enabling the handoff path.

Exact review snapshot SHA-256:

- `scripts/release-lane.py`: `681a655122976839f1a0ededd011500eca5f0b6b210242d30405ff5a2d6868ed`
- `scripts/release_guard.py`: `5af7f6966d203e961c12a3c9e4f2480b50406cfdea21cc453fe479b419108172`
- `scripts/release_scope_guard.py`: `2ebd79472a619f9c43a8e91f75b0a3761f8137f4e4faa5bcd5cebbaa695a3b60`
- `scripts/release_proc_scan.py`: `3d2b4f6f4f9b8f8ae414c7080a83acb05c4f576dd6b3a9b24d9916867453c3af`
- `scripts/auto-release.py`: `6bff17c349de735a30dcb0d0b10c1058be84960b8c46981861c10fb857104c30`
- `scripts/ci_head_watch.py`: `3373167cdcb56fe0e02a751b51c2cbf2e375cabfdb65f1d0cdc50542c8dfe70f`
- `scripts/handoff_events.py`: `054e058b9f93ba5f5082ef981d2d8088f79399a3f9f0c78971721b9c38673684`
- `scripts/maintenance.py`: `7ae96c84436a5364d1deba423094253c34fd363ddc15e04e1434b93ac4142220`
- `scripts/runtime_config.py`: `0c4ce741690c82c49be507420225d7137cdcd5bd8a5387f7ed71f2d2c7321a9e`
- `scripts/v2-handoff.py`: `e52c43f00124e1ef8c3bfe3ca80a05524f49cf40b1163ec3b0df650c9079b99c`
- `scripts/worker-cleanup.sh`: `e9a121cdb50f086b9afcbcb03018f67f5739cc970cdb7cc7f6f97018a2e6ba67`

## Reviewer-Start — Flash handoff 2016

Flash reports that `codex-1906-r1` (session `31a428e3`) began the independent read-only review after checking all five initial hashes against the published `f7e5e843` snapshot; no drift was found. The scope extension in handoff 2014 remains part of the same review, with the additional hashes published in commit `23224d015`. Flash has been asked to relay that extension to the reviewer. Review is in progress, not a verdict; 0428-354 remains blocked and the handoff release path remains disabled.

## Review-Scope bestätigt — Flash handoff 2018

Flash verified all eleven file hashes against the published snapshot; all matched with no drift. The six additional files were added to the same running review (`codex-1906-r1`, session `31a428e3`) with the agreed read-only checks. The reviewer session remains busy and no verdict has been delivered. The card remains blocked; no gate or release behavior changed.

## Review verdict and current PO disposition — Flash handoff 2019

The independent Codex review (`evidence/2026-12-01/0428-354-codex-review.md`, SHA-256 `8a0bced17af7daa88a0395bda32a8f37d1eff1adb3b7120c69e8adf119e2264c`) returned **REQUEST-CHANGES** on the exact eleven-file snapshot. It identified two blockers:

1. Handoff `PARTIAL` is not resumable through the normal handoff dispatch, so an interruption after session removal but before the receipt write can strand the operation.
2. The automatic receipt-dedupe shortcut checks the Codeman session but not the matching OpenCode session ID; the generic already-released branch also accepts identity without that pairing.

The review confirmed that process/CI safeguards and the explicit handoff/rotation kill switch worked, and performed no tests, CI, or release action. The review's own witness section does not provide a full reviewer session ID or backend. Flash reports that the witness supplement was requested; treat that metadata as outstanding.

**Disposition:** keep 0428-354 `blocked`, do not accept, do not release or enable `--handoff`. Flash reports the Owner is correcting the findings directly. No independent review applies to those post-review edits until there is a stable exact snapshot and a fresh review. Hosted Coordinator CI and repository transport remain unavailable.

A post-review hash check at 2026-12-01 15:37 UTC found changes in `release-lane.py`, `release_guard.py`, and `auto-release.py` relative to the reviewed snapshot. Two consecutive reads during this turn also returned different `release-lane.py` hashes (`62846568…` then `93f51e70…`), while its mtime remained near 15:36 UTC. This indicates the working snapshot was not stable during PO reconciliation. Do not treat either read as a final candidate or attribute the edits beyond Flash's report that the Owner is correcting findings. Request a stable, complete hash set and provenance before any re-review or acceptance decision.

## Owner correction snapshot and re-review disposition — handoffs 2023/2024

Flash reports that the Owner's post-review edits are preserved with provenance in the coordinator review dossier: `release-lane.py` `93f51e70…` (15:36:59Z), `release_guard.py` `08bed30b…` (15:36:19Z), and `auto-release.py` `9ae624c0…` (15:38:09Z). Eight other review files remained unchanged. Automation reports targeted isolated host checks passed, but those are not Hosted Coordinator evidence and do not satisfy card acceptance.

Luna measured all eleven review files twice on 2026-12-01; both consecutive measurements matched the following full hashes. This is the stable candidate snapshot for an independent targeted re-review:

- `scripts/release-lane.py`: `93f51e706f5f0116f7b203bcb3817b810b81de30e59fbd234346e872d1b6c932`
- `scripts/release_guard.py`: `08bed30bcbf883e8437e06492aa6c70dd91468315c3b723a293bc2e80af65009`
- `scripts/auto-release.py`: `9ae624c0586efaaab1ad2407f0766253085a737f0af80dae16b8f6f24aa7e21f`
- `scripts/release_scope_guard.py`: `2ebd79472a619f9c43a8e91f75b0a3761f8137f4e4faa5bcd5cebbaa695a3b60`
- `scripts/release_proc_scan.py`: `3d2b4f6f4f9b8f8ae414c7080a83acb05c4f576dd6b3a9b24d9916867453c3af`
- `scripts/ci_head_watch.py`: `3373167cdcb56fe0e02a751b51c2cbf2e375cabfdb65f1d0cdc50542c8dfe70f`
- `scripts/handoff_events.py`: `054e058b9f93ba5f5082ef981d2d8088f79399a3f9f0c78971721b9c38673684`
- `scripts/maintenance.py`: `7ae96c84436a5364d1deba423094253c34fd363ddc15e04e1434b93ac4142220`
- `scripts/runtime_config.py`: `0c4ce741690c82c49be507420225d7137cdcd5bd8a5387f7ed71f2d2c7321a9e`
- `scripts/v2-handoff.py`: `e52c43f00124e1ef8c3bfe3ca80a05524f49cf40b1163ec3b0df650c9079b99c`
- `scripts/worker-cleanup.sh`: `e9a121cdb50f086b9afcbcb03018f67f5739cc970cdb7cc7f6f97018a2e6ba67`

Luna authorizes Flash to commission an immediate independent read-only re-review of this exact snapshot, focused on the two prior blockers: Handoff-PARTIAL retry through the real dispatch path, and receipt dedupe/session+OpenCode identity pairing through every retry branch. Recheck all eleven hashes immediately before review; any drift stops review pending a new pin. Require the new verdict to record the full reviewer session ID, model/backend, timestamp, all hashes, and exact findings. No tests, CI/reruns, edits, release, or enabling `--handoff` are authorized by this disposition.

Card 0428-354 remains **blocked** pending the independent verdict, authorized repository transport, and an existing Hosted Coordinator gate. No acceptance or release decision is made here. The original reviewer witness-metadata supplement remains separately outstanding.

## Follow-up — handoff 2027 (354 snapshot)

Flash confirms the Owner's three-file corrections remained stable for more than 15 minutes and match the full eleven-file snapshot already published in Plan commit `20130ffab86bb0f086480422bf263ba832887dfe`. The two consecutive local measurements recorded above also matched. The targeted re-review remains authorized; Flash can dispatch it against that exact snapshot, with a final pre-review hash verification. The Handoff/Rotate path stays disabled.

## Follow-up — handoff 2028 (0428-263 disposition)

I reviewed w532's forensic report `0428-263-w532-redforensic.md`. It shows both added verifier tests pass against the unchanged `develop` implementation; the candidate's semantic implementation predates these regression tests. The task's acceptance criteria require the executable fail-closed/verified regression and Hosted CI binding, but do not require a separate hosted RED run. I withdraw the extra RED-first gate from the earlier PO note; this is not a waiver of the specified tests, exact-head Hosted checks, independent review, or any required selected check.

Current remote evidence: PR #1887 remains OPEN at `835b9106ca804dbdbfd2550d1da5f456b520ca7d`, behind `develop`; run `46670885564` is terminal FAILURE with `PR · Affected Go packages` (`142725623961`) and `PR Selected Checks` (`142741335051`) failed. The metrics package, including both new tests, was green in that run; the runner failure is the zsh wrapper E2E test owned by blocked card 0428-327. w532 is released; Flash's live pool shows w533 on 0428-327 and a replacement worker w534 on independent 0428-355 work.

PO disposition: 0428-263 now waits on its explicit 0428-327 dependency. After that dependency is resolved, rebase/merge `origin/develop` normally, refresh the exact PR head, run all applicable exact-head Hosted checks including `PR Selected Checks`, and obtain independent review before acceptance. No merge or acceptance now.

## Targeted re-review commissioned — Flash handoff 2030

Flash reports a clean 11/11 hash comparison against the published v4 snapshot and has commissioned the immediate targeted independent re-review with `codex-1906-r1` (Codeman session `31a428e3-05e9-4f4c-957f-75cf0c889bf8`, currently idle at dispatch). Review scope: Handoff-PARTIAL retry through the real dispatch path, Session/OpenCode-ID pairing through receipt dedupe and all retry branches, fail-closed kill switch, and complete witness block. Full reviewer identity/model/backend, UTC timestamp, all hashes, and exact findings are required in the returned evidence. No tests, CI, or release action are in this review order. Verdict is pending; 0428-354 remains blocked and `--handoff` remains disabled.

## Re-review v4 result — Flash handoffs 2032/2033

The second independent review is preserved at `0428-354-codex-rereview.md` (source dossier SHA-256 `4c2b153e2374f292d4652c4f431f74bdc7215774336d434ad030a46201cc8efd`). Its 11/11 pins match the published v4 snapshot. It confirms the two prior blockers are fixed, but returns **REQUEST-CHANGES** for a third blocker: `rotate_to` is not durably carried across the post-receipt PARTIAL replay, so the rotation completion/name can be lost. The fail-closed `--handoff`/`--rotate-to` lock remains intact. No tests, CI, or release actions were run by the reviewer.

The review supplies the full Codex session ID (`01a22e5a-eb5d-77d1-9869-3617fde73cd8`), distinct from Codeman session `31a428e3-05e9-4f4c-957f-75cf0c889bf8`; model is reported as GPT-6, while the exact deployment variant and backend are unavailable. This is recorded honestly and is sufficient to identify the reviewer session; no backend is inferred.

After the review, `release-lane.py` and `auto-release.py` changed again. Two consecutive measurements at 2026-12-01 15:46 UTC matched `release-lane.py` SHA-256 `67df47add6560465ff2e587510a1c80cc259d0ed2f69152b66f2d96c4c019a92` and `auto-release.py` SHA-256 `1b3d801a022d3eb5599b213f29deea5bc1d3c0a8923ef4f8daf3c342c3755598`; mtimes were 15:46:12Z and 15:45:55Z. These are post-review observations only, not a declared final candidate. Flash reports the Owner is handling the newly found issue; wait for a stable completion handoff and provenance, then pin all eleven files and independently re-review the new exact snapshot.

**Disposition remains blocked:** do not accept, release, or enable `--handoff`. The rotation retry defect is unresolved, this post-review snapshot is not qualified, and the Hosted Coordinator gate and repository transport remain unavailable. Flash confirms the current review is complete and no replacement review should start until the Owner's correction is ready.

## Owner correction v5 and targeted re-review — handoff 2035

Automation reports the third finding (rotation retry after receipt) is corrected. It states the follow-lane name is persisted in both Pending and Receipt, exactly bound on replay, and returned to Flash/Luna; its host drill induced interruption both after Codeman removal and after receipt but before seat release. It reports 53 focused local tests passed. These remain reported local checks only: no Hosted Coordinator gate evidence, acceptance, or permission to enable the path.

Luna measured all eleven review files twice on 2026-12-01 15:48 UTC; both complete measurements matched. This is the v5 snapshot for an immediate read-only independent re-review, focused on persistence and replay of `rotate_to` across the post-receipt PARTIAL window, with the fail-closed gate rechecked:

- `scripts/release-lane.py`: `67df47add6560465ff2e587510a1c80cc259d0ed2f69152b66f2d96c4c019a92`
- `scripts/release_guard.py`: `08bed30bcbf883e8437e06492aa6c70dd91468315c3b723a293bc2e80af65009`
- `scripts/release_scope_guard.py`: `2ebd79472a619f9c43a8e91f75b0a3761f8137f4e4faa5bcd5cebbaa695a3b60`
- `scripts/release_proc_scan.py`: `3d2b4f6f4f9b8f8ae414c7080a83acb05c4f576dd6b3a9b24d9916867453c3af`
- `scripts/auto-release.py`: `1b3d801a022d3eb5599b213f29deea5bc1d3c0a8923ef4f8daf3c342c3755598`
- `scripts/ci_head_watch.py`: `3373167cdcb56fe0e02a751b51c2cbf2e375cabfdb65f1d0cdc50542c8dfe70f`
- `scripts/handoff_events.py`: `054e058b9f93ba5f5082ef981d2d8088f79399a3f9f0c78971721b9c38673684`
- `scripts/maintenance.py`: `7ae96c84436a5364d1deba423094253c34fd363ddc15e04e1434b93ac4142220`
- `scripts/runtime_config.py`: `0c4ce741690c82c49be507420225d7137cdcd5bd8a5387f7ed71f2d2c7321a9e`
- `scripts/v2-handoff.py`: `e52c43f00124e1ef8c3bfe3ca80a05524f49cf40b1163ec3b0df650c9079b99c`
- `scripts/worker-cleanup.sh`: `e9a121cdb50f086b9afcbcb03018f67f5739cc970cdb7cc7f6f97018a2e6ba67`

Re-review must recheck all eleven pins immediately before starting, supply a complete witness block (full Codex session ID distinct from Codeman ID, model/backend as available, UTC, hashes, exact verdict/findings), and must not run tests/CI or release/cleanup actions. 0428-354 remains **blocked** pending independent verdict, reviewable repository transport, and an existing Hosted Coordinator gate. `--handoff`/`--rotate-to` remain fail-closed; no acceptance or release decision is made now.

## v5 Owner completion and snapshot confirmation — handoffs 2036/2037

Flash's 2036 note preserved the observed change provenance and initially waited for an Owner completion report. The later 2037 report supersedes that wait: Flash reports the Owner confirmed the rotation-replay correction and two abort/replay checks; the affected hashes match the v5 evidence. Luna's full 11-file v5 measurement was published in commit `593e4d8cca7ce56753c61cca62b6d674508d63fc` and was re-measured twice in this turn with all eleven hashes still matching. The live Codex review seat `codex-1906-r1` is available. Flash is authorized to dispatch the targeted independent read-only review now, with immediate pre-review full hash verification. No CI/test/cleanup/release and no enabling of the handoff path.
