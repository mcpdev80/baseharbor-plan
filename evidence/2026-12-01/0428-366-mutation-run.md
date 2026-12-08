# w480-0428-366 eofmutproof — failing-before proof account

Card: `0428-366` (task `t-20261201-diagnose-213-eof-test-sensitivity`)
Lane: `w480-0428-366-eofmutproof` (session `worker-v2-bCN2iaoH`)
Mission: `/home/marcel/dev/baseharbor-ecosystem/coordinator/missions/w480-0428-366-eofmutproof.txt`
Date (UTC): 2026-12-01

## Objective
Break only the interactive EOF guard in `cmd/baha/trust.go` on an isolated
evidence branch, trigger exactly one CLI shard (cli-0) via a temporary PR against
`develop`, and capture the terminal CI log that the three `test(0428-213)` tests
fail on the mutated SHA.

## Scope discipline (per mission + WORKER-V2.md)
- Candidate SHA = PR #1920 head = `0cf0e3aaf3a88b249532c71b680340b523711085`.
- Worktree: `/home/marcel/dev/baseharbor-ecosystem/workers/worktrees/w480-0428-366-eofmutproof`
- Evidence branch: `evidence-0428-366-mutation-w480`
- Exactly ONE commit, ONLY `cmd/baha/trust.go`:

```
commit e66b58ce2b3b2867bd7fb71e120faa9bc9539ba2
Author: w480-0428-366-eofmutproof <w480-0428-366-eofmutproof@users.noreply.github.com>
    mut(0428-366): break trust uninstall EOF guard (evidence only)

 diff --git a/cmd/baha/trust.go b/cmd/baha/trust.go
 index d15809a25..5c48d6362 100644
 @@ -208,8 +208,8 @@
   						// response can never reach the affirmative check below.
-						fmt.Fprintln(out, "Host trust unchanged.")
-						return nil
+						// [0428-366 mutation] EOF-Guard-Pfad bewusst gebrochen.
+						return err
   					}
```

- Pushed to a NEW remote branch `evidence-0428-366-mutation-w480` (NOT PR #1920's
  branch). Temp PR #1923 `mut(0428-366): EOF-guard break (evidence only)`, base `develop`,
  closed without merge.
- #1920 integrity: `git ls-remote origin refs/pull/1920/head` == `0cf0e3aaf3`
  BEFORE and AFTER. PR #1920 branch `lane-0428-213-trusteof-w472` untouched.

## Trigger analysis (read-only)
- The three `test(0428-213)` tests are
  `TestTrustUninstallPromptUnterminatedAffirmativeEOFRejects`,
  `TestTrustUninstallPromptEOFRejects`,
  `TestTrustUninstallPromptEOFAbortsCleanly`.
- `scripts/pr-go-unit-shard.py` distributes ALL `cmd/baha` tests across 4 CLI
  shards by sha256(test-name)%4. All three land in **cli-0** (verified by hash).
- cli-0 runs via `scripts/pr-unit-database.sh cli-0` -> `pr-go-unit-shard.py --mode cli-0`,
  executed by job `pr_unit_shards` in `.github/workflows/ci.yml`, triggered by the
  **pull_request** event against non-main base (develop). No `.github` edit, no
  `workflow_dispatch` input needed. Narrow = exactly the three target tests.

## CI run evidence
- Temp PR: #1923 (head_sha `e66b58ce2b3b2867bd7fb71e120faa9bc9539ba2`, base develop).
- Run-ID **46546104957** — status=completed, conclusion=**failure**, event=pull_request,
  head_sha=`e66b58ce`.
- `pr_unit_shards` job **Job-ID 142297214575** ("PR · Go unit · ${{ matrix.shard }}")
  status=completed conclusion=**skipped** — never ran.
- Run failed at upstream job "PR · Trusted Plan" (internal step
  "Resolve exact immutable PR inputs using trusted base policy", exit code 1).

Exact root-cause error line from the trusted-plan job log
(`coordinator/evidence/handoff-2026-12-01/w480-366-eofmutproof-trusted-plan-joblog.txt`):

```
ValueError: uncataloged source change, no declared runtime gate owner: cmd/baha/trust.go (id source.cmd_baha_trust_go): add this source with its surfaces to scripts/pr-gate-coverage.json, e.g. {"id": "source.cmd_baha_trust_go", "path": "cmd/baha/trust.go", "surfaces": ["source.gate.atomic.docker.data.capabilities", "source.gate.atomic.podman.data.capabilities"]}
##[error]Process completed with exit code 1.
```

## Conclusion: proof not yet produced (catalog gate blocks the run)
The failing-before proof is **incomplete**: the run failed at the trusted-plan
catalog gate because `cmd/baha/trust.go` is **absent** from `scripts/pr-gate-coverage.json`,
so the candidate-diff gate rejected the PR before `pr_unit_shards` could execute.
The three target tests therefore did not run — no terminal PASS/FAIL log for them
exists on the mutated SHA.

### Why this is not a defect, and the fix route (documented for Luna/Owner)
- `validate-pr-gate-coverage.py` only flags *changed* paths; an unchanged
  `trust.go` does not trip the gate. Confirmed empirically: PR #1920 (only
  test-only additions, **no** `trust.go` change) ran trusted-plan **success**
  and all four cli shards (incl. cli-0 success). Run 46532304942.
- Therefore the gate is working as designed; the missing catalog row for
  `cmd/baha/trust.go` is a catalog gap. Registering
  `{"id":"source.cmd_baha_trust_go","path":"cmd/baha/trust.go",
  "surfaces":["source.gate.atomic.docker.data.capabilities","source.gate.atomic.podman.data.capabilities"]}`
  in `scripts/pr-gate-coverage.json` (a `scripts/` change, owner scope) clears the
  gate on a follow-up PR, after which the same narrow cli-0 run would execute the
  three tests and produce the terminal FAIL evidence.
- This catalog fix is a **separate** change from the card's product scope and is
  not required to *diagnose* 213 (that diagnosis is the card's actual deliverable,
  already satisfied by the unmutated-sha analysis). The mutation proof is a
  "nice-to-have" extra that the current catalog state gates out.

## Evidence artifacts (this directory)
- `w480-366-eofmutproof-trusted-plan-joblog.txt` — raw trusted-plan job log.
- `w480-366-eofmutproof-pr-gate-coverage.json.baseline` — baseline catalog
  (no trust.go entry) at candidate `0cf0e3aaf3`.

## Integrity
- #1920 head: `0cf0e3aaf3` (unchanged, verified before and after).
- Temp PR #1923: state=CLOSED, never merged.
- Evidence worktree branch `evidence-0428-366-mutation-w480` intact at
  `e66b58ce2b3b2867bd7fb71e120faa9bc9539ba2`.

## Handoff to Flash
CI run delivered (Run-ID 46546104957, Job-ID 142297214575 skipped, catalog-gate
root cause captured). Full account at handoff file above.


## Luna-Disposition / Outcome — 2026-12-01

The requested fail-before witness was **not produced**. Run `46546104957` completed failure at `PR · Trusted Plan`; job `142297214575` (`pr_unit_shards`, cli-0) was skipped, so none of the three named tests ran. Exact cause: `ValueError: uncataloged source change, no declared runtime gate owner: cmd/baha/trust.go (id source.cmd_baha_trust_go)`. PR #1920 remained unchanged at `0cf0e3aaf3a88b249532c71b680340b523711085`; temporary PR #1923 was closed without merge. The card requires hosted fail-before evidence, so this run cannot satisfy it.

Retry requires an Owner-authorized catalog/trigger route; that source row is outside the one-file/one-shard card scope and may select additional native gates. Do not retry on the closed branch or widen the shard scope without an explicit decision. Luna does not waive the #213 acceptance criterion.

## Maintainer decision and replacement evidence — 2026-12-08

The Maintainer explicitly accepted the synthetic negative controls as the replacement evidence for card 0428-366 and authorized merging the existing product PR subject to its normal checks. This supersedes the earlier direction to obtain the historical fail-before witness for 0428-366. It does not convert the old skipped shard into evidence or record an integration that has not occurred.

- [Product PR #1920](https://github.com/mcpdev80/baseharbor/pull/1920), candidate `1da230bde40f3e4ae212272261301d9ef65fc365`, reviewed against `d229f6b17277c08ade207bb8bb833b4050a73d4d`. Independent exact-head review: APPROVE, no findings.
- [Hosted CI run 48178024964](https://github.com/mcpdev80/baseharbor/actions/runs/48178024964) passed at that candidate. The existing `cli-0` shard executed `TestTrustUninstallPromptEOFRejects`, `TestTrustUninstallPromptUnterminatedAffirmativeEOFRejects`, and `TestTrustUninstallPromptEOFAbortsCleanly`. The JSON-mode test `TestTrustStatusUninstallJSONModeEOFRequiresApproval` passed separately in `cli-2`; it is not interactive-prompt evidence.
- The in-PR negative controls verify that the shared assertion rejects an unrelated error, a missing prompt, a missing abort notice, and altered trust state. This is a regression proof of the assertion, not a historical test run with a changed production guard.

## Verification after the develop refresh — 2026-12-09

[Run 48187043792](https://github.com/mcpdev80/baseharbor/actions/runs/48187043792) passed on exact #1920 candidate `e66799ef668db3c0c3d7a4660d3cacca1801d9b5`, base `10316ad45a36380a66033ef40bf7c9c8b9b6636c`. The three interactive EOF tests passed on `cli-0`, and the separate JSON-mode test passed on `cli-2`. A fresh independent exact-head review returned APPROVE with no findings. The product PR was still open at verification time. The historical skipped shard remains unverified.

## Integration confirmed — 2026-12-09

The normal reviewer service merged [PR #1920](https://github.com/mcpdev80/baseharbor/pull/1920) into develop as `4c78c9711c3d9aec8427741bc5b6a4aad3e12261`, after the approved exact Head `e66799ef668db3c0c3d7a4660d3cacca1801d9b5` passed the Hosted check above and recorded independent review. This closes the product card 0428-213; 0428-366 remains its supporting evidence, not a second PR.
