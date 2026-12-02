---
id: t-20261125-hunt45-cli-unknown-command-hardening
card_number: 0428-325
card_short_title: unknown-command exit-2
type: bug
areas: []
release: v0.4.28
version: ""
parent: ""
owner: codeman-49f635a1
kanban_status: active
kanban_lane: active
early: true
kanban_summary: "Guarantee unknown-command handling and share hint construction in the CLI layer: baha <garbage> must fail with exit 2 plus a…"
kanban_title: 0428-325 · unknown-command exit-2
priority: ""
depends_on: []
repos: [mcpdev80/baseharbor]
prs: ["mcpdev80/baseharbor#1912"]
active_pr: 1912
head_sha: 510aa808a1499806520ee4c4a1ec0f2546063eb1
sources: []
blocker: ""
wait_reason: ""
resolution: ""
evidence: ["https://github.com/mcpdev80/baseharbor/actions/runs/46432854870", "https://github.com/mcpdev80/baseharbor/actions/runs/46514227784", "https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-325-run-46514227784.md", "https://github.com/mcpdev80/baseharbor/actions/runs/46986324105"]
kanban_scope: [cmd/baha/main.go, cmd/baha/main_test.go, cmd/baha/ux.go, internal/cli/cli.go, internal/cli/cli_test.go, scripts/pr-gate-coverage.json]
kanban_acceptance: ["The exact-head REVISE at b5155cb7f4a98f434801b3a9e744e1765592e8fb is addressed in subsequent PR commits, including executable runnable-parent and shared-distance regressions at d0286e2849bf67d648a9fdf23edfdf0921c4df12. Current PR #1912 head is 510aa808a1499806520ee4c4a1ec0f2546063eb1. Exact-head Hosted run 46986324105 completed SUCCESS: Trusted Plan, PR Selected Checks, all four CLI shards, affected Go, Candidate-added checks, validations, and selected Docker plus rootless Podman data-capabilities gates passed. The PR remains open without an independent review. Its base 59205b274d004dc7c71bd6e114660e9c73440267 is behind current develop 567b072639f163c286646979d092f4fa5bd27777. Its only catalog change is the specifically authorized source.cmd_baha_ux_go row for cmd/baha/ux.go and the Docker/Podman data-capabilities surfaces; the Handoff 862 removal direction was explicitly revoked by the later PO disposition. Preserve the active claim: live OpenCode session ses_49f635a1eae84ca7a530127964598abb remains bound to worktree vn-49f635a1-eae8-4ca7-a530-127964598abb and has running shell jobs. Current PR #1912 vs. develop compare reports 9 ahead / 14 behind from merge-base 59205b274d004dc7c71bd6e114660e9c73440267, zero changed-path overlap, and GitHub mergeable=true. The older semantic-reversion finding used an earlier head/develop pair and is stale for this current comparison. The live claimed worker may normally synchronize current develop into the PR branch; verify the runnable-parent guard and tests remain on the exact resulting head, then require fresh Hosted checks and independent review before acceptance. Do not merge or accept from the old-base green run alone."]
quality_revise_head: b5155cb7f4a98f434801b3a9e744e1765592e8fb
merge_heads: []
codeman_claim: 49f635a1-eae8-4ca7-a530-127964598abb
---

- [ ] t-20261125-hunt45-cli-unknown-command-hardening · CLI: unknown-command exit-2 guarantee and suggestion construction under runnable parents #task #release/v0-4-28 #status/active #view/active #kind/bug
    <!-- generated:card -->
    **Owner:** codeman-49f635a1  
    **PR:** [baseharbor#1912](https://github.com/mcpdev80/baseharbor/pull/1912)  
    **Evidence:** [proof 1](https://github.com/mcpdev80/baseharbor/actions/runs/46432854870), [proof 2](https://github.com/mcpdev80/baseharbor/actions/runs/46514227784), [proof 3](https://github.com/mcpdev80/baseharbor-plan/blob/main/evidence/2026-11-30/0428-325-run-46514227784.md), [proof 4](https://github.com/mcpdev80/baseharbor/actions/runs/46986324105)  
    <!-- /generated:card -->

<!-- generated:links -->
**State:** active  
**Release:** [v0.4.28](../releases/v0.4.28.md)  
**Depends on:** none  
**Owner:** codeman-49f635a1  
**Priority:** not set  
**PRs:** [baseharbor#1912](https://github.com/mcpdev80/baseharbor/pull/1912)  
**Source:** 
<!-- /generated:links -->

## Goal

Guarantee unknown-command handling and share hint construction in the CLI layer: `baha <garbage>` must fail with exit 2 plus a suggestion even when a parent has both children and a Run func, and one helper builds the Did-you-mean/--help hints. Cluster of hunt H-V45 F6 and F9.

## Scope

- In scope: internal/cli/cli.go Execute dispatch (lines 148-165), SuggestClosest vs Command.suggest unification (cli.go:431-471), cmd/baha/ux.go unknownOptionUsage hint sharing, a cli.Execute regression test for unknown subcommands under a runnable parent, and a blank-Hint guard so a trimmed-empty UsageError hint cannot silently vanish at render (cmd/baha/main.go:276).
- Out of scope: product behavior changes beyond the dispatch guard/test; doctor prose style is a note only.

## Acceptance

- Each criterion as a plain bullet.
- A cli-package regression test asserts exit 2 + suggestion text for an unknown subcommand under a runnable parent (or a static assertion that children+Run is rejected at registration) - red if the guard is removed.
- One helper produces the "Did you mean ... / Run --help" hint at all three sites (cli.go unknown command, cli.go unknown flag path, ux.unknownOptionUsage); SuggestClosest and Command.suggest share the distance/ordering logic.
- usageError (or the Execute path) rejects blank hints so a whitespace-only Hint cannot reach the renderer silently.

## Required checks

- **Modified features:** Inventory and adapt all affected existing unit, contract, integration, regression, E2E and native-runtime tests; add missing cases.
- **New features/providers (e.g. Perses Provider Contract):** Implement NEW dedicated positive, negative, authorization, ownership, error-path, compatibility and lifecycle tests wherever relevant. Passing unrelated existing suites is not sufficient.
- **CI integration and mapping are part of implementation:** Register every new/changed test in its package/test inventory and update existing test-to-gate mapping, selectors, relevant `REQUIRED_CLIENT_TESTS`/package equivalent, `scripts/pr-gate-plan.py`, `scripts/release-requirements.json`, and CI workflow paths/triggers where applicable. Coordinate reserved CI files with their owner; no new CI framework.
- **Mapping selection proof:** Verify affected paths select the required tests, unrelated paths do not unnecessarily select them, and the applicable stacked-PR, ready-for-review, develop and release workflows cannot silently bypass them. Unknown coverage broadens selection instead of failing open.
- **Hard acceptance gate:** For every required test provide exact SHA -> test ID -> mapped check/native gate -> trigger -> actual run URL/outcome. Missing test, registration, mapping, selection, trigger or real passing execution BLOCKS acceptance. Docker/rootless Podman each require independent live evidence when applicable; do not rerun unaffected checks needlessly.


- **Test binding (select exactly one):** ☐ normal (auto-discovered) · ☐ contract → add to `REQUIRED_CLIENT_TESTS` or the package equivalent in the same PR · ☐ new check → update `scripts/pr-gate-plan.py` and `scripts/release-requirements.json` in the same PR.
- Name every new or changed test (package, exact test ID, fixture/env and native runtime if applicable). Targeted checks for the changed area; broaden when impact is unknown.
- Record the existing CI validation/check or Docker/Podman native gate that actually executes each test, and which PR paths, develop integration event or release candidate selection triggers it.
- If coverage is absent, implement/register it in the owning CI lane before acceptance; prove positive selection for a relevant change and negative/non-selection for an unrelated change. Missing, skipped or failed mandatory execution is NOT PASS.
- For Docker/Podman tests, prove native Docker and rootless Podman/Quadlet separately where required; unit fakes do not replace live runtime evidence. Cross-repo tests run through existing develop/release acceptance, not a blocking independent PR gate.
- Handoff must identify exact source SHA, test -> CI gate -> trigger -> actual run/outcome, or mark explicit CI coverage debt as blocking. No new CI framework or full automatic PR matrix.

## Dependencies and file ownership

- Owned files or areas: `cmd/baha/main.go`, `cmd/baha/main_test.go`, `cmd/baha/ux.go`, `internal/cli/cli.go`, `internal/cli/cli_test.go`, `scripts/pr-gate-coverage.json`. Integration-only refresh: merge the current develop ref; do not manually edit incoming files or resolve conflicts.
- Shared files: docs/reference/cli.md and docs/reference/errors.md are shared with the sibling H-V45 cards (0428-321/322/323) - coordinate to avoid overlapping rewrites.

## Handoff

- Cast from bug hunt H-V45 (Funde->Karte-Pflicht), intake akte evidence/r28-welle6-2026-11-27/bughunt-hv45-cli-errors/intake-1.md, anchor develop 2a141387dbbaf24f52501a0f66f1abf61cf8fcda (verified live at intake). Unassigned; no branch or PR yet.

## PO disposition — bounded push recovery and local-test deviation — 2026-11-30

For reported candidate `3c3e98d9`, allow one `--no-thin` push after fetching current `origin/develop` and verifying the branch/head are unchanged. No history rewrite, force push, or repeated identical retry. If that push fails, stop and provide the non-secret diagnostics for Owner Queue disposition. The candidate is not currently remotely visible, so no hosted evidence is yet attributed to it. Require exact isolated worktree path/porcelain/identity evidence before review. Record the worker's local `go test` execution as a §4.5 deviation; it does not count toward acceptance. Required Hosted evidence must run on the published exact SHA and include the run IDs and test-to-gate mapping. No acceptance or merge. Full disposition: [h651 push recovery decision](../evidence/r29-welle6-2026-11-30/0428-351-324-coordination/luna-h651-325-push-disposition.md).

## PO disposition — recover from misbound Plan worktree — 2026-11-30

Flash confirmed the failed push came from a Product branch stored as a linked worktree of the planning repository with partial-clone metadata; this is a local worktree setup defect, not a proven GitHub server defect. The one `--no-thin` attempt is spent. w430 may recover the same-card changes into a clean worktree owned by the Product repo from current `origin/develop`, after verifying branch availability, worktree root, effective identity and exact diff. Preserve the broken worktree and transfer changes read-only; reapply only the existing card's five product/test files and hunks, then make one normal push. Do not copy catalog, workflow or unrelated changes. If the Product-repo push fails, stop and report non-secret diagnostics; no repeat or force push. Hosted CI on the published exact SHA remains mandatory; local tests are a recorded deviation, not evidence. Full disposition: [656/657 receipt](../evidence/r29-welle6-2026-11-30/0428-325-324-355-disposition.md).

PO-Entscheidung nach Übergabe 824 (2026-11-30): Der Catalog-Eintrag scripts/pr-gate-coverage.json für source.cmd.baha.ux.go liegt außerhalb des Karten-Scopes und widerspricht der früheren PO-Vorgabe, keine Catalog-Änderungen aus dieser Karte zu übernehmen. REQUEST-CHANGES: w430 entfernt ausschließlich diese eigene Zeile aus PR #1912 per normalem Folgecommit; Produkt- und Testumfang der Karte bleibt erhalten. Danach Hosted CI auf exaktem neuem head, eigenen run bis Endstatus beobachten und unabhängiges Review. Keine Annahme oder Merge.

PO-Entscheidung nach Handoff 840 (2026-11-30): Die widersprüchlichen Nachweise 831/832 wurden ersetzt durch konsistente CLAIM_READY v3 / Event 836: Session 774270a7, eigener sauberer Worktree workers/worktrees/w446-0428-325-catrow auf exaktem PR-Head f64b90ea7957b15cbf8667f778e350ece4a45e42, porcelain leer, Git-Identität aus eigenem config.worktree w446. Der fremde w430-Worktree ist laut Flash unverändert. Zuweisung im Plan auf w446 aktualisiert. Lane ist laut aktuellem API-Abgleich idle nach STOP; Karte bleibt review bis ein sicherer Arbeitsbeginn verifiziert ist. Nur die benannte Katalogzeile löschen; keine weiteren Änderungen. Danach Hosted CI auf exaktem Head ausführen, eigener run ist bis terminal zu beobachten, danach unabhängiges Review. Keine Annahme oder Merge.

PO-Ergänzung nach Handoff 840 (2026-11-30): CLAIM_READY v3 weist den w446-Worktree als detached HEAD aus, ohne Branch. Das erfüllt noch nicht die Pflicht eines isolierten Branch/Worktree je Karte. Kein GO und kein Active-Status, bis Flash bestätigt, dass w446 im eigenen Worktree auf dem für PR #1912 vorgesehenen Branch arbeitet, HEAD dem PR entspricht und Worktree/Identität weiter konsistent und sauber sind.

PO-Statuswechsel nach Handoff 850 (2026-11-30): Branch-Bindung v4 geprüft. Live-API zeigt w446 busy; Worktree workers/worktrees/w446-0428-325-catrow auf lane-0428-325-cliunknown, HEAD f64b90ea7957b15cbf8667f778e350ece4a45e42 stimmt mit PR #1912 und origin-Branch überein; porcelain leer, Git-Identität aus eigenem config.worktree. Flash bestätigt die frühere lokale Commit-Differenz als inhaltlich bereits remote vorhanden; fremder w430-Worktree unverändert. Nur source.cmd.baha.ux.go aus scripts/pr-gate-coverage.json entfernen, normaler Folgecommit; bei Trusted-Plan-Rot wegen unkatalogisiertem ux.go STOP+QUESTION, kein Katalog-Nachbau. Danach eigener Hosted-CI-Run am exakten Head bis terminal und unabhängiges Review. Keine Annahme oder Merge.

PO-Neubewertung nach Handoff 862 (2026-11-30): REQUEST-CHANGES auf PR #1912 Head 4af194926ba53c41ac25e7bd03af296c6a7684f1. Die frühere Anweisung, den Catalog-Eintrag für cmd/baha/ux.go zu entfernen, ist hiermit aufgehoben: cmd/baha/ux.go gehört zum Scope dieser Karte und die Acceptance verlangt korrektes CI-Routing. Run 46426481789 belegt, dass der Trusted-Plan-Gate nach der Entfernung rot ist und explizit source.cmd_baha_ux_go, path cmd/baha/ux.go sowie Docker/Podman data.capabilities verlangt. Der entfernte Legacy-Eintrag source.cmd.baha.ux.go wurde unter dieser ID nicht erkannt. Autorisiert ist genau ein korrekt formulierter, diagnostik-konsistenter Eintrag für diesen Scope-Pfad; keine weitere Catalog-Änderung, kein Workflow-/Produkt-Delta. Der Pflichtlauf und PR Selected Checks müssen nach einem normalen Folgecommit am exakten neuen Head erfolgreich sein; eigene Run-Beobachtung bis terminal und unabhängiges Review. Keine Annahme oder Merge.

Luna-Disposition 2026-11-30: CLAIM_READY w447 war technisch branch-bound und sauber, die Live-API zeigt die Session inzwischen idle. Kein active/GO; Flash soll den Handoff und Fortschritt sichern, Lane freigeben und nach regulärem Claim-Ablauf neu besetzen. Write-Set bleibt ausschließlich scripts/test_pr_gate_plan.py und scripts/pr-gate-plan.py; scripts/pr-gate-coverage.json bleibt für 0428-325 reserviert.

Luna-Entscheidung 2026-11-30 zu #1912/w449: Live-API zeigt w449 idle, daher kein active/GO trotz des berichteten Claim-Inhalts. Zudem Branch lane-0428-325-cliunknown ist noch im erhaltenen w446-Worktree gebunden; diesen nicht verändern. Flash soll Fortschritt sichern und w449 freigeben; für Fortsetzung frischen isolierten Lane-Branch auf exaktem Remote-Head binden, Claim erneut live verifizieren und nur die eine autorisierte Zeile source.cmd_baha_ux_go (cmd/baha/ux.go, Docker/Podman data.capabilities) bearbeiten. Hosted Pflichtchecks am neuen Head.

Claim 876 bestätigt erneut durch Flash: Live-API busy; Branch/Stand 4af194926b und sauberes Write-Set bestätigt. Autorisiert ist ausschließlich die einzelne Zeile source.cmd_baha_ux_go für cmd/baha/ux.go mit Docker/Podman data.capabilities; PR-Branch wird aus dem erhaltenen w446-Worktree nicht verändert. Exakter neuer Kandidaten-Head benötigt Hosted Pflichtchecks.

Kandidat c1433ca2d8 auf lane-0428-325-cliunknown: ausschließlich der autorisierte Eintrag source.cmd_baha_ux_go für cmd/baha/ux.go mit docker+podman data.capabilities. Flash verifiziert Run 46432854870 als completed/success mit 43 terminalen Jobs und 0 Fehlern; Trusted Plan, PR Selected Checks sowie Selected Runtime docker/podman grün am exakten Head. Evidence: evidence/handoff-2026-11-30/w449-325-catalogfix.md. Lane released; unabhängige Prüfung und PO-Acceptance bleiben offen.

## Luna-Disposition nach 0428-363 — 2026-11-30

Gegenmessung aktueller GitHub Compare: Head `c1433ca2d8639480bbbd8792d0e112df6c2016f2`, develop `59205b274d004dc7c71bd6e114660e9c73440267`, Merge-Base `939dc6a9c3e49a0530309facbd9360aff9e22ea1`, 6 ahead / 34 behind und 0 Pfadüberlappung. Die sechs Konflikte im alten w458-Bericht beruhten auf einem veralteten Merge-Base und sind überholt. Run 46432854870 war erfolgreich am selben Head, aber mit Base `00093abcedbbf7bb5992256bccfe9732d9ecf83f`, also nicht auf aktuellem develop. Autorisiert ist der normale `git merge origin/develop` im isolierten frischen Worktree, kein manueller Edit; bei einem tatsächlich auftretenden Konflikt STOP. Danach normaler Push und vorgeschriebene Hosted-Checks auf dem exakten neuen Head bis terminal. Kein Merge/Acceptance.


## Luna-Neubewertung nach w459 Merge-Stop — 2026-11-30

Der Merge wurde sauber abgebrochen, PR-Remote bleibt auf `c1433ca2d8639480bbbd8792d0e112df6c2016f2`, Worktree-Porcelain ist leer. Verifiziert: w459-Worktree ist shallow und meldet lokalen Merge-Base `6944e8761af6f07b801f55e39bb9a5409226c10b`; GitHub Compare API am aktuellen `develop` `59205b274d004dc7c71bd6e114660e9c73440267` meldet den vollständigen Merge-Base `939dc6a9c3e49a0530309facbd9360aff9e22ea1`, 6/34 und null Pfadüberlappung. Damit sind die sechs lokalen Konflikte kein ausreichender Beleg für reale Konflikte; sie stammen aus der shallow History.

Nächster Versuch nach frischem Claim: in isolierter Lane vollständige History holen (`git fetch --unshallow origin` oder äquivalent), Merge-Base gegen GitHub Compare prüfen, Pfadüberlappung erneut verifizieren und erst dann einmal normal `git merge origin/develop`. Bei echten Konflikten nach vollständiger History: abort + STOP, keine eigenmächtige Lösung. Bei cleanem Merge: normaler Push und vorgeschriebene Hosted Checks am exakten neuen Head bis terminal. Kein Force/Cherry-Pick/CI-Bypass/Acceptance/Merge.


## Luna-Korrektur nach 1077 — Claim v2 ausstehend

Der w463-Claim auf Plan-Commit `50678dd96` ist wegen der veralteten Konfliktauflösungs-Mission zurückgezogen. Flash hat GO widerrufen und HALT mit korrigierter Mission zugestellt; es gab keine Merge-Auflösung oder Remote-Änderung. Karte bleibt planned/ready ohne Owner bis zu einem frischen CLAIM_READY v2, der die vollständige History, den Merge-Base-Vergleich `939dc6a9` und den konfliktfreien-only Ablauf bestätigt. Danach neue aktive Publikation und GO.


## Luna handoff disposition — PR #1912, 2026-11-30

Flash verified the exact current head `b5155cb7f4a98f434801b3a9e744e1765592e8fb` and terminal Hosted run 46514227784 success, including `PR Selected Checks`, both affected Docker/Podman data-capabilities jobs, and all four CLI shards. The prior Podman ORAS download failure cleared on the successful same-head rerun. PR #1912 remains open and has no GitHub reviews. Move to `review`; do not accept or merge until independent review is complete. Evidence: [run receipt](../evidence/2026-11-30/0428-325-run-46514227784.md).


## Luna-Disposition nach 0428-365 — 2026-12-01

0428-365 bestätigt, dass PR #1912 Head `b5155cb7f4a98f434801b3a9e744e1765592e8fb` keinen Git-Merge-Konflikt mit develop `96f18baafd6cf25705a6c6c13324ca5de06324a9` hat, aber ein normaler `git merge origin/develop` den gewünschten runnable-parent-Guard und zugehörige Tests semantisch entfernen würde. Karte 0428-325 auf `wait`, bis ein gezielter Integrationspfad den Guard erhält und die Gegenrichtung gegen aktuellen develop prüft. Kein automatischer Merge, keine CI-Auslösung und keine Abnahme aus dieser Diagnose. Evidence: [0428-365 Diagnose](../evidence/2026-12-01/0428-365-pr1912-refresh.md).


## Planning reconciliation — 2026-12-02

PR #1912 is still open at `b5155cb7f4a98f434801b3a9e744e1765592e8fb`, based on `59205b274d004dc7c71bd6e114660e9c73440267`; the latest verified develop is `df7b974c0a3c4dc67d7595465f27bc710509acb8`. Run 46514227784 is historical exact-head success, and no GitHub review is recorded. The prior Codeman claim is not active; keep the existing PR branch/worktree and resume as Ready with a semantic integration that retains the runnable-parent guard.

## Planning reconciliation — 2026-12-03

- GitHub PR #1912 remains open at head `510aa808a1499806520ee4c4a1ec0f2546063eb1`, based on `59205b274d004dc7c71bd6e114660e9c73440267`; live `develop` is now `567b072639f163c286646979d092f4fa5bd27777`.
- Hosted run [46986324105](https://github.com/mcpdev80/baseharbor/actions/runs/46986324105) completed SUCCESS on that exact head. Trusted Plan, all four CLI shards, affected Go, Candidate-added checks, required validation jobs, selected Docker and rootless Podman data-capabilities gates, and PR Selected Checks passed. This proves qualification against that run's base only; the PR is behind current develop and needs the approved semantic integration route plus new exact-head checks.
- The PR catalog diff contains only `source.cmd_baha_ux_go` for `cmd/baha/ux.go`, with Docker and Podman data-capabilities surfaces. This entry is authorized by the later PO disposition after Handoff 862; the earlier instruction to remove it was revoked.
- Read-only Codeman host evidence: OpenCode process for session `ses_49f635a1eae84ca7a530127964598abb` is live in worktree `vn-49f635a1-eae8-4ca7-a530-127964598abb`; session DB reports recent activity and running shell jobs. Preserve the active claim. No independent review submission is recorded on GitHub.
- No product PR was changed or merged by this Planning reconciliation.

## Develop synchronization refresh — 2026-12-03

The current GitHub Compare API reports PR head `510aa808a1499806520ee4c4a1ec0f2546063eb1` 9 ahead / 14 behind develop `567b072639f163c286646979d092f4fa5bd27777`, merge-base `59205b274d004dc7c71bd6e114660e9c73440267`, and zero overlap between PR-changed and develop-changed paths. PR state is BEHIND / mergeable. The prior semantic-reversion note applied to an earlier head/develop pair; it is not supported by this current changed-path comparison. Normal synchronization into the existing PR branch is the next action, followed by guard/test preservation verification, fresh exact-head Hosted checks, and independent review.
