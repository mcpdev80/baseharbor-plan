---
id: t-20261122-ci-operator-fixture-allowlist-gap
card_number: "0428-250"
card_short_title: "config-matrix bootstrap root"
type: bug
areas: [ci, testing]
release: v0.4.28
version: ""
parent: v0.4.28
owner: ""
kanban_status: closed
kanban_lane: closed
kanban_summary: "Run the Demo config-matrix bootstrap from the exact isolated project root that the test-only operator fixture authorizes,…"
kanban_title: 0428-250 · config-matrix bootstrap root
priority: high
depends_on: []
repos: [mcpdev80/baseharbor-demo]
prs: [mcpdev80/baseharbor-demo#186, mcpdev80/baseharbor-demo#191]
merge_heads: ["mcpdev80/baseharbor-demo#186@c51374006900b9cef5622d0b1ab21057dfda7b72", "mcpdev80/baseharbor-demo#191@8cf1c5c219d45c8e9ce1662baf1971539b7811be"]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/commit/3ebfb90daaf472a1f98a7fe648589bd3e15fb1cd", "https://github.com/mcpdev80/baseharbor-demo/pull/170", "https://github.com/mcpdev80/baseharbor-demo/blob/b086cf58bb2f7aafee30edf52ac4b8199daf7d0d/tests/config-matrix/run.sh", "https://github.com/mcpdev80/baseharbor-demo/blob/develop/tests/config-matrix/run.sh", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/45663390190", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/47220919583", "https://github.com/mcpdev80/baseharbor-demo/commit/d998f74cff578c5c4c0cb931721cd34c2909bae7"]
kanban_followup_needed: ""
---

- [x] t-20261122-ci-operator-fixture-allowlist-gap · Run Demo config-matrix bootstrap from its test-only allowed project root #task #release/v0-4-28 #status/closed #view/closed #board/planned #area/ci #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** unassigned · **Priority:** high  
    **PR:** [baseharbor-demo#186](https://github.com/mcpdev80/baseharbor-demo/pull/186), [baseharbor-demo#191](https://github.com/mcpdev80/baseharbor-demo/pull/191)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/3ebfb90daaf472a1f98a7fe648589bd3e15fb1cd), [proof 2](https://github.com/mcpdev80/baseharbor-demo/pull/170), [proof 3](https://github.com/mcpdev80/baseharbor-demo/blob/b086cf58bb2f7aafee30edf52ac4b8199daf7d0d/tests/config-matrix/run.sh), [proof 4](https://github.com/mcpdev80/baseharbor-demo/blob/develop/tests/config-matrix/run.sh), [proof 5](https://github.com/mcpdev80/baseharbor-demo/actions/runs/45663390190), [proof 6](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47220919583), [proof 7](https://github.com/mcpdev80/baseharbor-demo/commit/d998f74cff578c5c4c0cb931721cd34c2909bae7)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** unassigned  
**Priority:** high  
**PRs:** [baseharbor-demo#186](https://github.com/mcpdev80/baseharbor-demo/pull/186), [baseharbor-demo#191](https://github.com/mcpdev80/baseharbor-demo/pull/191)  
**Source:** 
<!-- /generated:links -->

## Background and current finding

H-V30 initially suspected a missing Core test-only operator allow-list form. Later evidence cleared Core PR #1815 and isolated the remaining defect to Demo PR #170: `tests/config-matrix/run.sh` exports the allowed bootstrap root but invokes `baha up` and `baha doctor` from another working directory. Independent review of #170 at `b086cf58bb2f7aafee30edf52ac4b8199daf7d0d` returned REVISE on this cwd mismatch. Do not widen the Core allow-list.

## Goal

Run the Demo config-matrix bootstrap from the exact isolated project root that the test-only operator fixture authorizes, preserving fail-closed Core authorization and the rest of the matrix.

## Scope

- In scope: exactly `tests/config-matrix/run.sh` in `mcpdev80/baseharbor-demo`, on the Owner-opened successor PR #186 branch. For the bootstrap, set `bootstrap_root` to the isolated `baseharbor-core-bootstrap.*` directory, set `BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT` to that exact path, and run both `baha up` and `baha doctor` from a subshell whose current directory is `bootstrap_root`. Preserve temp-root cleanup and all existing config-matrix cases.
- Out of scope: Core allow-list or production authorization changes, any other Demo file, `.github/**`, and unrelated config-matrix cases. Do not broaden the test fixture or alter workflow routing.
- Before editing, refresh PR #186 and `develop`; merge current `origin/develop` normally if needed, preserve the current PR head and push normally. No force-push, no edits to historical #170 worktrees, and no new PR.

## Acceptance

1. The bootstrap process and readiness check execute with the same `bootstrap_root` as both current directory and `BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT`; the real script path must exercise this.
2. The test-only Core allow-list, production authorization behavior, app cases, and cleanup trap remain unchanged.
3. The exact changed-file set is only `tests/config-matrix/run.sh` in PR #186; record final head and current base.
4. The existing `Config Matrix · full config-matrix acceptance` Hosted job executes and passes on the final exact PR head. No workflow edit or gate bypass.

## Required checks

- **Test binding (select exactly one):** ☒ normal (existing path-triggered acceptance) · ☐ contract · ☐ new check.
- Exact suite: `tests/config-matrix/run.sh`, invoked by `bash scripts/acceptance.sh config-matrix`.
- **Hosted CI route:** changes to `tests/config-matrix/run.sh` trigger `.github/workflows/pr-config-matrix.yml`, job `Config Matrix · full config-matrix acceptance`, which checks out the exact PR head. Its configured timeout is 60 minutes; observe the run to terminal and record the URL and outcome.
- No local acceptance/runtime test, selective skip, or alternate green claim. Final handoff records exact PR head, base, changed file, trigger, and terminal Hosted result.

## Dependencies and file ownership

- Owned files or areas: `tests/config-matrix/run.sh` (Demo repository).
- Shared files: none.
- Dependencies: none. Live PR #186 is OPEN at head `6d0826b15239b9c8b961e244757a6dac0018110d`, base `develop` `58ac70679efe5f7e95bd47d602841704fb9ffa67`, and contains only the owned file. The Owner opened #186 as the successor after closing #170; this disposition authorizes continuation on #186 and supersedes the older no-second-PR instruction for this card only. Live session inventory has no 0428-250 worker; preserve all detached/historical worktrees. Core PR #1815 is merged and is not part of this task.
- `gh pr checks 186` reports no checks on the current head. That is not qualification evidence. The first normal PR update must trigger the existing focused Config Matrix workflow and its required exact-head check.

No release or deployment is authorized; independent review and required Hosted CI remain mandatory.

UMKLASSIFIZIERT (f0f6c8b4 H-V30): KEIN baseharbor allow-list gap. baseharbor ci_integration_operator_enabled.go ist bewusst eng+korrekt (:327-330 prefix baseharbor-core-bootstrap.*). Fix liegt in baseharbor-demo/tests/config-matrix/run.sh + reference-journey: temp-root prefix auf baseharbor-core-bootstrap.* + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT exportieren (core-bootstrap.sh:9 muster). 0847d100 drauf. Entblockt #1746 static core-bootstrap/config-matrix/reference-journey/shell-ux zellen.

UMKLASSIFIZIERT (f0f6c8b4 H-V30): KEIN baseharbor allow-list gap. baseharbor ci_integration_operator_enabled.go:327-330 ist bewusst eng+korrekt (prefix baseharbor-core-bootstrap.*). Fix liegt in baseharbor-demo/tests/config-matrix/run.sh + reference-journey: temp-root prefix baseharbor-core-bootstrap.* + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT exportieren (core-bootstrap.sh:9 muster). Entblockt #1746 static core-bootstrap/config-matrix/reference-journey/shell-ux. Repo: baseharbor-demo (nicht baseharbor).

UMKLASSIFIZIERT: baseharbor allow-list bewusst eng+korrekt; fix in baseharbor-demo tests/config-matrix + reference-journey (temp-root prefix baseharbor-core-bootstrap.* + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT export). 0847d100 dispatched. Entblockt #1746 static core-bootstrap/ config-matrix/reference-journey/shell-ux zellen.

GELOEST in baseharbor-demo tests/config-matrix/run.sh (commit 0249c9f, demo PR #170 draft): temp-root basename baseharbor-core-bootstrap.XXXXXX (zeile 9) + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT export vor core-up (core-bootstrap.sh:9 muster, bootstrap_root=matrix_root damit cwd==allowedRoot). Local docker smoke: baha up --yes allow-list + startet Core (PG/OpenBao) statt missing operator. baseharbor/.github/allow-list/guard unberuehrt. reference-journey/run.sh existiert nicht auf develop. Entblockt #1746 static core-bootstrap/config-matrix auth-zellen. Review auf baseharbor-demo CI + merge. Kein baseharbor aenderung.

RECONCILED (Owner sweep): #1812's 8 red light gates fail on the CORE test-only operator fixture allowlist cmd/baha/ci_integration_operator_enabled.go (ciIntegrationManagedLocalGateReason :96; predicate group :230-317), NOT on baseharbor-demo#170. The 5 forms ABSENT from Core allowlist (verified git grep on develop 5ab9fe4): config organization set, policy explain, app inspect ., target -o json, app list --all-targets -> fixture denies -> noninteractive OIDC. demo#170 is a separate demo-slice; it must NOT stand in for the Core fix. Required owner action: add these 5 predicate branches in the Core fixture. THIS (not #1812's workflow) is the last blocker to #1812 green.

RE-ROUTED (333cfa7a NEW Core lane): demo#170 (0847d100 GONE) cannot fix Core. Lane edits Core cmd/baha/ci_integration_operator_enabled.go -> allowlist the 5 test-only operator forms + tests, new branch + PR vs develop. Real #1812 gate unblocker.

Correction round from Owner exact-diff review of #1815 (head c1b3da4f): matchers too short vs pinned-Demo run.sh real calls. Route full forms per consumer gate (config organization set --source local --location $ARTIFACT_DIR/policy-organization --environment dev -o json; policy explain -e dev; app inspect . -o json), constrain location under ARTIFACT_DIR, add wrong-gate/nearby negatives, no broad config/policy, leave 'policy check' out unless Hosted shows it. Verify via #1812 14-gate runtime suite.

Exact-diff rejection at c1b3da4 despite green run 45280968918: config organization set is mutating and cannot be labeled read-only/non-mutating; remove or restrict only to demonstrably disposable ARTIFACT_DIR config. All new table cases set otherGate=false, so wrong-gate negatives are untested despite claims. Add real negatives. Exact-head Hosted + #1812 14-gate proof required. HOLD until correction/acceptance resolves.

Reconciled head 96bddb63 (run FAIL:1 = the mismatch). Fixture bug: test lines ~560/~597 use literal $ARTIFACT_DIR/policy-organization in tc.args; predicate demands real filepath.Join(Getenv(ARTIFACT_DIR),..) prefix -> positive case can't admit. Routed w50: build location via os.Getenv/filepath.Join (args after t.Setenv), keep connectivity case as wrong-gate NEGATIVE, no literal. exact-head Hosted rerun; #1815/#1812 blocked until green; no merge; no review worker.

Reconciled 96bddb63 run 45290560102 (in_progress, native docker/podman running). Two test self-contradictions routed to w50: (1) literal $ARTIFACT_DIR positive path; (2) NEGATIVE table ~651/654 rejects the same 'config organization set' form on the SAME policy gate the POSITIVE table admits. Resolution: 'config organization set' mutating -> admit ONLY isolated-disposable (source=local AND location == filepath.Join(Getenv ARTIFACT_DIR,'policy-organization')) on policy; negatives = wrong-gate (connectivity) + mutation variants (location outside that dir, source!=local, extra positional). Pos/neg must be mutually consistent. exact-head Hosted; #1815/#1812 held until corrected checks + 14 gates; no merge; no review worker.

Run 45293103914 fail (ci-integration-operator-seam-tests). Two bugs: (1) ciIntegrationConfigOrganizationSet validates args[3]=='--source' but not the VALUE -> --source git admitted (fix: require args[4]=='local' + location under /perses... so git//home-real fail-closed). (2) fail-closed test loop line ~651 lists 'policy explain' on POLICY gate, contradicting the positive admit (move to wrong gate or drop). Routed w50; head f78e360af; new exact-head Hosted run required; #1812 behind acceptance; no merge; no review worker.

Rebased/corrected head bb06696 — both prior bugs verified FIXED in code: (1) ciIntegrationConfigOrganizationSet now validates args[4]=="local" (source VALUE) + location constraint -> --source git / non-ARTIFACT_DIR fail-closed; (2) policy explain is admitted-positive ONLY on policy (561/562) and asserted NOT-admitted on WRONG gates (connectivity loop @692, full-destroy @607) — no self-contradiction. Run 45295270548 PENDING behind old-head runtime jobs; keep polling; #1812 follows #1815 acceptance + needs all 14 gates. No re-steer (lane busy, fix landed); no merge; no review worker.

Corrected matchers green at bb06696 BUT base stale (6df6807e vs develop 951014e9 after #1810) -> required context PR Selected Checks missing on new base. Routed w50: rebase lane-0428-250 onto develop 951014e9 + exact-head Hosted rerun. #1812 refreshes after #1815 lands. no merge; no force; no review worker.

OWNER took over #1815: rebased the single commit onto develop cd2fcda7, force-with-lease push = new head d54bced8 (identical 2-file/292-line scope). Prior run 45304374778 completed SUCCESS (both Docker+Podman data-capabilities selected gates green). New exact-head Hosted CI on d54bced8 is REQUIRED (owner will trigger/or lane watches). w50 (0428-250) STOPPED on #1815 to avoid concurrent push. #1812 downstream still awaits #1815 merge + owner scope decision.

Owner merged #1815 (squash 3ebfb90d) after exact-head run 45309374778+45309392763 SUCCESS. Core operator-fixture allowlist gap closed; develop now 3ebfb90d. Downstream: #1818/#1650 inherit shared ci_integration_operator_enabled.go fixture from develop.

## Historical handoff log — 2026-11-30 (superseded by current contract above)

Core PR #1815 remains accepted; this card now waits because related Demo PR #170 remains OPEN with a distinct payload not superseded by #1815. Demo PR #181 is also OPEN, targets `main`, and is `CONFLICTING`; that base-branch conflict remains recorded for routing.

Disposition update: Core #1815 acceptance is complete, but Demo #170 remains open with an independent tests/config-matrix/run.sh payload. The exact PR blob a14357f35b77917163a00f845852b821150e8e29 differs from develop blob 620b09b57703f8c9ed7d60018cad7d26869ee45b; exact-head run 45663390190 failed on #170 head b086cf58bb2f7aafee30edf52ac4b8199daf7d0d. Follow-up is tracked by #170; resolution awaits Owner/review worker disposition.

## Independent disposition and focused correction — 2026-11-30

Independent review of Demo #170 at `b086cf58bb2f7aafee30edf52ac4b8199daf7d0d` returned REVISE: the script sets the allowlisted root but does not execute the bootstrap from that directory. Previous manual smoke from that directory does not prove the script path; no successful exact-head PR checks were found. review worker is preparing a focused correction in isolation; no acceptance or merge claimed. The config-matrix workflow can run a full 60-minute acceptance, so assess the Owner’s no-large-CI constraint before any push that triggers it.

## Local correction and CI constraint — 2026-11-30

An isolated Demo checkout has local correction commit `492e9c043ae4f1a9ed5fe258f76da9a42ad9ef61` after merging Demo develop `58ac70679efe5f7e95bd47d602841704fb9ffa67` locally. It restores the bootstrap and doctor subshell with `cd "$bootstrap_root"`; the allowed root and actual working directory now match. Shell syntax and a focused mock of the exact bootstrap block passed locally; runtime acceptance was not run. Do not mistake these focused checks for hosted runtime qualification. The branch has not been pushed: current `pr-config-matrix.yml` selects full config-matrix acceptance with a 60-minute timeout for changes in this path, conflicting with the Owner’s prohibition on large CI runs. Independent review and a suitably focused qualifying path remain necessary before acceptance and merge.

An independent review session returned APPROVE for local commit `492e9c043ae4f1a9ed5fe258f76da9a42ad9ef61` against Demo develop `58ac70679efe5f7e95bd47d602841704fb9ffa67`. This is static review, not hosted runtime qualification; the commit remains local and the card remains waiting for an appropriately scoped qualifying path.

## Handoff — 2026-11-30

The focused #170 correction remains preserved locally at `492e9c043ae4f1a9ed5fe258f76da9a42ad9ef61` in an isolated Demo checkout, independently reviewed and not published because the existing workflow would trigger a full Config Matrix. No acceptance is claimed. The independent review session releases its claim while the appropriately focused qualification path remains unresolved; retain this wait and do not dispatch duplicate work against the local candidate without reconciling it first.

## Current dispatch disposition — 2026-12-02

Live PR #170 remains OPEN at head `b086cf58bb2f7aafee30edf52ac4b8199daf7d0d`, base `develop`; its only changed path is `tests/config-matrix/run.sh`. Current Demo `develop` is `58ac70679efe5f7e95bd47d602841704fb9ffa67`; GitHub compare reports this candidate 2 commits ahead and 1 behind, so the worker must integrate current `develop` with an ordinary merge before the final push. No live worker owns this card. The previously documented local correction is not on the remote candidate and was not found at its documented worktree path during this preparation. The Owner has lifted the cost-control stop; the existing full Config Matrix check remains mandatory.

2026-12-02 Coordinator disposition after worker handoff 2902 and automation 2903: removed from Ready dispatch pending supported cross-repository reservation. Preserve the existing lane/worktree until Coordinator verifies its state; no merge, push, CI, or second worker. Core #1815 is merged; Demo #181 is closed; #170 alone remains active.

2026-12-02 worker handoff 2906: Lane parked and safely released, remote #170 remains unchanged. Clear the stale worker claim; preserve its worktree until separately reconciled.

2026-12-02 worker handoff 2906 verified: Lane parked and its seat safely released; remote #170 is unchanged. Clear the stale worker claim and retain its worktree until independently reconciled.

2026-12-02 Coordinator disposition after Coordinator DB handoff 2916: supported mission-based cross-repo dispatch is confirmed. Dispatch through an explicit baseharbor-demo mission; verify #170/develop on mcpdev80/baseharbor-demo, normal merge of current develop, preserve one-file scope tests/config-matrix/run.sh, trigger and personally observe the required 60-minute Config Matrix Hosted job to terminal. Worker may start immediately after reservation; no GO. Lane remains released and its worktree preserved.

2026-12-02 Live-Abgleich: PR #170 ist CLOSED, nicht gemerged; closedAt 2026-12-02T09:38:09Z, actor mcpdev80, head branch lane-0428-250-demo-operator-root wurde geloescht. Kein Worker-Neustart, kein Push und kein CI. Wegen des Task-Vertrags gegen einen neuen PR bleibt die Karte bis zur Owner-Entscheidung blockiert.

2026-12-02 aktueller Abgleich nach Coordinator 2945: PR bleibt CLOSED und nicht gemerged (GitHub headRefOid 0378a2fa69bdc2ca69588a1ccd12265c69029e7e); dieses Objekt ist im Repo nicht vorhanden. Der Remote-Branch wurde nach dem berichteten Vorwaerts-Push erneut angelegt und zeigt aktuell 6d0826b15239b9c8b961e244757a6dac0018110d; der letzte nachgewiesene Push c64a91f3fc45a379afd7fedc99ab30459900af75 hatte Parent 0249c9f73c21f46ba532fddc94a764e772f69acf und lag vor dem Owner-Schliessen. PR-Ref und Branch-Ref stimmen nicht ueberein. Keine PR-/Branch-Aenderung oder CI durch Coordinator; Owner-Entscheidung bleibt erforderlich.

2026-12-02 Coordinator 2945 zusaetzlich: Vor dem Owner-Schliessen (09:38:09Z) wurde c64a91f3fc45a379afd7fedc99ab30459900af75 gepusht; fuer diesen Push fand Coordinator keinen pull_request-Run. Die bestehende Demo-Workflow-Datei .github/workflows/pr-config-matrix.yml deklariert pull_request, aber Trigger/Path-Auswahl bleibt ungeklaert. Das liegt ausserhalb dieser Karte und im Owner-Workflow-Scope. Vor einer Wiederaufnahme muessen Owner die Branch-/PR-Referenz und die Moeglichkeit der geforderten Hosted-Matrix klaeren; keine Lane darf den Workflow selbst aendern oder den Gate umgehen.


## Owner successor disposition — 2026-12-02

The Owner opened Demo PR #186 (`lane-0428-250-demo-operator-root`) at `6d0826b15239b9c8b961e244757a6dac0018110d` after closing #170. PR #186 sets the allow-listed root but still invokes `baha up` without changing into that root; the current `develop` script already uses a `cd` subshell, so the remaining defect is directly evidenced and bounded to this one file. Continue the same 0428-250 objective on #186; do not touch Core authorization, workflows, or the preserved #170 worktrees.


2026-12-02 Aufbereitung: Nach Owner-Eröffnung von #186 ist die Karte inhaltlich auf das eine Demo-Testskript begrenzt; der Live-Queue-Check liefert jedoch `großer Pflicht-CI-Lauf; aktuell nicht dispatchieren`. Wegen der aktuellen Vorgabe „kein Voll-CI“ steht sie auf waiting und zählt nicht als Ready-Reserve.


## PO disposition — V2 3225 (2026-12-02)

Keep this task in `wait`. Live PR #186 is OPEN at `6d0826b15239b9c8b961e244757a6dac0018110d` and has no check runs. Coordinator confirms the required Config Matrix workflow has not produced a pull-request run; its trigger/path selection is unresolved in the Owner-owned `.github/workflows/pr-config-matrix.yml`, which is outside this card's allowed scope. Do not dispatch a worker without a qualifying Hosted path, do not edit the workflow here, and do not waive or skip the required gate. Resume when the Owner resolves the PR/branch and workflow trigger so the exact candidate can receive the required check.


2026-12-02 PO-Hold: Owner-Nachfolger PR #186 bleibt offen ohne Checks; die Queue stuft den verpflichtenden Config-Matrix-Lauf als groß ein. Keine Dispatch-Freigabe in dieser Runde.


## PO correction — V2 3252 (2026-12-02)

The older Aufbereitung note referring to a `kein Voll-CI` constraint is superseded: the Owner revoked the cost stop. This card is blocked because no qualifying exact-head Hosted Config Matrix result exists and workflow trigger/path ownership is reserved to the Owner, not because of CI cost. Resume after the Owner resolves the trigger/path and PR #186 receives the required check. No bypass or workflow edit from this card.

## Current integration evidence

[Demo #186](https://github.com/mcpdev80/baseharbor-demo/pull/186) merged to develop at `d998f74cff578c5c4c0cb931721cd34c2909bae7` from exact reviewed head `c51374006900b9cef5622d0b1ab21057dfda7b72` against `7b6e5a0de6e59b0c7a0b693f87e9e83114bcddd3`. Its complete diff contains only `tests/config-matrix/run.sh`. The [required pull-request run](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47220919583) selected and executed `config-matrix` successfully. The reused helper runs the consented bootstrap in its registered project root and runs the readiness check from the same directory. The helper binds the allowed-root environment variable for the bootstrap mutation only. The readiness command has the same current directory but lacks that binding, so acceptance criterion 1 remains open.

## Demo follow-through

The follow-through scopes the same temporary project directory and READY fixture variable to both consented `baha up` and `baha doctor`. The exact-head Config Matrix passed and the follow-through merged to Demo `develop` as `42388fc6886890c9ddd9da08023a99416b649171`. [Demo #191](https://github.com/mcpdev80/baseharbor-demo/pull/191), [hosted run 47227925083](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47227925083).

## Acceptance record

Independent review verified both commands in the same allow-listed fixture directory, its cleanup, and the complete Config Matrix run on the integrated head. [Run 47227925083](https://github.com/mcpdev80/baseharbor-demo/actions/runs/47227925083).
