1371. [#1789 END akzeptiert (head+run decken sich mit meinem fernbeweis; akte fdc3a183; karte auf review mit owner+pr+note, run 45094339280 SUCCESS). FLASH-SITZ bleibt besetzt: #1620 re-hop mission (base rows sind jetzt in develop) an 9b7683b5 dispatcht — kein idle-Zyklus, kein zweiter writer. 1369/1370 korrektur: karte existiert jetzt und ist auf review.]


## Owner-Queue 2026-11-29 — PR #1903 exact-head CI findings

- **Finding:** Hosted run [46314426508](https://github.com/mcpdev80/baseharbor/actions/runs/46314426508) on #1903 head `18a5693c90e296b29569e7ac0cd9b5ebfb6d2937` fails `PR · Affected Go packages` because `TestEndToEndInstalledZshAndFishWrappers` requires zsh, absent in that cell (job 141508021427; `cmd/baha/context_terminal_test.go:467`). The closed 0428-229 only provisioned `PR · Draft Go · cli-3`; 0428-296 is documentation-only. **Recommendation:** owner-scope CI correction should provision this exact cell or route the exact test to an already provisioned cell while ensuring it actually executes; preserve the fail-loud test and required check. No worker edits `.github/**`.
- **Separate blocker:** the same run fails `ci-executor-tests` at `test_deleted_source_with_base_cataloged_sibling_resolves_planner_green` (`scripts/test_pr_ci_fallback.py:230`, job 141508021487). Keep it a required red blocker and triage independently; do not bundle with #1903 product work.
- **Disposition:** #1903 remains unaccepted until both failures have explicit resolution and all required checks pass on its exact final head.


## Handoff update 2026-11-29 — 0428-350 / PR #1903

Flash verified PR #1903 head `0eda463581ecc7683794bc647290ba8dc2805c5f` (7 ahead, 0 behind develop). Hosted run [46318082327](https://github.com/mcpdev80/baseharbor/actions/runs/46318082327) is red: `PR · Trusted Plan` rejects uncataloged `internal/application/provider_registry.go`; `PR Selected Checks` fails and affected jobs are skipped. The additive regression in `provider_registry_test.go` is at EOF (58 lines) and its hunk does not overlap #1901's edit near line 70; keep both changes and resolve any rebase conflict normally. Wait for #1901 before adding the remaining exact #1903 mapping, then rerun required checks. Previous run 46314426508 also reported the missing-zsh cell and ci-executor regression; skipped jobs on 46318082327 do not clear those blockers. Local test output is not acceptance evidence.
