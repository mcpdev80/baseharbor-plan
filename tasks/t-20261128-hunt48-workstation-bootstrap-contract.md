---
id: t-20261128-hunt48-workstation-bootstrap-contract
card_number: "0428-341"
card_short_title: "workstation bootstrap route"
type: task
areas: []
release: v0.4.28
version: ""
parent: ""
owner: w452-0428-341-entable
kanban_status: closed
kanban_lane: closed
kanban_summary: Document the existing POST /api/v1/workstations/bootstrap operator API as a discrete contract in English and German.
kanban_title: 0428-341 · workstation bootstrap route
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: [mcpdev80/baseharbor#1913]
sources: []
blocker: ""
wait_reason: ""
resolution: accepted
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46383211059 (SUCCESS", "https://github.com/mcpdev80/baseharbor/actions/runs/46390216307", "https://github.com/mcpdev80/baseharbor/actions/runs/46396789746", "https://github.com/mcpdev80/baseharbor/actions/runs/46398462951", "https://github.com/mcpdev80/baseharbor/actions/runs/46423107106", "https://github.com/mcpdev80/baseharbor/actions/runs/46423392848", "https://github.com/mcpdev80/baseharbor/actions/runs/46445148665", "https://github.com/mcpdev80/baseharbor/actions/runs/46454297829", "https://github.com/mcpdev80/baseharbor/actions/runs/46461611258", "https://github.com/mcpdev80/baseharbor/actions/runs/46468385841", "https://github.com/mcpdev80/baseharbor/commit/ae06609ea61f176ac999e61dfb1023c2c4977482"]
---

- [x] t-20261128-hunt48-workstation-bootstrap-contract · 0428 hunt H-V48: workstation bootstrap endpoint registered but undocumented as a discrete contract #task #release/v0-4-28 #status/closed #view/closed #board/planned #kind/task
    <!-- generated:card -->
    **Owner:** w452-0428-341-entable  
    **PR:** [baseharbor#1913](https://github.com/mcpdev80/baseharbor/pull/1913)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46383211059 (SUCCESS), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46390216307), [proof 3](https://github.com/mcpdev80/baseharbor/actions/runs/46396789746), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46398462951), [proof 5](https://github.com/mcpdev80/baseharbor/actions/runs/46423107106), [proof 6](https://github.com/mcpdev80/baseharbor/actions/runs/46423392848), [proof 7](https://github.com/mcpdev80/baseharbor/actions/runs/46445148665), [proof 8](https://github.com/mcpdev80/baseharbor/actions/runs/46454297829), [proof 9](https://github.com/mcpdev80/baseharbor/actions/runs/46461611258), [proof 10](https://github.com/mcpdev80/baseharbor/actions/runs/46468385841), [proof 11](https://github.com/mcpdev80/baseharbor/commit/ae06609ea61f176ac999e61dfb1023c2c4977482)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** accepted  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** w452-0428-341-entable  
**Priority:** not set  
**PRs:** [baseharbor#1913](https://github.com/mcpdev80/baseharbor/pull/1913)  
**Source:** 
<!-- /generated:links -->


## Goal

Document the existing `POST /api/v1/workstations/bootstrap` operator API as a discrete contract in English and German.

## Scope

- In scope: `docs/how-to/operator-api.md` and `docs/de/how-to/operator-api.md` only.
- Describe the endpoint, enablement condition, authenticated operator boundary, JSON fields, response, status/error behavior, and credential lifetime from the existing implementation.
- State that `installation_id` is not a tenant selector; tenant and scope come from authenticated context. The one-use bootstrap grant expires after 30 seconds. The response contains short-lived bootstrap credentials, not a device certificate or private key.
- Do not change endpoint behavior, authentication, authorization, OpenAPI, product code, or `.github/**`.

## Acceptance

- Both language documents describe the same current contract and security boundary.
- Document request fields `installation_id`, `station`, and `certificate_ttl_seconds`; identify the positive TTL limit as five years.
- Document response fields `bootstrap_id`, `token`, `nonce`, `expires_at`, and `certificate_ttl_seconds`, plus JSON error shape and applicable 400/403/405 responses; distinguish middleware authentication failures.
- Do not claim the endpoint is anonymous or that the response issues a certificate.
- Scope remains documentation-only; no runtime behavior changes.

## Required checks

- Hosted CI: existing strict MkDocs builds for English and German documentation.
- No product test changes or local test execution.

## Dependencies and file ownership

- Owned paths: `docs/how-to/operator-api.md`, `docs/de/how-to/operator-api.md`.
- Dependencies: none; document behavior as implemented in `internal/workstationenrollment/http/production_handler.go` and `internal/workstationenrollment/http/http.go`.

## Handoff

Implementation handoff must link the PR, exact head, and both Hosted documentation build runs and confirm no product or workflow files changed.

## Task

Source review confirmed the endpoint is registered only when `BASEHARBOR_WORKSTATION_ENROLLMENT_ENABLED=true`, behind the operator API TLS/OIDC/tenant/RBAC middleware. The production handler resolves tenant/scope from authenticated context and ignores `installation_id` as an authority selector. Keep this card aligned with code and tests; historical H-V48 intake notes describing anonymous access are stale.

## PO disposition — reported amend/force-push and exact-head run (Handoff 682, 2026-11-30)

Flash reports that w434 disclosed an amend plus force-push on PR #1913. Force-push is prohibited. Current remote state is verified and preserved: PR #1913 is OPEN on `lane-0428-341-wsbootdoc`, base `develop` at `939dc6a9c3e49a0530309facbd9360aff9e22ea1`, head `e654dcb18c65208b8531f947910ccacc3571cc6f`; `ls-remote` agrees. Current commit parent is `86ffa424fb7b423d61c21ca264a73f1236e7ec5c`. Changed paths are the EN/DE operator docs and `evidence/0428-341-wsbootdoc.md`.

No further pushes, amend, reset, or cleanup until w434 supplies the prior head, the exact command/reason, whether any prior work was displaced, and preservation evidence. Keep the current branch and PR untouched. Run 46383211059 is still IN_PROGRESS on the exact head; w434 must observe it to terminal and provide SHA -> jobs -> runs. Earlier runs on cancelled or different heads do not qualify. Card remains active only for this run observation and accounting; no acceptance or merge. If correction is needed, use forward commits and preserve both histories.

## PO disposition — terminal evidence and review handoff (2026-11-30)

Run [46383211059](https://github.com/mcpdev80/baseharbor/actions/runs/46383211059) completed SUCCESS on exact PR head `e654dcb18c65208b8531f947910ccacc3571cc6f`; PR #1913 remains OPEN and remote branch `lane-0428-341-wsbootdoc` matches. Flash reports all six required jobs and PR Selected Checks green. Move to `review` for independent Codex review only; this is not acceptance or merge. The disclosed amend/force-push `385624ed6 -> 86ffa424f` remains a process violation for reviewer disposition. Preserve local unpushed evidence commit `1bd8cb84339f601b344a7b2e2a05f340fa2f5f38` (parent `e654dcb18c65208b8531f947910ccacc3571cc6f`); do not push, reset, or clean it.

PO 2026-11-30: exact-head Hosted run 46383211059 completed SUCCESS; PR #1913 remains OPEN and remote head matches e654dcb18c65208b8531f947910ccacc3571cc6f. Six required jobs and PR Selected Checks reported green. Move to review for independent Codex review only; no acceptance or merge. Disclosed amend/force-push 385624ed6 -> 86ffa424f remains a process violation, recorded for reviewer disposition. Preserve unpushed local evidence commit 1bd8cb843 (parent e654dcb18c65208b8531f947910ccacc3571cc6f); do not push, reset, or clean it.

PO after independent Codex review of exact head e654dcb18c65208b8531f947910ccacc3571cc6f: REQUEST-CHANGES. Correct malformed German prose throughout and remove unsupported claims in both EN/DE that station ownership is looked up or foreign station labels are rejected; describe only authenticated-tenant context plus syntactic station validation, matching production_handler.go:384-393 and scope.go:75-80. Continue on existing PR #1913 using forward commits only; no amend/force-push. Update its evidence note with accurate chronology: PR created 08:27:11Z, force-push event 08:32:09Z, so the prior claim that it was not yet PR-bound was inaccurate; no displaced contributor work was found. Preserve unpushed 1bd8cb843 untouched. Run 46383211059 is green on old head only; corrected head requires exact Hosted docs checks and fresh independent review before acceptance. Full verdict: coordinator/evidence/handoff-2026-11-30/0428-341-codex-verdict.md.

Korrektur abgeschlossen: PR #1913 exact head 6feae166c2bef223dd25f840e511bb79140587c3 remote-verifiziert, Vorwaertskette ohne History-Rewrite. Run 46390216307 SUCCESS auf exakt diesem Head. Diff umfasst die drei genehmigten Write-Set-Pfade. Uebergabe in unabhaengige Codex-Nachreview; keine Annahme oder Merge. Kraftpush-Verstoss und korrigierte Chronologie bleiben in der Evidence.

PO disposition after independent review r2 — 2026-11-30: REQUEST-CHANGES at exact head `6feae166c2bef223dd25f840e511bb79140587c3` (full verdict: `coordinator/evidence/handoff-2026-11-30/0428-341-codex-verdict-r2.md`). Correct the six specified German editorial/accuracy points and bind the evidence note to this exact head and Hosted run `46390216307`. Continue only with a forward commit on PR #1913; preserve the unpushed evidence commit and force-push chronology record. Keep the card in review until a correction lane has published its claim and begun work; then transition review→active. No acceptance or merge.

PO Handoff 736: live API now verifies w438 working on the assigned read-only poll and plan checklist; isolated worktree remains clean at PR #1913 head 6feae166c2bef223dd25f840e511bb79140587c3 and --show-origin identity is w438. Active claim published before edit GO. Scope remains six review corrections plus exact-head evidence only.

PO Handoff 754: PR #1913 remote branch and PR head match at 049e5605dfa32cf21da356f986c4ad710bfd72f8; full write-set is only the EN/DE operator docs and evidence/0428-341-wsbootdoc.md. Hosted run 46396789746 succeeded on docs-correction head a41a9abf7a2c11d78c44966ddafba344d5245546; run 46398462951 succeeded on exact final head 049e5605dfa32cf21da356f986c4ad710bfd72f8, including all required documentation and PR Selected Checks. Six r2 corrections and exact-head evidence binding are reported complete; independent r3 Codex review remains pending. Keep at review; no acceptance or merge.

PO disposition after independent Codex review r3 — 2026-11-30: REQUEST-CHANGES at exact live head `049e5605dfa32cf21da356f986c4ad710bfd72f8` (verdict `coordinator/evidence/handoff-2026-11-30/0428-341-codex-verdict-r3.md`). Station-validation claims and r2's PR chronology corrections are resolved. Two focused items remain: complete DE proofreading (including “desseligen”, terminology and grammar), and update `evidence/0428-341-wsbootdoc.md` to explicitly bind final commits `a41a9abf7a2c11d78c44966ddafba344d5245546` / `049e5605dfa32cf21da356f986c4ad710bfd72f8` and Hosted runs `46396789746` / `46398462951`. Continue on PR #1913 with forward commits only; preserve force-push history. Keep in review until correction lane claim and work start are verified, then active; exact-head Hosted checks and independent r4 required. No acceptance or merge.

PO Handoff 766: GO delivered at 10:47:43Z; Flash verifies current API busy for w440-0428-341-r3fix. Lane is working the two r3 corrections (complete DE proofreading and final evidence binding) on PR #1913; its current owner and isolated write-set are verified. Exact-head Hosted checks and independent r4 remain required.

PO Handoff 768: PR #1913 exact head `ba5fa6fbd93a65e78719fa7eb5f225c528d3491b` is confirmed by both GitHub PR metadata and remote branch `lane-0428-341-wsbootdoc`; the changed paths remain the two operator docs and `evidence/0428-341-wsbootdoc.md`. Hosted run [46404357337](https://github.com/mcpdev80/baseharbor/actions/runs/46404357337) is in progress on that exact SHA. Flash reports w440 owns observation through terminal status and will provide its run IDs. Two selected Native onboarding jobs are currently still running; do not cancel an evidence run. No acceptance or r4 until required exact-head checks pass.

PO follow-up Handoff 773: Run [46404357337](https://github.com/mcpdev80/baseharbor/actions/runs/46404357337) is now terminal SUCCESS on exact head `ba5fa6fbd93a65e78719fa7eb5f225c528d3491b`; docs checks, CI executor tests, documentation audit, both selected native onboarding checks, and `PR Selected Checks` pass. GitHub API confirms `PR Selected Checks` is from GitHub Actions app 15368 on this exact SHA. Commission independent r4 on this unchanged head. w440 still must submit its own run observation and complete handoff; no acceptance or merge.

PO Handoff 777: w440 is no longer present as a live Codeman lane; candidate PR #1913 remains OPEN at exact head ba5fa6fbd93a65e78719fa7eb5f225c528d3491b and Hosted run 46404357337 is independently verified terminal SUCCESS, including PR Selected Checks from app 15368. Move to review for independent r4 on that unchanged SHA. The implementing lane still owes its own run observation and complete handoff; no acceptance or merge until that is secured and r4 passes.

PO Handoff 781: Flash verified w440 END_DONE and accepted the lane receipt/release. The two r3 corrections are reported complete on PR #1913 head `ba5fa6fbd93a65e78719fa7eb5f225c528d3491b`; exact-head run `46404357337` is terminal SUCCESS. Independent r4 is now busy in Codex session `346211e8`; keep the card in review pending its SHA-bound verdict. No acceptance or merge.

PO disposition after independent Codex review r4 — 2026-11-30: REQUEST-CHANGES on exact head `ba5fa6fbd93a65e78719fa7eb5f225c528d3491b` (verdict `coordinator/evidence/handoff-2026-11-30/0428-341-codex-verdict-r4.md`). All r3 accuracy, evidence-binding, chronology and commit-scope points are resolved. One blocking DE proofreading finding remains, containing these corrections: resolve the double negative in the authentication sentence, replace three non-idiomatic “schließt fehl” usages as context requires, replace “Vorstellung” in grant presentation context, correct “nicht-authenfizierte”, and reread the entire DE section. Authorize one final narrow forward-only commit to `docs/de/how-to/operator-api.md` on PR #1913. Keep in review until a correction lane claim and work start are verified; then exact-head Hosted docs checks and independent r5 are required. No acceptance or merge.

PO correction after Handoff 787: Flash clarifies the single blocking r4 proofreading finding has four “schließt fehl” occurrences, at the cited lines 243, 263-264 and 294-295. The authorized final pass covers all four along with the double negation, grant-presentation wording and spelling typo; scope and status are unchanged.

PO Handoff 795: the earlier CLAIM_READY idle gap is resolved by a same-card read-only restart. Flash reports the w442 worktree unchanged at exact PR head ba5fa6fbd93a, porcelain clean, with verified worktree Git identity; current live API independently measures w442 busy on the r4 correction mission. Publish active and let Flash deliver GO. Write-set remains only docs/de/how-to/operator-api.md; one forward commit, own exact-head docs run to terminal, then independent r5.

PO Handoff 797: GO has been delivered to w442-0428-341-deproof after verifying active owner on Plan main `5da18a63c`; Flash measures the lane busy working the four r4 subpoints and full DE proofreading within the single authorized document file. Require one forward commit, exact-head Hosted docs checks observed by the worker through terminal status, complete END evidence, then independent r5. No acceptance or merge.

PO Handoff 799: w442 END is verified; PR #1913 is OPEN at exact remote head `2ed97ac7a459b1abba35937e6be415f79c3fa8d1`, parent `ba5fa6fbd93a65e78719fa7eb5f225c528d3491b`, with only `docs/de/how-to/operator-api.md` changed. Worker evidence `coordinator/evidence/handoff-2026-11-30/w442-341-deproof.md` records all r4 corrections, full DE proofreading, and the worker-observed Hosted run [46408846731](https://github.com/mcpdev80/baseharbor/actions/runs/46408846731) terminal SUCCESS on the exact head. Required docs checks pass; GitHub confirms `PR Selected Checks` SUCCESS from app 15368 on that SHA. Move to review for independent r5 already in progress; no acceptance or merge pending its verdict.

PO disposition after independent Codex review r5 — 2026-11-30: REQUEST-CHANGES on exact head `2ed97ac7a459b1abba35937e6be415f79c3fa8d1` (verdict `coordinator/evidence/handoff-2026-11-30/0428-341-codex-verdict-r5.md`). Two blocking items remain: complete DE proofreading (the typo at line 318, grammar at 218-220, redundancy at 222-224, grant-redemption wording at 292-295, and unclear “Scope- oder Grant-Autorisierung” at 316-320); and add the final r4 candidate/run pair `2ed97ac7a459b1abba35937e6be415f79c3fa8d1` / `46408846731` to `evidence/0428-341-wsbootdoc.md`, preserving the accurate historical r3 pair and force-push chronology. Authorize one final forward-only commit on the same PR with exactly `docs/de/how-to/operator-api.md` and `evidence/0428-341-wsbootdoc.md` in scope. Keep `review` until a fresh correction lane claim and work start are verified; then require exact-head Hosted docs checks observed by that lane and independent r6. No acceptance or merge.

PO Handoff 814: the fresh CLAIM_READY and identity witness are verified; Flash independently confirms worktree detached at PR head `2ed97ac7a459b1abba35937e6be415f79c3fa8d1`, porcelain clean, and worktree Git identity belongs to w443. Current API measures w443 busy on the assigned read-only poll. Publish active for w443; Flash may deliver GO after publication. Scope remains exactly the DE document plus evidence file approved in the r5 disposition; one forward commit, own exact-head docs CI to terminal, then r6.

PO Handoff 819: Flash confirms GO was delivered after reading active Plan claim `fe03d904b` and measuring w443 busy. The 8-minute read-only preflight is complete; w443 is now working the two approved files (German doc + evidence) with D1-D5, exact evidence-pair update, forward-only commit, and `coordinator/.tmp` for temporary artifacts. Await worker END and both exact-head run IDs/statuses before commissioning r6; no acceptance or merge.

PO Handoff 821: w443 END accepted; PR #1913 is OPEN at exact head `4904ad2d599055463998f718ba4c084c69c28b47`, remote branch matches, and final exact-head Run `46417823427` succeeded including required Docs checks and PR Selected Checks (App 15368). Move to review for r6 already underway on this exact candidate; no acceptance or merge. Independent Luna check found r5 D1 remains unresolved: the doc and its evidence record use `nicht authenfzierte` rather than the correct `nicht authentifizierte`. Include this in the final correction disposition after the current r6 verdict; the first evidence-only commit `6893835e6` run `46416442749` remains historical, and final evidence pair is `4904ad2d5` / `46417823427`.

PO-Entscheidung nach Übergabe 824 (2026-11-30): REQUEST-CHANGES nach unabhängigem r6-Review auf PR #1913, head 4904ad2d599055463998f718ba4c084c69c28b47. Eine Korrekturlane bündelt: (1) Evidence 0428-341-wsbootdoc.md muss den endgültigen head 4904ad2d599055463998f718ba4c084c69c28b47 dem run 46417823427 zuordnen; (2) falschen Evidence-Zieltext „nicht authenfzierte“ zu „nicht authentifizierte“ berichtigen; (3) DE 222-224 klar ausdrücken, dass der Managed-Core-Start die Aktivierungsvariable setzt, entsprechend EN; (4) DE 316-320 zur Scope- oder Grant-Autorisierung klar und entsprechend EN formulieren. Write-set bleibt docs/de/how-to/operator-api.md und evidence/0428-341-wsbootdoc.md. Nur forward commit; Hosted-Dokumentationsprüfungen auf dem neuen exakten head ausführen und eigenen run bis zum Endstatus beobachten; danach unabhängiges r7-Review. Keine Annahme oder Merge.

PO-Statuswechsel nach Handoff 834 (2026-11-30): Claim und Vermessung vollständig; aktuelle API-Gegenprüfung zeigt Lane w445-0428-341-bundle, Session d4cb3d33 busy. Worktree workers/worktrees/w445-0428-341-bundle ist sauber und detached auf PR-Head 4904ad2d599055463998f718ba4c084c69c28b47; porcelain leer, Git-Identität aus eigenem config.worktree. Write-set docs/de/how-to/operator-api.md und evidence/0428-341-wsbootdoc.md. Flash kann nach Claim-Prüfung GO erteilen. Forward-only, Hosted Docs CI auf neuem exakten Head mit eigener Beobachtung bis terminal, danach unabhängiges r7-Review. Keine Annahme oder Merge.

PO-Disposition nach Handoff 858 (2026-11-30): r6 P1-P4 sind auf PR #1913 Head c5a54b5d0f8aa228ec73d0ce1aad064a82d31d70 mit Vorwärtscommit umgesetzt; PR-Pflichtlauf 46423107106 ist am exakten Head completed/success, einschließlich Docs-Prüfungen und PR Selected Checks. Die zusätzlichen Run 46423392848 wurde per workflow_dispatch auf demselben Head ausgelöst und ist in validate fehlgeschlagen; diese manuelle Ausführung gehört nicht zu den vertraglichen PR-Pflichtchecks. Als nicht blockierenden Diagnosebefund dokumentieren, nicht erneut auslösen; keine Go-Dateien geändert. Karte geht zu unabhängiger r7-Prüfung auf dem exakten Head in review. Keine Annahme oder Merge.

PO-Entscheidung nach r7 (Handoff 860, 2026-11-30): REQUEST-CHANGES auf PR #1913 Head c5a54b5d0f8aa228ec73d0ce1aad064a82d31d70. Korrigieren: Evidence-Ergebnis auf die korrekte Form „nicht authentifizierte“ setzen; DE Scope-Fehlerfälle als fehlgeschlagene Scope-Auflösung oder Grant-Erstellung beschreiben; redundante Einleitung vor der Managed-Core-Aussage entfernen; „Persistence der Instanz“ im DE-Text korrigieren; vollständige DE-Durchsicht. PR-Pflicht-Run 46423107106 ist SUCCESS auf dem exakten r7-Head; r7-Paarung c5a54b5d0f/46423107106 in der Evidence-Datei als vorherigen Review-Run aufnehmen und die r3/r5/r6-Paare sowie Chronologie erhalten. Kein selbstbindender Beleg-Commit nach dem nächsten finalen Run: dessen exakter Head/Run wird im Plan und im r8-Verdict SHA-genau festgehalten. Scope bleibt DE-Dokument und Evidence. Danach erforderliche Hosted Checks auf neuem exaktem Head und unabhängiges r8-Review. Keine Annahme oder Merge.

PO-Ergänzung nach Handoff 868 (2026-11-30): w448s CLAIM_READY v2 belegt einen sauberen eigenen Worktree, aber HEAD ist detached und kein Branch für PR #1913 ist genannt. Das genügt nicht für einen normalen Folgecommit auf dem bestehenden PR. Kein Active-Status/GO und keine Edits, bis Flash Branch-Bindung auf lane-0428-341-wsbootdoc, exakten Remote-Head c5a54b5d0f8aa228ec73d0ce1aad064a82d31d70, sauberen Status und w448-Identität erneut vollständig belegt. Korrekturlane bleibt im exakt zwei Dateien umfassenden Write-Set.

Luna-Entscheidung 2026-11-30 zu CLAIM_READY w448: Live-API busy, aber lane-0428-341-wsbootdoc ist im geteilten Haupt-Checkout ausgecheckt; dieser Checkout und seine unbekannten Änderungen bleiben unangetastet. Kein aktiver Claim auf detached HEAD. Flash soll w448 im isolierten Worktree einen eindeutigen eigenen Lane-Branch ab exakt c5a54b5d0f8aa228ec73d0ce1aad064a82d31d70 anlegen, dort Claim/sauberen Status erneut belegen und nach publiziertem Claim GO geben; Änderungen nur im bestehenden Karten-Write-Set. Danach normal zum bestehenden PR-Ref pushen.

CLAIM v4 laut Übergabe 897 bestätigt: eigener Branch lane-0428-341-finalr7-w448, Ausgangsstand c5a54b5d0f8a, sauberer Arbeitsbaum und Live-Sitzung busy. Status active. Umfang bleibt docs/de/how-to/operator-api.md und evidence/0428-341-wsbootdoc.md. Nur vorwärtsgerichtete Änderung. Eigener Hosted Docs Run muss bis zum Endstatus beobachtet werden; danach unabhängiges Review r6. Keine Acceptance oder kein Merge.

PR #1913 ist offen auf Remote-Head 05ae5c65ce953c99f080316d5de706fcae691ac0. F1 ist laut Flash-Gegenmessung korrigiert. Pflicht-Run 46445148665: pull_request, completed/success auf exakt diesem SHA. dispatch-Run 46445167094 rot wegen bekannter company-dev-Klasse; pages-deploy rot wegen Environment-Schutzregel. Beides ist in der Akte evidence/handoff-2026-11-30/w448-341-finalr7.md mit Log-Zitat dokumentiert. Lane freigegeben; unabhängige r8-Review steht aus.

Unabhängiges r8 APPROVE von Codex-Session 346211e8 liegt für exakt 05ae5c65ce953c99f080316d5de706fcae691ac0 vor; Base im Review 939dc6a9c3. GitHub meldet PR #1913 BEHIND: aktueller develop a8e96547f1f586d83f08d77a382755cd8dbb7552, PR-Base 939dc6a9c3e49a0530309facbd9360aff9e22ea1. Karte bleibt review bis normaler Vorwärtsabgleich und erforderliche Hosted Docs-Prüfungen am neuen exakten Head abgeschlossen sind. Kein Merge/Accept in dieser Disposition. r8-Verdict: evidence/handoff-2026-11-30/0428-341-codex-verdict-r8.md.

CLAIM 915 laut Flash bestätigt: Worktree workers/worktrees/w450-0428-341-sync, Branch lane-0428-341-sync-w450, HEAD 05ae5c65ce, porcelain leer, effektive Git-Identität aus worktree config = w450; Live-API busy. Sync-Mission ist auf PR #1913 begrenzt: normaler Merge origin/develop, danach erforderliche Hosted Docs checks am neuen exakten Head; bei Skript-/CI-Konflikt STOP+QUESTION. Zusatzbefund: baseharbor/.git/config enthält w448-Identität, während worktree config für die Lane wirksam ist. Keine Änderung an der gemeinsamen Git-Konfiguration; Haupt-Checkout nicht verwenden.

Disposition zu Handoff 929: GitHub bestätigt, dass PR #1913 nur docs/de/how-to/operator-api.md, docs/how-to/operator-api.md und evidence/0428-341-wsbootdoc.md ändert. Die vier gemeldeten Konfliktpfade sind keine PR-Deltas. Autorisiert ist der normale Merge origin/develop mit Übernahme der develop-Versionen genau dieser fremden Konfliktpfade; keine eigene Änderung an diesen Dateien. Danach muss git diff --name-only origin/develop...HEAD exakt die drei freigegebenen Pfade zeigen. Bei Abweichung STOP+QUESTION. Anschließend Hosted Docs checks am neuen exakten SHA, eigener Run bis terminal und frische unabhängige Review, da sich der Kandidat ändert. Kein Accept/Merge.

Sync-Abschluss w450: PR #1913 steht offen auf exakt ec8453424689400b7fbb090bfcc8e1a062fdc566, mergeState CLEAN. GitHub-Diff gegen develop enthält genau docs/de/how-to/operator-api.md, docs/how-to/operator-api.md und evidence/0428-341-wsbootdoc.md; die vier Konfliktpfade sind damit merge-neutral und nicht Teil des PR-Diffs. Run 46454297829: pull_request, completed/success auf exakt diesem Head. Lane released. r9-Review von Codex-Session 346211e8 für denselben SHA ist beauftragt und steht aus. Karte review; kein Accept/Merge.

REQUEST-CHANGES nach neu gefundenem ungelöstem GitHub-Thread r4740845510 auf ec8453424689400b7fbb090bfcc8e1a062fdc566: EN und DE nennen das station-Label „workstation-owned“/„Workstation-eigen“ und das JSON-Beispiel behauptet dasselbe, obwohl der Code nur Syntax gegen Tenant-Scope validiert. Korrektur im bestehenden PR, ausschließlich docs/how-to/operator-api.md und docs/de/how-to/operator-api.md: neutral als angefragtes station-Label formulieren, syntaktische Prüfung ausdrücklich begrenzen und Beispiele/Tabelle entsprechend anpassen. Keine Aussage über bestehende Station oder Eigentumsprüfung. Frühere r9-APPROVE bleibt an ec845 gebunden, ist für diesen neu gefundenen Befund keine Schlussabnahme. Nach Änderung neue Hosted Docs-Prüfungen plus PR Selected Checks am exakten Head, eigener Run bis terminal, frisches unabhängiges Review und Thread-Auflösung erst nach verifizierter Korrektur. Karte bleibt review; kein Accept/Merge.

CLAIM_READY 942 bestätigt: Worktree der Lane w451, Branch lane-0428-341-stationlabel-w451, Ausgangs-Head ec84534246, porcelain leer, Identität aus config.worktree = w451. Live-API busy am Poll-Fenster, Worktree unverändert; kein zweiter Start. Active publiziert. Auftrag bleibt ausschließlich docs/how-to/operator-api.md und docs/de/how-to/operator-api.md: neutrales angefragtes station-Label, Syntaxprüfung gegen Tenant-Scope, keine Eigentumsbehauptung; EN/DE und JSON-Beispiel angleichen. Review-Thread bleibt bis unabhängiger Bestätigung ungelöst. Danach Hosted Docs + PR Selected Checks am exakten neuen Head, eigener Run bis terminal und frisches unabhängiges Review.

END 949 geprüft: PR #1913 offen auf exakt 4ed5e05b494bbb7e611945708eb2fd94e090aecb; Änderungsdiff von ec84534246 umfasst nur docs/how-to/operator-api.md und docs/de/how-to/operator-api.md (+10/-8). EN/DE und JSON-Beispiel verwenden jetzt ein neutrales angefragtes station-Label und begrenzen die Aussage auf Syntaxvalidierung; keine Eigentumsprüfung wird behauptet. Run 46461611258: completed/success auf exakt diesem Head; mkdocs-en-strict, mkdocs-de-strict und PR Selected Checks sind erfolgreich, letzterer von app 15368. GitHub-Thread r4740845510 ist weiterhin offen. r10-Review für diesen SHA läuft; Karte review, keine Acceptance oder Merge.

r10 REQUEST-CHANGES für exakt 4ed5e05b494bbb7e611945708eb2fd94e090aecb ist bestätigt. Einzige verbleibende Lücke: docs/how-to/operator-api.md:257 schließt ein passendes station-Label aus, aber nicht ausdrücklich eine passende Installation; die parallele DE-Zeile docs/de/how-to/operator-api.md:261 schließt beides aus. Autorisiert ist nur die Ergänzung der EN-Feldtabellenzeile um dieselbe Aussage zur Installation. Keine weiteren Dateien oder Inhalte ändern. Danach Hosted Docs checks und PR Selected Checks am neuen exakten Head, eigener Run bis terminal und frisches unabhängiges r11 Review. Thread r4740845510 erst nach Bestätigung durch r11 auflösen; Worker löst ihn nicht. Karte bleibt review bis neuer vollständiger Claim und Arbeitsbeginn.

CLAIM v2 957 bestätigt: eigener isolierter Worktree workers/worktrees/w452-0428-341-entable, Branch lane-0428-341-entable-w452, Ausgangs-Head 4ed5e05b49, porcelain leer, effektive Identität w452; Live-API busy. Write-Set exakt eine Tabellenzeile in docs/how-to/operator-api.md:257. Keine weiteren Dateien oder Inhaltsänderungen; Review-Thread r4740845510 bleibt unangetastet. Nach dem Ein-Zeilen-Folgecommit Hosted Docs checks und PR Selected Checks am exakten neuen Head, eigener Run bis terminal, unabhängiges r11 Review; Thread erst nach Reviewer-Bestätigung auflösen.

END 962 geprüft: PR #1913 offen auf exakt 83611606066c9a11d1a80a211f3ad383c737fdb3; Folge-Diff ist genau eine Zeile in docs/how-to/operator-api.md. Die EN-Tabelle sagt jetzt wie DE, dass weder ein passendes station-Label noch eine Installation bereits bestehen muss oder behauptet wird. Run 46468385841 ist pull_request/completed/success auf diesem SHA; PR Selected Checks erfolgreich von app 15368. Thread r4740845510 ist weiterhin offen. r11-Review am exakten SHA läuft; Karte review, keine Acceptance oder Merge.

r11 APPROVE von Codex-Session 346211e8 bestätigt für exakt 83611606066c9a11d1a80a211f3ad383c737fdb3; r11-Akte evidence/handoff-2026-11-30/0428-341-codex-verdict-r11.md. Review-Thread r4740845510 wurde nach Reviewer-Bestätigung aufgelöst; GitHub meldet keine offenen Threads. PR #1913 ist OPEN/CLEAN am selben Head. Run 46468385841 completed/success, PR Selected Checks von app 15368; EN/DE MkDocs-Prüfungen erfolgreich. Kartenstatus bleibt review bis tatsächlicher Merge verifiziert ist. Nächster Schritt: autorisierter Codex-Merge-Lane prüft vor Ausführung erneut aktuellen Head/Base, Regeln, required checks, Acceptance-Evidence und Threads; merge nur mit expected-head guard und erlaubter squash-Methode. Danach erst Plan-Acceptance.

0428-341 accepted und geschlossen nach verifiziertem Merge von PR #1913. PR state MERGED; reviewed Head 83611606066c9a11d1a80a211f3ad383c737fdb3, Merge-SHA ae06609ea61f176ac999e61dfb1023c2c4977482 entspricht origin/develop. Exakte Checks: Run 46468385841 completed/success, PR Selected Checks von app 15368 sowie beide MkDocs-Prüfungen erfolgreich. Unabhängige r11-APPROVE am reviewed Head; Review-Thread r4740845510 resolved. Merge-Lane-Dossier: coordinator/evidence/handoff-2026-11-30/1913-merge.md.
