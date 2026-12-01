# PR #1925 — CODEX-MERGE-Ergebnis

**Ergebnis: APPROVED+MERGED**

Der unabhängige Codex-r1-APPROVE bleibt für den unveränderten Kandidaten gültig. Merge erfolgte normal mit `gh pr merge 1925 --merge --match-head-commit a775ac601a6b98658299af1c7358a5722fc2ef10`; kein `--admin`, kein Force.

## Gate-Nachweise

1. **Zielbranch-Schutz und Reviewpflicht:** `gh api repos/mcpdev80/baseharbor/branches/develop/protection/required_status_checks` und `.../required_pull_request_reviews` antworten beide HTTP 404 („Branch not protected“); klassische Required-Status-/Review-Regeln sind nicht gesetzt. Maßgeblich aktives Ruleset: `gh api repos/mcpdev80/baseharbor/rules/branches/develop` meldet nur `required_status_checks`, Kontext `PR Selected Checks`, Integration `15368`; kein `pull_request`-Review-Rule. Ruleset `23754541` „develop - integration branch“ ist `disabled`. `baseharbor/docs/DEVELOPMENT_GUIDELINES.md:140-146` legt `develop` als Integrationsbranch fest, benennt Maintainer und Reviewgrenze; `baseharbor/AGENTS.md:75-83` verlangt Live-Prüfung der erforderlichen Checks. Damit bestand kein verpflichtendes GitHub-Review-Gate; das frühere `reviewDecision=""` blockierte den Merge nicht. Die installierte `gh`-Identität war `mcpdev80`.

2. **Pflichtchecks, Runs, Mergeability:** `gh pr checks 1925 --required` meldete `PR Selected Checks pass`, Job `142354023046` im Run `46561544081`. Check-Run auf dem exakten Head bestätigt `completed/success`, GitHub Actions `app.id=15368`. Run `46561544081` (`pull_request`) und Run `46562987687` (`workflow_dispatch`) waren beide `completed/success`, jeweils mit `headSha=a775ac601a6b98658299af1c7358a5722fc2ef10`. Der workflow_dispatch-PR-Selected-Checks-Schritt war erwartungsgemäß übersprungen; der erforderliche Erfolg stammt vom pull_request-Run. `gh pr view` unmittelbar vor Merge meldete `mergeable=MERGEABLE`, `mergeStateStatus=CLEAN`. Es gab keine offenen Review-Threads.

3. **SHA vor Merge:** `gh pr view 1925 --json headRefOid` = `a775ac601a6b98658299af1c7358a5722fc2ef10`; `git ls-remote` für `refs/heads/lane-0428-370-persesiso-w489` = derselbe SHA. `develop` stand vor Merge auf `96f18baafd6cf25705a6c6c13324ca5de06324a9`, passend zur PR-Basis.

4. **Merge-Zeuge:** PR-API meldet `state=closed`, `merged=true`, `merged_at=2026-12-01T03:36:37Z`, `merge_commit_sha=64a16557d2a1493a15acbb8dffb464866c2471ee`. `gh pr view` meldet `state=MERGED` und dieselbe `mergeCommit.oid`. Nach-Merge-`git ls-remote` meldet `64a16557d2a1493a15acbb8dffb464866c2471ee refs/heads/develop`.

**Session-/Zeit-/Modellzeuge:** unabhängige Codex-Review-/Merge-Gate-Session; externe Session-ID wird dieser Laufzeit nicht bereitgestellt. Prüf- und Mergeabschluss `2026-12-01 03:36 UTC`. Modellzeuge: Codex, GPT-6-Familie; genaue Deployment-Unterversion nicht offengelegt.
