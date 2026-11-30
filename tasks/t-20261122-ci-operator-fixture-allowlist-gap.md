---
id: t-20261122-ci-operator-fixture-allowlist-gap
card_number: "0428-250"
card_short_title: "ci operator fixture allow-list"
type: bug
areas: [ci, testing]
release: v0.4.28
version: ""
parent: v0.4.28
owner: "Codex handoff (no active session)"
kanban_status: wait
kanban_lane: wait
kanban_summary: ""
kanban_title: 0428-250 · ci operator fixture allow-list
priority: high
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor-demo#170, mcpdev80/baseharbor#1815, mcpdev80/baseharbor-demo#181]
sources: []
blocker: ""
wait_reason: "Focused fix prepared locally; publishing would trigger full config-matrix CI, prohibited by current no-large-runs constraint."
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/commit/3ebfb90daaf472a1f98a7fe648589bd3e15fb1cd", "https://github.com/mcpdev80/baseharbor-demo/pull/170", "https://github.com/mcpdev80/baseharbor-demo/blob/b086cf58bb2f7aafee30edf52ac4b8199daf7d0d/tests/config-matrix/run.sh", "https://github.com/mcpdev80/baseharbor-demo/blob/develop/tests/config-matrix/run.sh", "https://github.com/mcpdev80/baseharbor-demo/actions/runs/45663390190"]
---

- [ ] t-20261122-ci-operator-fixture-allowlist-gap · Add the missing command forms to the test-only CI-operator fixture allow-list so static/core gates stamp the synthetic operator instead of failing closed #task #release/v0-4-28 #status/wait #view/wait #area/ci #area/testing #kind/bug
    <!-- generated:card -->
    **Owner:** Codex handoff (no active session) · **Priority:** high  
    **PR:** [baseharbor-demo#170](https://github.com/mcpdev80/baseharbor-demo/pull/170), [baseharbor#1815](https://github.com/mcpdev80/baseharbor/pull/1815), [baseharbor-demo#181](https://github.com/mcpdev80/baseharbor-demo/pull/181)  
    **Waiting:** Focused fix prepared locally; publishing would trigger full config-matrix CI, prohibited by current no-large-runs constraint.  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/commit/3ebfb90daaf472a1f98a7fe648589bd3e15fb1cd), [proof 2](https://github.com/mcpdev80/baseharbor-demo/pull/170), [proof 3](https://github.com/mcpdev80/baseharbor-demo/blob/b086cf58bb2f7aafee30edf52ac4b8199daf7d0d/tests/config-matrix/run.sh), [proof 4](https://github.com/mcpdev80/baseharbor-demo/blob/develop/tests/config-matrix/run.sh), [proof 5](https://github.com/mcpdev80/baseharbor-demo/actions/runs/45663390190)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** wait  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** Codex handoff (no active session)  
**Priority:** high  
**PRs:** [baseharbor-demo#170](https://github.com/mcpdev80/baseharbor-demo/pull/170), [baseharbor#1815](https://github.com/mcpdev80/baseharbor/pull/1815), [baseharbor-demo#181](https://github.com/mcpdev80/baseharbor-demo/pull/181)  
**Source:** 
<!-- /generated:links -->

## Found by H-V30 (f0f6c8b4) on develop 3cbb2bac

The 'authenticated BaseHarbor operator' needed by the static/core gates is a synthetic, test-only fixture present on develop via `cmd/baha/ci_integration_operator_enabled.go:24-119` (`withCIIntegrationOperator`, guarded by `DEMO_ATOMIC_GATE=1` + build tag `baseharbor_ci_operator_testonly`), stamped by `ciIntegrationOperatorContext` (:369-377, Subject `ci-acceptance-operator`, IssuerVerified true). The non-tagged build is a no-op (`ci_integration_operator_disabled.go:10`).

`ciIntegrationManagedLocalGateReason` (`:96-195`) builds an exact command-form allow-list (12 managedWorkload=true exceptions: read-only status :116, guided/observability/doctor :123-155, root-identity/init :161, local-core-bootstrap :304-352). A command form NOT in that allow-list (or a binary built without the tag) reaches `mcp.go:300/314-323` with no verified principal and fails closed with 'missing authenticated BaseHarbor operator'. The `coreinstallation.Load` check (:188-195) returns core-installation-not-loadable (:195), matching the atomic-podman-data-capabilities failure.

## Acceptance

1. Identify which failing command forms (init, up-as-bootstrap, config-matrix, reference-journey, shell-ux) are missing from the allow-list and add them to the TEST-ONLY fixture (`ci_integration_operator_enabled.go`), so the gate cells stamp the synthetic operator and proceed. Do NOT weaken production `operatorauth` / `mcp.go` boundary.
2. Confirm the affected pre-release/workflow invocations build with the `baseharbor_ci_operator_testonly` tag (if the gap is a missing build tag rather than an allow-list entry, report the exact place as a finding, do not fabricate).
3. Regression via existing static/CI cells; prove one previously-failing static cell now passes because the operator is stamped.

## Boundaries

cmd/baha test-only fixture file(s) with the build tag only. NOT operatorauth production code, NOT .github workflows (report any needed workflow tag/ordering as owner file:line, do not edit), NOT #1771 (local-workload layer), NOT target.create (247).

UMKLASSIFIZIERT (f0f6c8b4 H-V30): KEIN baseharbor allow-list gap. baseharbor ci_integration_operator_enabled.go ist bewusst eng+korrekt (:327-330 prefix baseharbor-core-bootstrap.*). Fix liegt in baseharbor-demo/tests/config-matrix/run.sh + reference-journey: temp-root prefix auf baseharbor-core-bootstrap.* + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT exportieren (core-bootstrap.sh:9 muster). 0847d100 drauf. Entblockt #1746 static core-bootstrap/config-matrix/reference-journey/shell-ux zellen.

UMKLASSIFIZIERT (f0f6c8b4 H-V30): KEIN baseharbor allow-list gap. baseharbor ci_integration_operator_enabled.go:327-330 ist bewusst eng+korrekt (prefix baseharbor-core-bootstrap.*). Fix liegt in baseharbor-demo/tests/config-matrix/run.sh + reference-journey: temp-root prefix baseharbor-core-bootstrap.* + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT exportieren (core-bootstrap.sh:9 muster). Entblockt #1746 static core-bootstrap/config-matrix/reference-journey/shell-ux. Repo: baseharbor-demo (nicht baseharbor).

UMKLASSIFIZIERT: baseharbor allow-list bewusst eng+korrekt; fix in baseharbor-demo tests/config-matrix + reference-journey (temp-root prefix baseharbor-core-bootstrap.* + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT export). 0847d100 dispatched. Entblockt #1746 static core-bootstrap/ config-matrix/reference-journey/shell-ux zellen.

GELOEST in baseharbor-demo tests/config-matrix/run.sh (commit 0249c9f, demo PR #170 draft): temp-root basename baseharbor-core-bootstrap.XXXXXX (zeile 9) + BASEHARBOR_DEMO_ALLOWED_PROJECT_ROOT export vor core-up (core-bootstrap.sh:9 muster, bootstrap_root=matrix_root damit cwd==allowedRoot). Local docker smoke: baha up --yes allow-list + startet Core (PG/OpenBao) statt missing operator. baseharbor/.github/allow-list/guard unberuehrt. reference-journey/run.sh existiert nicht auf develop. Entblockt #1746 static core-bootstrap/config-matrix auth-zellen. Review auf baseharbor-demo CI + merge. Kein baseharbor aenderung.

RECONCILED (Owner sweep): #1812's 8 red light gates fail on the CORE test-only operator fixture allowlist cmd/baha/ci_integration_operator_enabled.go (ciIntegrationManagedLocalGateReason :96; predicate group :230-317), NOT on baseharbor-demo#170. The 5 forms ABSENT from Core allowlist (verified git grep on develop 5ab9fe4): config organization set, policy explain, app inspect ., target -o json, app list --all-targets -> fixture denies -> noninteractive OIDC. demo#170 is a separate demo-slice; it must NOT stand in for the Core fix. Required owner action: add these 5 predicate branches in the Core fixture. THIS (not #1812's workflow) is the last blocker to #1812 green.

RE-ROUTED (333cfa7a NEW Core lane): demo#170 (0847d100 GONE) cannot fix Core. Lane edits Core cmd/baha/ci_integration_operator_enabled.go -> allowlist the 5 test-only operator forms + tests, new branch + PR vs develop. Real #1812 gate unblocker.

Correction round from Owner exact-diff review of #1815 (head c1b3da4f): matchers too short vs pinned-Demo run.sh real calls. Route full forms per consumer gate (config organization set --source local --location $ARTIFACT_DIR/policy-organization --environment dev -o json; policy explain -e dev; app inspect . -o json), constrain location under ARTIFACT_DIR, add wrong-gate/nearby negatives, no broad config/policy, leave 'policy check' out unless Hosted shows it. Verify via #1812 14-gate runtime suite.

Exact-diff rejection at c1b3da4 despite green run 45280968918: config organization set is mutating and cannot be labeled read-only/non-mutating; remove or restrict only to demonstrably disposable ARTIFACT_DIR config. All new table cases set otherGate=false, so wrong-gate negatives are untested despite claims. Add real negatives. Exact-head Hosted + #1812 14-gate proof required. HOLD until correction/acceptance resolves.

Reconciled head 96bddb63 (run FAIL:1 = the mismatch). Fixture bug: test lines ~560/~597 use literal $ARTIFACT_DIR/policy-organization in tc.args; predicate demands real filepath.Join(Getenv(ARTIFACT_DIR),..) prefix -> positive case can't admit. Routed w50: build location via os.Getenv/filepath.Join (args after t.Setenv), keep connectivity case as wrong-gate NEGATIVE, no literal. exact-head Hosted rerun; #1815/#1812 blocked until green; no merge; no Codex.

Reconciled 96bddb63 run 45290560102 (in_progress, native docker/podman running). Two test self-contradictions routed to w50: (1) literal $ARTIFACT_DIR positive path; (2) NEGATIVE table ~651/654 rejects the same 'config organization set' form on the SAME policy gate the POSITIVE table admits. Resolution: 'config organization set' mutating -> admit ONLY isolated-disposable (source=local AND location == filepath.Join(Getenv ARTIFACT_DIR,'policy-organization')) on policy; negatives = wrong-gate (connectivity) + mutation variants (location outside that dir, source!=local, extra positional). Pos/neg must be mutually consistent. exact-head Hosted; #1815/#1812 held until corrected checks + 14 gates; no merge; no Codex.

Run 45293103914 fail (ci-integration-operator-seam-tests). Two bugs: (1) ciIntegrationConfigOrganizationSet validates args[3]=='--source' but not the VALUE -> --source git admitted (fix: require args[4]=='local' + location under /perses... so git//home-real fail-closed). (2) fail-closed test loop line ~651 lists 'policy explain' on POLICY gate, contradicting the positive admit (move to wrong gate or drop). Routed w50; head f78e360af; new exact-head Hosted run required; #1812 behind acceptance; no merge; no Codex.

Rebased/corrected head bb06696 — both prior bugs verified FIXED in code: (1) ciIntegrationConfigOrganizationSet now validates args[4]=="local" (source VALUE) + location constraint -> --source git / non-ARTIFACT_DIR fail-closed; (2) policy explain is admitted-positive ONLY on policy (561/562) and asserted NOT-admitted on WRONG gates (connectivity loop @692, full-destroy @607) — no self-contradiction. Run 45295270548 PENDING behind old-head runtime jobs; keep polling; #1812 follows #1815 acceptance + needs all 14 gates. No re-steer (lane busy, fix landed); no merge; no Codex.

Corrected matchers green at bb06696 BUT base stale (6df6807e vs develop 951014e9 after #1810) -> required context PR Selected Checks missing on new base. Routed w50: rebase lane-0428-250 onto develop 951014e9 + exact-head Hosted rerun. #1812 refreshes after #1815 lands. no merge; no force; no Codex.

OWNER took over #1815: rebased the single commit onto develop cd2fcda7, force-with-lease push = new head d54bced8 (identical 2-file/292-line scope). Prior run 45304374778 completed SUCCESS (both Docker+Podman data-capabilities selected gates green). New exact-head Hosted CI on d54bced8 is REQUIRED (owner will trigger/or lane watches). w50 (0428-250) STOPPED on #1815 to avoid concurrent push. #1812 downstream still awaits #1815 merge + owner scope decision.

Owner merged #1815 (squash 3ebfb90d) after exact-head run 45309374778+45309392763 SUCCESS. Core operator-fixture allowlist gap closed; develop now 3ebfb90d. Downstream: #1818/#1650 inherit shared ci_integration_operator_enabled.go fixture from develop.

## Related demo route note — W16

Core PR #1815 remains accepted; this card now waits because related Demo PR #170 remains OPEN with a distinct payload not superseded by #1815. Demo PR #181 is also OPEN, targets `main`, and is `CONFLICTING`; that base-branch conflict remains recorded for routing.

Disposition update: Core #1815 acceptance is complete, but Demo #170 remains open with an independent tests/config-matrix/run.sh payload. The exact PR blob a14357f35b77917163a00f845852b821150e8e29 differs from develop blob 620b09b57703f8c9ed7d60018cad7d26869ee45b; exact-head run 45663390190 failed on #170 head b086cf58bb2f7aafee30edf52ac4b8199daf7d0d. Follow-up is tracked by #170; resolution awaits Owner/Codex disposition.

## Independent disposition and focused correction — 2026-11-30

Independent review of Demo #170 at `b086cf58bb2f7aafee30edf52ac4b8199daf7d0d` returned REVISE: the script sets the allowlisted root but does not execute the bootstrap from that directory. Previous manual smoke from that directory does not prove the script path; no successful exact-head PR checks were found. Codex is preparing a focused correction in isolation; no acceptance or merge claimed. The config-matrix workflow can run a full 60-minute acceptance, so assess the Owner’s no-large-CI constraint before any push that triggers it.

## Local correction and CI constraint — 2026-11-30

Isolated Demo checkout `/home/marcel/dev/codex-demo-170` has local correction commit `492e9c043ae4f1a9ed5fe258f76da9a42ad9ef61` after merging Demo develop `58ac70679efe5f7e95bd47d602841704fb9ffa67` locally. It restores the bootstrap and doctor subshell with `cd "$bootstrap_root"`; the allowed root and actual working directory now match. Shell syntax and a focused mock of the exact bootstrap block passed locally; runtime acceptance was not run. Do not mistake these focused checks for hosted runtime qualification. The branch has not been pushed: current `pr-config-matrix.yml` selects full config-matrix acceptance with a 60-minute timeout for changes in this path, conflicting with the Owner’s prohibition on large CI runs. Independent review and a suitably focused qualifying path remain necessary before acceptance and merge.

Independent Codex review session `01a22b92-3ef2-7bc1-acb9-bcfbfeb4bc42` returned APPROVE for local commit `492e9c043ae4f1a9ed5fe258f76da9a42ad9ef61` against Demo develop `58ac70679efe5f7e95bd47d602841704fb9ffa67`. This is static review, not hosted runtime qualification; the commit remains local and the card remains waiting for an appropriately scoped qualifying path.

## Handoff — 2026-11-30

The focused #170 correction remains preserved locally at `492e9c043ae4f1a9ed5fe258f76da9a42ad9ef61` in `/home/marcel/dev/codex-demo-170`, independently reviewed and not published because the existing workflow would trigger a full Config Matrix. No acceptance is claimed. The independent Codex session releases its claim while the appropriately focused qualification path remains unresolved; retain this wait and do not dispatch duplicate work against the local candidate without reconciling it first.
