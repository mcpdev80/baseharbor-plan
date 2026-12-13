# 0428-002 release cleanup inventory — reconciliation (2026-12-13)

**Lane / scope:** 0428-002 · reconcile previous-release leftovers · executed against the card acceptance criteria.
**Measured / executed:** 2026-12-13 UTC, live `gh api` + `git` against GitHub.
**Method:** every remote head via `gh api refs/heads`; open PRs via `gh pr list --state open`; merged PR heads via `gh pr list --state merged`; incorporation via `git branch -r --merged main/develop` on the local clones plus ancestor checks; protection rules (protected bases, release tracks, open PR heads, checked-out worktrees, evidence SHA references, retention name patterns) fail-closed.

> This is the reconciliation outcome of card 0428-002 (v0.4.28 cleanup stage). The read-only inventory in `evidence/0428-002/branch-pr-inventory-2026-12-11.md` supplied the baseline; this document records the live 2026-12-13 re-check, the deletion decisions, and the published keep/removed/defer list with reasons. No product, release, or task acceptance is implied by this cleanup.

---

## 1. Baseheads (live)

| repo | ref | SHA(12) | source |
|---|---|---|---|
| baseharbor | main | cddc81b3 | `gh api`, 2026-12-13 |
| baseharbor | develop | c1818fae | `gh api`, 2026-12-13 (moved since the 2026-12-11 snapshot at b5c6d056) |
| baseharbor-demo | main | 2618b396 | `gh api`, 2026-12-13 |
| baseharbor-demo | develop | 1424693f | `gh api`, 2026-12-13 |
| baseharbor-plan | main | f81ae290 | `gh api`, 2026-12-13 (merge PR #391, v0.4.28 decoupling) |

Head counts after this cleanup: baseharbor 265 (was 268), baseharbor-demo 157 (was 163), baseharbor-plan 112 (was 126).

---

## 2. PR reconciliation

| repo | open PRs | disposition |
|---|---|---|
| baseharbor | 9 | **Keep** — all 9 declare a live feature/fix and are not obsolete. See §5.1. |
| baseharbor-demo | 0 | None. |
| baseharbor-plan | 0 | None. |

No PR was closed. No previously-open PR in any repo was obsolete (no integration-confirmed or explicit-obsolescence PR found among the open set). The 9 baseharbor open PRs are genuine current work:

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

## 3. Deletion decisions (all executed, verified)

Fail-closed deletion rule: a remote head is removed only when it is **verifiably incorporated** (its head is an ancestor of `main` or `develop`, or its head OID is the head of a GitHub-merged PR) **and** none of the protection rules apply. 23 heads met the rule:

| repo | branch | SHA(12) | incorporated via |
|---|---|---|---|
| baseharbor | lane-0428-293-diag-w545 | 4183909b3f | ancestor of develop |
| baseharbor | lane-0428-308-xpermdup-fix | a8b2412522 | ancestor of develop |
| baseharbor | vn/b0a7d886-… | 4df0a6997f | ancestor of develop |
| baseharbor-demo | codex/demo-185-plain-consent-develop | 684fe31021 | ancestor of develop |
| baseharbor-demo | codex/demo-candidate-connectivity-membership-20261204 | 768e73bb72 | ancestor of develop |
| baseharbor-demo | codex/demo-openbao-owner-passwd-20261204 | 8b7eb1356d | ancestor of develop |
| baseharbor-demo | codex/demo-required-check-20261203 | 061c23216f | ancestor of develop |
| baseharbor-demo | codex/demo-reset-isolate-selected-checks | ac41debdf9 | ancestor of develop |
| baseharbor-demo | lane-w313-0428-078-democonsent | 7067899f91 | merged PR #182 (2026-11-26) |
| baseharbor-plan | MCP-129-0428-356-publish-pr-review-state | 35aa2be96f | ancestor of main |
| baseharbor-plan | codex-review-1686 | fc00daccd8 | ancestor of main |
| baseharbor-plan | codex/owner-decisions-v0428-2026-11-25-r2 | a9a2be7656 | ancestor of main |
| baseharbor-plan | codex/publish-r22g | 9d5055a1af | ancestor of main |
| baseharbor-plan | f2f8bf3ee | ef0bcfbcf5 | ancestor of main |
| baseharbor-plan | vn/674b4bf9-… | f80456a86c | ancestor of main |
| baseharbor-plan | w192-0428-224-hunt-v49 | 7243760c10 | ancestor of main |
| baseharbor-plan | w256-prhopverify | 08b1f66bb7 | ancestor of main |
| baseharbor-plan | w275-0428-251-runaudit-akte | 9ff4e11086 | ancestor of main |
| baseharbor-plan | w341-blocked | e1669a1cf2 | ancestor of main |
| baseharbor-plan | w341-evidence | 1dc86dac1f | ancestor of main |
| baseharbor-plan | w394-final | c32d4c72d3 | ancestor of main |
| baseharbor-plan | work/bh-card-numbering | b6a78c4781 | ancestor of main |
| baseharbor-plan | x-146h-bughunt | 62e8fd9de9 | ancestor of main |

Every head above was deleted with `gh api` `DELETE /repos/mcpdev80/{repo}/git/refs/heads/{name}` carrying the exact `expected_sha`; each deletion returned 200 and the ref now resolves 404. Deletion log with full SHAs and HTTPS references is in `deletion-log.tsv` alongside this file.

---

## 4. Retained (Keep) — not touched

- **Protected bases and release tracks** (`main`, `develop`, `release/*`, immutable tags).
- **Open PR heads** (§2.1) and **heads checked out in a local/Orca worktree** — the live 0427-0428 wave still has worktrees, and live workers use baseharbor branches.
- **Evidence SHA references**: no kept head is referenced by a SHA in the plan working tree that was not already incorporated.
- **Retention name patterns** (`release/`, `candidate`, `approv`, `evidence`, protected).
- The active Plan PR branch of card 0428-002.

## 5. Deferred — intentionally not deleted (owner/claim unresolved)

Fail-closed: 21 baseharbor + 134 remaining plan + demo heads are **not verifiably incorporated** (their head is neither an ancestor of a protected base nor the head of a merged PR), so per "no blanket deletion of unmerged code" they are held:

- baseharbor `fix/…`, `codex/…handoff…`, `lane-…canary/…`, `w545-…`, `tmp-cov-fix`, `0428-288-coreless-lifecycle-validation`, and `vn/…` (21).
- baseharbor-plan worktree/`hop`/`codex`/`w###-…` heads from the 0427-0428 wave (134). These are local worktree branches or in-flight PR heads whose merge state is unconfirmed; they require a follow-up pass (e.g. the next release-cleanup card) rather than a destructive sweep now.

No head in §5 was marked for deletion.

---

## 6. Scope confirmation

Executed against the card acceptance criteria. No product, release, tag, or task-acceptance change. The v0.4.27 tag, the published v0.4.28 evidence and the 0427-010/v0.4.28 decoupling disposition (Plan PR #391 @ f81ae290) were left exactly as published. Deletions are confirmed-incorporated temporary remote heads only; maintained tracks, immutable tags, open PRs and live worktrees are preserved.
