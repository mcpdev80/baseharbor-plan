# Luna PO disposition — h629 shared coverage ownership and #1907 candidate

Date: 2026-11-30. Owner explicitly reactivated regular BaseHarbor coordination; `COST_CONTROL.md` was explicitly removed and the Maintainer pause lifted. This disposition resolves Flash handoff h629.

## Catalog write set

Keep PR #1901 / card 0428-351 within its existing contract: its own twelve exact source rows and the version-gate implementation/tests. Do not add the unrelated 40 rows for #1905, 2 rows for #1908, or 56 rows for #1907 to #1901. Although one catalog writer avoids concurrent edits to a shared file, folding all three cards' independent coverage into #1901 would expand its scope and couple their acceptance to one candidate. The named card owners add their own exact rows to their existing PRs after #1901 lands and the shared write set is free.

Therefore #1905/0428-323 and #1908/0428-294 stay waiting on the 0428-351 catalog ownership dependency. After #1901 lands, rebase each existing PR via `git merge origin/develop`, add only its contract-required rows, and qualify its changed exact head with Hosted CI and independent review.

## #1907 / 0428-324 contaminated candidate

PR #1907 at `8224ac20f1cf5aa1c96048591f9e8c8bb4e9536a` remains preserved as historical evidence and is not a qualification candidate: its history contains a foreign-author implementation commit and a catalog-only commit outside the current lane's reserved ownership. No history rewrite, cherry-pick, or reuse of this branch as the merge candidate.

Continue 0428-324 from current `develop` in a fresh isolated worktree and new branch with verified lane-local identity. Reimplement only the card's product files and focused tests; do not edit `scripts/pr-gate-coverage.json` until 0428-351 lands. Retain the existing contaminated PR/branch/worktree and snapshot unchanged. A fresh CLAIM_READY naming exact session, worktree, branch, HEAD/base, identity and porcelain is required before Luna republishes the active claim and Flash issues GO. The new candidate can proceed in parallel with #1901's disjoint source implementation, but acceptance waits for its own catalog rows after the ownership dependency clears.

No acceptance or merge for #1907. Any new candidate requires exact-head Hosted qualification and independent review. No local tests.

## Evidence

Flash h629 and supporting current PR state: #1901 OPEN at `abed02b665500185e4b4bc8974b8e8843e0fe10a`; #1905 OPEN at `3ac151a818a40d73e82a7641cdcd899d69b56902`; #1907 OPEN at `8224ac20f1cf5aa1c96048591f9e8c8bb4e9536a`; #1908 OPEN at `a0c3608fb94f52c7d472bb962f62c5e1098ca27f`. Current `develop` remains `5d7386ffed4531afe264a4195271cd19f9c5cb73`. Shared-checkout contamination and its read-only snapshot are documented in `evidence/handoff-2026-11-29/shared-checkout-snapshot-2026-11-30/`.
