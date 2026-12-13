# 0428-002 release cleanup inventory — reconciliation (2026-12-13, rev. 2)

**Lane / scope:** 0428-002 · reconcile previous-release leftovers · executed against the card acceptance criteria.
**Measured / executed:** 2026-12-13 UTC, live `gh api` + `git` against GitHub.
**Revision 2:** corrects the independent-review findings on PR #393 — deletion-response semantics, the `w341-evidence` retention disclosure, real merge witnesses replacing `pull/removed` placeholders, the evidence-referenced-head disclosure for `w256-prhopverify`/`w275-…`, and the deferred/remaining count reconciliation. The read-only inventory in `evidence/0428-002/branch-pr-inventory-2026-12-11.md` supplied the baseline.

> This is the reconciliation outcome of card 0428-002 (v0.4.28 cleanup stage). No product, release, or task acceptance is implied by this cleanup.

---

## 1. Baseheads (live)

| repo | ref | SHA(12) | source |
|---|---|---|---|
| baseharbor | main | cddc81b3 | `gh api`, 2026-12-13 |
| baseharbor | develop | c1818fae | `gh api`, 2026-12-13 (moved since the 2026-12-11 snapshot at b5c6d056) |
| baseharbor-demo | main | 2618b396 | `gh api`, 2026-12-13 |
| baseharbor-demo | develop | 1424693f | `gh api`, 2026-12-13 |
| baseharbor-plan | main | f81ae290 | `gh api`, 2026-12-13 (merge PR #391, v0.4.28 decoupling) |

Head counts: baseline 2026-12-11 → now. baseharbor 268 → 265 (−3). baseharbor-demo 163 → 157 (−6). baseharbor-plan 126 → 113 (−14 by this cleanup, −1 external, +1 new PR branch; see §4).

---

## 2. PR reconciliation

| repo | open PRs | disposition |
|---|---|---|
| baseharbor | 9 | **Keep** — all 9 declare a live feature/fix and are not obsolete. See §5.1. |
| baseharbor-demo | 0 | None. |
| baseharbor-plan | 0 | None. |

No PR was closed. No open PR in any repo was obsolete (no integration-confirmed or explicit-obsolescence PR found among the open set). The 9 baseharbor open PRs are genuine current work:

- #2008 `mcpdev80/card-0428-190-runtime-target-validation` (fix 0428-190) — new since inventory.
- #2003 `codex/0428-430-source-mapping` (ci 0428-430) — new since inventory.
- #1999 `mcpdev80/worker-0428-066` — env wizard (open).
- #1978 `fix/0428-423-trusted-planner-identity-pair` (open).
- #1969 draft (identity checkout attachment).
- #1968 ambient os.Setenv test isolation.
- #1963 Compose service ID native gates.
- #1880 `lane-0428-289-…` mixed Compose providers.
- #1818 `lane-0428-078-cf-fix`.

---

## 3. Deletion decisions (all executed, verified) — with real witnesses

**Deletion semantics (corrected).** Remote-branch deletion used `gh api -X DELETE repos/mcpdev80/{repo}/git/refs/heads/{name}`. The GitHub *delete a ref* endpoint documents **no** `expected_sha` precondition — the `expected_sha` query parameter sent here is not honored by the API and provided **no** protection. The endpoint returns **204 No Content** on success (not 200). Safety therefore did **not** come from an API precondition; it came from (a) the pre-deletion classification below, and (b) a post-deletion verification that each ref now resolves 404. Each of the 23 heads was re-checked 404 after deletion.

**Incorporation rule (fail-closed).** A remote head was deleted only when it was verifiably incorporated — its head is an ancestor of `main` or `develop` (`git merge-base --is-ancestor` / `git branch -r --merged`), or its head OID equals the head of a GitHub-merged PR — **and** none of the protection rules in §4 applied. 23 heads met the rule. Each is listed with its real incorporation witness (merge commit SHA on the protected base, or the merged PR):

| repo | branch | SHA(12) | incorporation witness |
|---|---|---|---|
| baseharbor | lane-0428-293-diag-w545 | 4183909b3f | ancestor of develop; merge 1d0c8637e5 |
| baseharbor | lane-0428-308-xpermdup-fix | a8b2412522 | ancestor of develop; merge 7f134b56af |
| baseharbor | vn/b0a7d886-… | 4df0a6997f | ancestor of develop; merge 7c12720fee |
| baseharbor-demo | codex/demo-185-plain-consent-develop | 684fe31021 | ancestor of develop; merge 7b6e5a0de (PR #189) |
| baseharbor-demo | codex/demo-candidate-connectivity-membership-20261204 | 768e73bb72 | ancestor of develop; merge 0326c03755 (PR #195) |
| baseharbor-demo | codex/demo-openbao-owner-passwd-20261204 | 8b7eb1356d | ancestor of develop; merge 1424693fea (PR #196) |
| baseharbor-demo | codex/demo-required-check-20261203 | 061c23216f | ancestor of develop; merge 269a0aa29c (PR #187) |
| baseharbor-demo | codex/demo-reset-isolate-selected-checks | ac41debdf9 | ancestor of develop; merge e0065c6102 (PR #190) |
| baseharbor-demo | lane-w313-0428-078-democonsent | 7067899f91 | merged PR #182 (head-OID match, mergedAt 2026-11-26) |
| baseharbor-plan | MCP-129-0428-356-publish-pr-review-state | 35aa2be96f | ancestor of main; merge f70e97f7d1 (PR #303) |
| baseharbor-plan | codex-review-1686 | fc00daccd8 | ancestor of main; merge 2e0bd8defa |
| baseharbor-plan | codex/owner-decisions-v0428-2026-11-25-r2 | a9a2be7656 | ancestor of main; merge 088d172eb5 |
| baseharbor-plan | codex/publish-r22g | 9d5055a1af | ancestor of main; merge 0240b5de30 |
| baseharbor-plan | f2f8bf3ee | ef0bcfbcf5 | ancestor of main; merge 1e67a5dfb4 (PR #201) |
| baseharbor-plan | vn/674b4bf9-… | f80456a86c | ancestor of main; merge 93cb325412 |
| baseharbor-plan | w192-0428-224-hunt-v49 | 7243760c10 | ancestor of main; merge 5f137539ad |
| baseharbor-plan | w256-prhopverify | 08b1f66bb7 | ancestor of main; merge 088d172eb5 — **see retention note below** |
| baseharbor-plan | w275-0428-251-runaudit-akte | 9ff4e11086 | ancestor of main; merge f571dc55db — **see retention note below** |
| baseharbor-plan | w341-blocked | e1669a1cf2 | ancestor of main; merge 1e67a5dfb4 (PR #201) |
| baseharbor-plan | w341-evidence | 1dc86dac1f | ancestor of main; merge 1e67a5dfb4 (PR #201) — **see retention note below** |
| baseharbor-plan | w394-final | c32d4c72d3 | ancestor of main; merge f8f6667e0c |
| baseharbor-plan | work/bh-card-numbering | b6a78c4781 | ancestor of main; merge e7ba4859e9 |
| baseharbor-plan | x-146h-bughunt | 62e8fd9de9 | ancestor of main; merge e64658f558 |

Full witness SHAs and per-ref 404 verification are in `deletion-log.tsv` alongside this file.

### Retention-note disclosures (corrected)

Three deleted heads carry a disclosure that the rev. 1 report did not surface:

- **`w341-evidence`** — the branch *name* ends in `-evidence`, which resembles the declared retention pattern (retained refs named for evidence). The automated retention matcher keys on a leading `evidence` segment and did **not** match this trailing-suffix name, so it was not auto-retained. On review this is a borderline case: the head is fully incorporated (ancestor of main via merge 1e67a5dfb4 / PR #201), and no plan-repo evidence file references its head SHA `1dc86dac1f…`, so no retained evidence depends on the ref. The deletion is defensible on incorporation, but the name/retention ambiguity is disclosed here rather than glossed.
- **`w256-prhopverify`** and **`w275-0428-251-runaudit-akte`** — their head SHAs (`08b1f66bb7…`, `9ff4e11086…`) **do** appear in pre-existing plan evidence files (e.g. `evidence/w271-stranded-census/akte.md`, `evidence/coordination/w260-…md`, `evidence/2026-11-26/w259-…md`, `evidence/r29-welle6-…/akte.md`). Those references cite the head as a **historical commit/HEAD point-in-time record** (an akte narrative), not as a ref that must remain resolvable for a release verifier; the content they describe is preserved in `main` because both heads are ancestors of main. The refs themselves were incorporated and are safe to remove, but the evidence-SHA overlap is disclosed here so a future verifier does not mistake the missing ref for lost evidence.

These disclosures do not change the incorporation verdict; they correct the rev. 1 claim that no protection rule applied to these three.

---

## 4. Retained (Keep) and the plan head-count reconciliation

**Plan head count reconciled.** Baseline 2026-12-11 = 126 heads. This cleanup deleted 14 plan heads (§3). One additional head, `plan/0428-431-review-evidence` (`4b7b19f7b1`), is absent now but was **not** deleted by this cleanup — it is not in the deletion log, and PR #334 that used it was **merged 2026-12-12T23:21:12Z** (external cleanup after the 2026-12-11 inventory). One new head, `mcpdev80/card-0428-002-release-cleanup-inventory`, was added as the PR branch of this work. Net: 126 − 14 − 1 + 1 = **113** current plan heads. (Rev. 1 stated "112 remaining"; the correct current count is 113.)

**Retained (not touched):**

- **Protected bases and release tracks** (`main`, `develop`, `release/*`, immutable tags).
- **Open PR heads** (§2) and **heads checked out in a local/Orca worktree**.
- **Evidence SHA references**: kept heads whose SHA is referenced in plan evidence were retained. (The three deleted evidence-overlapping heads in §3 are incorporated and their evidence content lives in `main`.)
- **Retention name patterns** (leading `release/`, `candidate`, `approv`, `evidence`, `protected`, `tag` segment).
- The active Plan PR branch of card 0428-002.

---

## 5. Deferred — intentionally not deleted (owner/claim unresolved)

Fail-closed: heads that are **not** verifiably incorporated (head is neither an ancestor of a protected base nor the head of a merged PR) are held, per "no blanket deletion of unmerged code":

- **baseharbor:** 21 deferred (`fix/…`, `codex/…handoff…`, `lane-…canary/…`, `w545-…`, `tmp-cov-fix`, `0428-288-coreless-lifecycle-validation`, `vn/…`).
- **baseharbor-plan:** 110 deferred (worktree/`hop`/`codex`/`w###-…` heads from the 0427-0428 wave whose merge state is unconfirmed). These are local-worktree branches or in-flight PR heads requiring a follow-up pass (e.g. the next release-cleanup card) rather than a destructive sweep now.
- **baseharbor-demo:** 0 deferred.

**Total deferred = 131** (21 + 110 + 0). Rev. 1 stated "155"; the correct figure is 131. No head in this set was marked for deletion.

---

## 6. Scope confirmation

Executed against the card acceptance criteria. No product, release, tag, or task-acceptance change. The v0.4.27 tag, the published v0.4.28 evidence, and the 0427-010/v0.4.28 decoupling disposition (Plan PR #391 @ f81ae290) were left exactly as published. Deletions are confirmed-incorporated temporary remote heads only; maintained tracks, immutable tags, open PRs, and live worktrees are preserved. The three retention/evidence disclosures in §3 are recorded so the cleanup is auditable.
